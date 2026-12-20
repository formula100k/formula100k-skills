#!/usr/bin/env python3
"""Revisa (y arregla) mi-serie/epNN/escenas.json antes del block-in y de Happy Wan.

Uso:
  python3 revisar_escenas.py mi-serie/ep01/escenas.json            → solo revisa
  python3 revisar_escenas.py mi-serie/ep01/escenas.json --tiempos   → pone ini/fin de cada línea a ritmo natural
  python3 revisar_escenas.py mi-serie/ep01/escenas.json --partir    → parte en 2 las escenas con demasiadas palabras

Reglas (salen de clips que salieron acelerados o rotos):
  · una escena = un clip de máx. 45 s y máx. 110 palabras de diálogo (~2,5 palabras por segundo)
  · 0,5 s de aire entre réplicas y 1,5 s de reacción muda al final
  · los planos cubren la escena de 0 a duracion sin huecos, y ninguno es quieto
Solo usa Python estándar. Sale con código 1 si hay errores.
"""
import json, re, sys, copy, math

MAX_DUR, MAX_PAL, PS, AIRE, COLA = 45, 110, 2.5, 0.5, 1.5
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


def partir(esc):
    """Parte la escena en las partes justas para que ninguna pase de 110 palabras, por réplicas enteras."""
    ls = esc["lineas"]
    tot = sum(palabras(l["texto"]) for l in ls)
    n = min(len(ls), math.ceil(tot / MAX_PAL))
    grupos, actual, acum = [], [], 0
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
        pal = sum(palabras(l["texto"]) for l in g)
        p["duracion"] = min(MAX_DUR, math.ceil(pal / PS + AIRE * len(g) + COLA + 0.5))
        m = len(p["planos"]) or 3
        paso = p["duracion"] / m
        for i, pl in enumerate(p["planos"]):
            pl["ini"], pl["fin"] = round(i * paso, 1), round((i + 1) * paso, 1)
        p["planos"][-1]["fin"] = p["duracion"]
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
        elif len(planos) < 2:
            avisos.append(f"{i}: un solo plano; lo normal son 3 con corte seco")
        t = 0
        for p in planos:
            if abs(p["ini"] - t) > 0.05:
                err.append(f"{i} plano {p['n']}: empieza en {p['ini']} y debería empezar en {t}")
            t = p["fin"]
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
    return err, avisos


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ruta = sys.argv[1]
    d = json.load(open(ruta, encoding="utf-8"))
    cambio = False
    if "--partir" in sys.argv:
        nuevas = []
        for e in d["escenas"]:
            if sum(palabras(l["texto"]) for l in e.get("lineas", [])) > MAX_PAL and len(e["lineas"]) > 1:
                ps_ = partir(e)
                nuevas += ps_
                print(f"✂️  {e['id']} → " + " + ".join(f"{p['id']} ({p['duracion']} s)" for p in ps_) + ". Revisa los planos y la continuidad de cada parte.")
                cambio = True
            else:
                nuevas.append(e)
        d["escenas"] = nuevas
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
