#!/usr/bin/env python3
"""Revisa (y arregla) mi-serie/epNN/escenas.json antes del block-in y de Happy Wan.

Uso:
  python3 revisar_escenas.py mi-serie/ep01/escenas.json            → solo revisa
  python3 revisar_escenas.py mi-serie/ep01/escenas.json --tiempos   → pone ini/fin de cada línea a ritmo natural
  python3 revisar_escenas.py mi-serie/ep01/escenas.json --partir    → parte las escenas con demasiadas palabras o de más de 20 s
  python3 revisar_escenas.py mi-serie/ep01/escenas.json --planos    → propone los planos con la cámara y el ritmo de la ficha visual
                                                                      (reemplaza los planos: solo al empezar el desglose)

Reglas (salen de clips que salieron acelerados o rotos):
  · una escena = un clip de máx. 45 s y máx. 110 palabras de diálogo (~2,5 palabras por segundo)
  · 0,5 s de aire entre réplicas y 1,5 s de reacción muda al final
  · los planos cubren la escena de 0 a duracion sin huecos, y ninguno es quieto
  · con ficha visual: mínimo 3 planos cada 10 s, y lo ideal son escenas de 10 a 20 s
  · si hay regalo, la palabra clave se dice en la última escena
Solo usa Python estándar. Sale con código 1 si hay errores.
"""
import json, re, sys, copy, math
from pathlib import Path

MAX_DUR, MAX_PAL, PS, AIRE, COLA = 45, 110, 2.5, 0.5, 1.5
IDEAL_DUR, MIN_PLANOS_10S = 20, 3
FICHA = {}          # mi-serie/ficha_visual.json (estética, cámara y ritmo), si existe
PENDIENTE = "[FALTA: qué pasa en este plano]"
ENCUADRES = {"general", "medio", "primer plano", "inserto", "plano-contraplano", "cenital"}
MOVS = {"push-in", "pull-out", "dolly lateral", "paneo", "cámara en mano", "grúa", "órbita"}


def palabras(t):
    return len(re.findall(r"[\wáéíóúñü]+", t, re.I))


def poner_tiempos(esc):
    """Reparte las líneas a 2,5 p/s; si no caben en la duración, sube apenas el ritmo."""
    ls = esc.get("lineas", [])
    pal = sum(palabras(l["texto"]) for l in ls)
    ps = PS
    if ls and pal / ps + AIRE * len(ls) + COLA > esc["duracion"]:
        ps = pal / max(esc["duracion"] - COLA - AIRE * len(ls), 1)
    planos = {p["n"]: p for p in esc.get("planos", [])}

    def repartir(respetar_planos):
        t = 0.5
        for l in ls:
            if respetar_planos and l.get("plano") in planos:
                t = max(t, planos[l["plano"]]["ini"] + 0.3)   # la réplica arranca dentro de su plano
            l["ini"] = round(t, 1)
            t += palabras(l["texto"]) / ps
            l["fin"] = round(t, 1)
            t += AIRE
        return t - AIRE

    if repartir(True) > esc["duracion"] - 1:   # no cabe respetando los planos: van seguidas
        repartir(False)
    return ps


def necesita(ls):
    """Segundos que pide el diálogo a ritmo natural, con aire y reacción final."""
    return sum(palabras(l["texto"]) for l in ls) / PS + AIRE * len(ls) + COLA + 0.5


def cuantas_partes(esc):
    ls = esc.get("lineas", [])
    n = math.ceil(sum(palabras(l["texto"]) for l in ls) / MAX_PAL)
    if FICHA:                                        # con ficha: tomas de 20 s o menos
        n = max(n, math.ceil(necesita(ls) / IDEAL_DUR))
    return max(1, min(len(ls), n))


def poner_planos(esc):
    """Propone los planos según la ficha: cuántos caben, encuadre, lente y movimiento. Las acciones las escribe Claude."""
    dur, ls, pers = esc["duracion"], esc.get("lineas", []), esc.get("personajes", [])
    n = max(3, round(dur * FICHA["planos_por_10s"] / 10))
    esc["planos"] = []
    poner_tiempos(esc)                               # primero la voz; los cortes caen encima
    orden = ["general", "medio", "primer plano", "plano-contraplano" if len(pers) > 1 else "medio", "inserto", "primer plano"]
    movs = FICHA["movimientos"]
    for i in range(n):
        ini, fin = round(i * dur / n, 1), round((i + 1) * dur / n, 1) if i < n - 1 else dur
        enc = orden[i % len(orden)]
        empieza = next((l["quien"] for l in ls if ini <= l["ini"] < fin), None)
        sigue = next((l["quien"] for l in ls if l["ini"] < ini < l["fin"]), None)
        foco = empieza or sigue or (pers[i % len(pers)] if pers else None)
        otros = [p for p in pers if p != foco]
        if enc == "general":
            cuadro = list(pers)
        elif enc == "plano-contraplano":
            cuadro = [foco, otros[0]]
        elif enc == "primer plano" and not empieza and sigue and otros:
            cuadro = [otros[0]]                      # corte a quien escucha
        else:
            cuadro = [foco] if foco else []
        esc["planos"].append({"n": i + 1, "ini": ini, "fin": fin, "encuadre": enc, "lente_mm": FICHA["lentes"][enc],
                              "movimiento": movs[i % len(movs)], "intensidad": FICHA["intensidad"],
                              "accion": PENDIENTE, "en_cuadro": cuadro})
    for l in ls:
        l["plano"] = next((p["n"] for p in esc["planos"] if p["ini"] <= l["ini"] < p["fin"]), n)


def partir(esc):
    """Parte la escena en las partes justas para que ninguna se pase, por réplicas enteras."""
    ls = esc["lineas"]
    tot = sum(palabras(l["texto"]) for l in ls)
    n = cuantas_partes(esc)
    grupos, actual, acum = [], [], 0
    if FICHA:                                        # llena cada toma sin pasar de 20 s ni de 110 palabras
        for l in ls:
            prueba = actual + [l]
            if actual and (necesita(prueba) > IDEAL_DUR or sum(palabras(x["texto"]) for x in prueba) > MAX_PAL):
                grupos.append(actual); prueba = [l]
            actual = prueba
        if grupos and len(actual) == 1 and len(grupos[-1]) > 2 and necesita(actual) < IDEAL_DUR / 3:
            actual.insert(0, grupos[-1].pop())       # que la última no quede muy corta
    else:
        for k, l in enumerate(ls):
            actual.append(l); acum += palabras(l["texto"])
            quedan_grupos = n - len(grupos) - 1
            if quedan_grupos and acum >= tot * (len(grupos) + 1) / n and len(ls) - k - 1 >= quedan_grupos:
                grupos.append(actual); actual = []
    grupos.append(actual)
    partes = []
    for j, g in enumerate(grupos):
        p = copy.deepcopy(esc)
        p["id"] = esc["id"] + "abcdefghij"[j]
        p["lineas"], p["parte"] = g, f"{j+1} de {len(grupos)}"
        p["duracion"] = max(4, min(MAX_DUR, math.ceil(necesita(g))))
        m = len(p["planos"]) or 3
        paso = p["duracion"] / m
        for i, pl in enumerate(p["planos"]):
            pl["ini"], pl["fin"] = round(i * paso, 1), round((i + 1) * paso, 1)
        if p["planos"]:
            p["planos"][-1]["fin"] = p["duracion"]
            nums = [pl["n"] for pl in p["planos"]]
            for i, l in enumerate(p["lineas"]):      # reparte las réplicas entre los planos de esta parte
                l["plano"] = nums[min(len(nums) - 1, i * len(nums) // len(p["lineas"]))]
        partes.append(p)
    return partes


def revisar(d):
    err, avisos = [], []
    pers = d.get("personajes", {})
    for k in ("serie", "episodio", "estilo", "look", "personajes", "escenas"):
        if k not in d:
            err.append(f"falta «{k}» arriba del todo")
    for nom, p in pers.items():
        if nom != nom.upper():
            err.append(f"el personaje «{nom}» va en MAYÚSCULAS")
        for k in ("altura_m", "voz"):
            if k not in p:
                err.append(f"{nom}: falta «{k}»")
    ids = set()
    for e in d.get("escenas", []):
        i = e.get("id", "?")
        if i in ids:
            err.append(f"{i}: id repetido")
        ids.add(i)
        dur = e.get("duracion", 0)
        if not 4 <= dur <= MAX_DUR:
            err.append(f"{i}: dura {dur} s (de 4 a {MAX_DUR})")
        pal = sum(palabras(l["texto"]) for l in e.get("lineas", []))
        if pal > MAX_PAL:
            err.append(f"{i}: {pal} palabras (máx. {MAX_PAL}) → corre con --partir")
        elif dur and pal / dur > 2.8:
            avisos.append(f"{i}: {pal} palabras en {dur} s = {pal/dur:.1f} p/s; súbele duración o recorta (ideal ≤2,5)")
        for nom in e.get("personajes", []):
            if nom not in pers:
                err.append(f"{i}: «{nom}» no está en personajes")
            if nom not in e.get("posiciones", {}):
                err.append(f"{i}: falta la posición de {nom}")
        planos = sorted(e.get("planos", []), key=lambda p: p["ini"])
        if not planos:
            err.append(f"{i}: no tiene planos")
        elif FICHA:
            piso, meta = max(1, math.floor(dur * MIN_PLANOS_10S / 10)), max(3, round(dur * FICHA["planos_por_10s"] / 10))
            if len(planos) < piso:
                err.append(f"{i}: {len(planos)} planos en {dur} s; el mínimo es 3 cada 10 s ({piso})")
            elif len(planos) < meta:
                avisos.append(f"{i}: {len(planos)} planos; con tu ritmo «{FICHA['ritmo']}» lo ideal son {meta}")
            fuera = [p["n"] for p in planos if p.get("movimiento") not in FICHA["movimientos"]]
            if len(fuera) > 1:
                avisos.append(f"{i}: los planos {fuera} no usan tu cámara «{FICHA['camara']}» ({', '.join(sorted(set(FICHA['movimientos'])))}); una excepción por escena está bien")
            if dur > IDEAL_DUR:
                avisos.append(f"{i}: dura {dur} s; con cortes seguidos salen mejor las tomas de 10 a 20 s (--partir)")
        elif len(planos) < 2:
            avisos.append(f"{i}: un solo plano; lo normal son 3 con corte seco")
        for a, b in zip(planos, planos[1:]):
            if a.get("encuadre") == b.get("encuadre") and a.get("en_cuadro") == b.get("en_cuadro"):
                avisos.append(f"{i}: los planos {a['n']} y {b['n']} muestran lo mismo; el corte se verá como un salto")
        t = 0
        for p in planos:
            if abs(p["ini"] - t) > 0.05:
                err.append(f"{i} plano {p['n']}: empieza en {p['ini']} y debería empezar en {t}")
            t = p["fin"]
            if "[FALTA" in p.get("accion", ""):
                err.append(f"{i} plano {p['n']}: falta escribir qué pasa")
            if p.get("encuadre") not in ENCUADRES:
                err.append(f"{i} plano {p['n']}: encuadre «{p.get('encuadre')}» (usa: {', '.join(sorted(ENCUADRES))})")
            if p.get("movimiento") not in MOVS:
                err.append(f"{i} plano {p['n']}: movimiento «{p.get('movimiento')}»; ningún plano quieto (usa: {', '.join(sorted(MOVS))})")
            if not 12 <= p.get("lente_mm", 0) <= 200:
                err.append(f"{i} plano {p['n']}: lente_mm fuera de rango")
            for nom in p.get("en_cuadro", []):
                if nom not in e.get("personajes", []):
                    err.append(f"{i} plano {p['n']}: «{nom}» en cuadro pero no está en la escena")
        if planos and abs(t - dur) > 0.05:
            err.append(f"{i}: los planos terminan en {t} y la escena dura {dur}")
        nums = {p["n"] for p in planos}
        for l in e.get("lineas", []):
            if l.get("quien") not in e.get("personajes", []):
                err.append(f"{i}: habla «{l.get('quien')}» y no está en la escena")
            if l.get("plano") not in nums:
                err.append(f"{i}: la línea «{l['texto'][:30]}…» apunta a un plano que no existe")
            if "fin" in l and l["fin"] > dur - 1:
                avisos.append(f"{i}: la última línea termina en {l['fin']} s; deja ≥1 s de reacción muda")
    palabra = (d.get("regalo") or {}).get("palabra", "").strip()
    if palabra and d.get("escenas"):
        busca = re.compile(rf"(?<!\w){re.escape(palabra)}(?!\w)", re.I)
        if not any(busca.search(l["texto"]) for l in d["escenas"][-1].get("lineas", [])):
            err.append(f"nadie dice la palabra «{palabra}» en la última escena: así nadie sabe cómo pedir el regalo")
        if len(palabra) < 3 or " " in palabra:
            avisos.append(f"la palabra «{palabra}» conviene que sea una sola, corta y ligada al regalo")
    return err, avisos


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ruta = sys.argv[1]
    d = json.load(open(ruta, encoding="utf-8"))
    global FICHA, PS
    f = Path(ruta).resolve().parent.parent / "ficha_visual.json"
    if f.exists():
        FICHA = json.loads(f.read_text(encoding="utf-8"))
        PS = FICHA["palabras_por_segundo"]
    else:
        print("△ sin ficha visual (paso 2 de la guía): reviso solo lo básico")
    cambio = False
    if "--partir" in sys.argv:
        nuevas = []
        for e in d["escenas"]:
            if cuantas_partes(e) > 1:
                ps_ = partir(e)
                nuevas += ps_
                print(f"✂️  {e['id']} → " + " + ".join(f"{p['id']} ({p['duracion']} s)" for p in ps_) + ". Revisa los planos y la continuidad de cada parte.")
                cambio = True
            else:
                nuevas.append(e)
        d["escenas"] = nuevas
    if "--planos" in sys.argv:
        if not FICHA:
            sys.exit("--planos necesita la ficha visual (skill biblia-de-mi-serie).")
        for e in d["escenas"]:
            poner_planos(e)
            print(f"🎬 {e['id']}: {len(e['planos'])} planos en {e['duracion']} s. Falta escribir la acción de cada uno.")
        cambio = True
    if "--tiempos" in sys.argv:
        for e in d["escenas"]:
            ps = poner_tiempos(e)
            print(f"⏱  {e['id']}: {ps:.1f} palabras por segundo")
        cambio = True
    if cambio:
        json.dump(d, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"Guardé {ruta}")
    err, avisos = revisar(d)
    for a in avisos:
        print("△", a)
    for e in err:
        print("✗", e)
    tot = sum(e.get("duracion", 0) for e in d.get("escenas", []))
    print(f"{len(d.get('escenas', []))} escenas · {tot} s en total · {'LISTO ✓' if not err else f'{len(err)} errores'}")
    sys.exit(1 if err else 0)


if __name__ == "__main__":
    main()
