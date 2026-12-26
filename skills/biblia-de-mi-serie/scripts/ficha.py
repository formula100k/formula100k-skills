#!/usr/bin/env python3
"""Ficha visual de la serie: estética, cámara y ritmo en un solo archivo que leen las otras skills.

Uso:
  python3 ficha.py opciones                                    → las opciones, en simple
  python3 ficha.py crear mi-serie --estetica sueno             → usa la cámara y el ritmo recomendados
  python3 ficha.py crear mi-serie --estetica sueno --camara mano --ritmo rapido
  python3 ficha.py ver mi-serie

Para ajustar con lo que salió del moodboard (en inglés, sin nombres de películas ni de artistas):
  --paleta "deep blue, rust, cream"  --texturas "wet asphalt, neon glass"  --luz "one neon sign outside the window"
  --acabado suave|normal|fuerte|ninguno
Lo que no se cambia se conserva de la ficha anterior, que queda guardada en mi-serie/_anteriores/.
Solo usa Python estándar.
"""
import argparse, json, shutil, sys, time
from pathlib import Path

CAT = json.loads((Path(__file__).resolve().parent.parent / "assets" / "esteticas.json").read_text(encoding="utf-8"))
AJUSTES = ("paleta", "texturas", "luz")


def opciones():
    for titulo, grupo in (("ESTÉTICA", "esteticas"), ("CÁMARA", "camaras"), ("RITMO", "ritmos")):
        print(f"\n{titulo}")
        for k, v in CAT[grupo].items():
            print(f"  {k:<11} {v['nombre']}: {v['se_siente']}")
            if grupo == "esteticas":
                print(f"  {'':<11} Sirve para: {v['sirve_para']}. Recomendado: cámara {v['camara']}, ritmo {v['ritmo']}.")


def ver(f):
    e, c, r = CAT["esteticas"][f["estetica"]], CAT["camaras"][f["camara"]], CAT["ritmos"][f["ritmo"]]
    print(f"Estética: {e['nombre']}\nCámara:   {c['nombre']}\nRitmo:    {r['nombre']} ({r['planos_por_10s']} planos cada 10 s)\n"
          f"Acabado:  {f['acabado']['nivel']}\nPaleta:   {f['prompt']['paleta']}\nLuz:      {f['prompt']['luz']}\nTexturas: {f['prompt']['texturas']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("orden", choices=("opciones", "crear", "ver"))
    ap.add_argument("serie", nargs="?", default="mi-serie")
    ap.add_argument("--estetica", choices=CAT["esteticas"])
    ap.add_argument("--camara", choices=CAT["camaras"])
    ap.add_argument("--ritmo", choices=CAT["ritmos"])
    ap.add_argument("--acabado", choices=("suave", "normal", "fuerte", "ninguno"))
    for a in AJUSTES:
        ap.add_argument("--" + a)
    A = ap.parse_args()
    if A.orden == "opciones":
        return opciones()
    ruta = Path(A.serie) / "ficha_visual.json"
    vieja = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}
    if A.orden == "ver":
        return ver(vieja) if vieja else sys.exit(f"Todavía no hay ficha en {ruta}.")
    est = A.estetica or vieja.get("estetica")
    if not est:
        sys.exit("Falta elegir la estética. Mira las opciones con:  python3 ficha.py opciones")
    otra = est != vieja.get("estetica")          # estética nueva = recomendaciones nuevas
    base = {} if otra else vieja
    e = CAT["esteticas"][est]
    cam = A.camara or base.get("camara") or e["camara"]
    rit = A.ritmo or base.get("ritmo") or e["ritmo"]
    c, r = CAT["camaras"][cam], CAT["ritmos"][rit]
    previos = base.get("prompt", {})
    p = {k: e[k] for k in ("look", "optica", "composicion")}
    for k in AJUSTES:
        p[k] = getattr(A, k) or previos.get(k) or e[k]
    p["camara"], p["ritmo"] = c["prompt"], r["prompt"]
    anime = e.get("tipo") == "anime"             # el dibujo va limpio: sin grano, halo ni bordes borrosos
    if anime and A.acabado not in (None, "ninguno"):
        print("El anime va sin acabado de cine: lo dejé en «ninguno».")
    ficha = {"estetica": est, "tipo": e.get("tipo", "cine"), "camara": cam, "ritmo": rit, "movimientos": c["movimientos"], "intensidad": c["intensidad"],
             "planos_por_10s": r["planos_por_10s"], "palabras_por_segundo": r["palabras_por_segundo"], "lentes": e["lentes"],
             "acabado": {"perfil": e["acabado"], "nivel": "ninguno" if anime else A.acabado or base.get("acabado", {}).get("nivel") or "normal"}, "prompt": p}
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if vieja:
        guarda = ruta.parent / "_anteriores"; guarda.mkdir(exist_ok=True)
        shutil.copy(ruta, guarda / f"ficha_visual_{time.strftime('%Y%m%d-%H%M%S')}.json")
    ruta.write_text(json.dumps(ficha, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ver(ficha)
    print(f"Guardé {ruta}")


if __name__ == "__main__":
    main()
