"""verificar.py <mi-serie/epNN> [--solo esc01,esc02] [--modelo small]

Revisión antes de entregar (también sirve apenas bajas las tomas, antes de montar):
 - Palabras por segundo de cada toma: aviso si pasa de 4 p/s (no se entiende) y si el último tercio
   corre más que el primero (el modelo aceleró al final para que le alcanzara el tiempo).
 - Qué tanto se parece lo que se oye al guion (si dijo otra cosa o se comió una frase).
 - Tira de cuadros de cada toma (1 cada 5 s) para comparar a los personajes con sus hojas.
 - Si ya está el FINAL: su volumen (LUFS) y una tira de cuadros del episodio completo.
Escribe mi-serie/epNN/montaje/VERIFICACION.md y las tiras en mi-serie/epNN/montaje/.
"""
import argparse
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (afinar_con_palabras, cargar_escenas, con_ortografia_del_guion, dur, falta_ffmpeg,
                   guion_de, hoja_de_cuadros, palabras_de, recorte_por_voz, sh)

ap = argparse.ArgumentParser()
ap.add_argument("episodio"); ap.add_argument("--solo", default=""); ap.add_argument("--modelo", default="small")
A = ap.parse_args()
if falta_ffmpeg():
    sys.exit(falta_ffmpeg())

EP = Path(A.episodio).resolve()
E = cargar_escenas(EP)
B = EP / "montaje"; B.mkdir(exist_ok=True)
escenas = E.get("escenas", [])
if A.solo:
    q = {x.strip() for x in A.solo.split(",")}
    escenas = [e for e in escenas if e["id"] in q]

filas, avisos = [], []
for e in escenas:
    toma = EP / "tomas" / f"{e['id']}.mp4"
    if not toma.exists():
        avisos.append(f"{e['id']}: falta la toma (tomas/{e['id']}.mp4)"); continue
    D = dur(toma)
    guion = guion_de(e)
    tira = hoja_de_cuadros(toma, [x + 0.5 for x in range(0, int(D), 5)], B / f"tira_{e['id']}.jpg", ancho=200, cols=5)
    if not guion:
        filas.append(f"| {e['id']} | {D:.1f} s | (sin diálogo) | — | — | — | {Path(tira).name if tira else '—'} |"); continue
    ini, fin, hay = recorte_por_voz(toma)
    if not hay:
        avisos.append(f"{e['id']}: NO SE OYE VOZ. Relanza esta toma.")
        filas.append(f"| {e['id']} | {D:.1f} s | sin voz | — | — | ⚠ | {Path(tira).name if tira else '—'} |"); continue
    pal = palabras_de(toma, ini, fin, guion, B / "cache", A.modelo)
    if pal is None:
        avisos.append(f"{e['id']}: sin whisper no se pueden contar las palabras (python -m pip install faster-whisper).")
        continue
    a2, b2 = afinar_con_palabras(toma, ini, fin, pal)
    pal, parecido = con_ortografia_del_guion(pal, guion)
    if len(pal) < 2:
        avisos.append(f"{e['id']}: casi no se entiende nada. Relanza esta toma."); continue
    t0, t1 = pal[0][1], pal[-1][2]
    hab = max(0.1, t1 - t0)
    ps = len(pal) / hab
    ter = hab / 3
    def vel(k):
        a, b = t0 + ter * k, t0 + ter * (k + 1)
        n = sum(1 for w in pal if a <= (w[1] + w[2]) / 2 < b)
        return n / ter
    v1, v3 = vel(0), vel(2)
    marca = []
    if ps > 4.0:
        marca.append(f"rápida ({ps:.1f} p/s)")
    if v3 > v1 * 1.15 and v3 > 3.2:
        marca.append(f"acelera al final ({v1:.1f} → {v3:.1f} p/s)")
    if parecido < 0.6:
        marca.append(f"dice otra cosa (parecido {parecido:.0%})")
    if marca:
        avisos.append(f"{e['id']}: " + ", ".join(marca))
    filas.append(f"| {e['id']} | {D:.1f} s | {a2:.2f}–{b2:.2f} s | {ps:.1f} | {v1:.1f} → {v3:.1f} | "
                 f"{parecido:.0%} {'⚠' if marca else 'OK'} | {Path(tira).name if tira else '—'} |")
    print(f"{'⚠' if marca else 'OK'} {e['id']}: {ps:.1f} p/s · primer tercio {v1:.1f} → último {v3:.1f} · parecido {parecido:.0%}")

num = int(E.get("episodio") or 1)
FINAL = EP / f"FINAL_ep{num:02d}.mp4"
extra = []
if FINAL.exists():
    r = sh("ffmpeg", "-hide_banner", "-nostats", "-i", FINAL, "-af", "ebur128", "-f", "null", "-", ok=False)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    lufs = float(m[-1]) if m else None
    D = dur(FINAL)
    hoja_de_cuadros(FINAL, [D * (i + 0.5) / 12 for i in range(12)], B / "tira_FINAL.jpg", ancho=220, cols=6)
    extra = ["", f"## FINAL · {FINAL.name}", f"- Duración: {D:.1f} s",
             f"- Volumen: {lufs:.1f} LUFS (meta ≈ −16)" if lufs is not None else "- Volumen: no se pudo medir",
             "- Tira del episodio: tira_FINAL.jpg"]
    if lufs is not None and not (-18.5 <= lufs <= -13.5):
        avisos.append(f"FINAL: volumen {lufs:.1f} LUFS, lejos de −16.")

doc = ["# Verificación · " + EP.name, "",
       "| toma | largo | voz (desde–hasta) | p/s | 1.er → último tercio | parecido al guion | tira |",
       "|---|---|---|---|---|---|---|"] + filas + extra + ["", "## Avisos", ""] + ([f"- {x}" for x in avisos] or ["- Ninguno."])
(B / "VERIFICACION.md").write_text("\n".join(doc) + "\n", encoding="utf-8")
print("\n".join(["", "Avisos:"] + (["  - " + x for x in avisos] or ["  ninguno"])))
print("Detalle:", B / "VERIFICACION.md")
