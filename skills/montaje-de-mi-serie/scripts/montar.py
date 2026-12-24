"""montar.py <mi-serie/epNN> [opciones]  →  mi-serie/epNN/FINAL_epNN.mp4 (vertical 1080x1920)

Monta el episodio por código, sin editar nada a mano:
 1. Recorta la entrada y la cola muda de cada toma por la ENERGÍA de la voz.
 2. Une las tomas con corte seco (micro fundido de audio de 8 ms para que no haya pops).
 3. Escala 480p → 1080x1920 con lanczos + nitidez suave, y pone el acabado de cine de la ficha visual
    (grano, halo en las luces y bordes suaves). Las letras van encima, limpias.
 4. Letras de cine: EB Garamond, conectores chicos blancos y la palabra clave grande en itálica
    crema, palabra por palabra con corte seco, sombra suave sin cuadro negro, y esquivando las caras.
 5. Sonido: voces a −16 LUFS; música solo si hay un archivo tuyo en mi-serie/musica/ (baja sola
    bajo la voz); efectos graves y suaves en los cambios de escena. Nada sobre ~3 kHz.

Opciones:
  --rotulo            nombre de la serie + lugar de la primera escena al inicio (texto quieto)
  --acabado normal    suave | normal | fuerte | ninguno (por defecto, el de mi-serie/ficha_visual.json)
  --sin-efectos       sin el soplo grave en los cambios de escena
  --modelo small      modelo de whisper (tiny, base, small, medium). small es buen equilibrio
  --reemplazar        si ya hay un FINAL, lo guarda en _anteriores/ y hace uno nuevo
  --solo esc01,esc03  monta solo esas escenas (para probar rápido)

Necesita: ffmpeg y Pillow. Recomendados: faster-whisper (tiempos reales) y opencv-python-headless (caras).
"""
import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (FPS, afinar_con_palabras, hoja_de_cuadros, FUENTES, H, W, cargar_escenas, con_ortografia_del_guion, dur, falta_ffmpeg,
                   guion_de, norm, palabras_de, palabras_del_guion, recorte_por_voz, ruta_concat, sh)

from acabado import NIVELES, de_ficha, filtro

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    sys.exit("Falta Pillow (dibuja las letras). Instálalo con:  python -m pip install pillow")

ap = argparse.ArgumentParser()
ap.add_argument("episodio")
ap.add_argument("--rotulo", action="store_true")
ap.add_argument("--sin-efectos", action="store_true")
ap.add_argument("--modelo", default="small")
ap.add_argument("--reemplazar", action="store_true")
ap.add_argument("--solo", default="")
ap.add_argument("--acabado", choices=[*NIVELES, "ninguno"])
A = ap.parse_args()

if falta_ffmpeg():
    sys.exit(falta_ffmpeg())

EP = Path(A.episodio).resolve()
SERIE = EP.parent
E = cargar_escenas(EP)
num = int(E.get("episodio") or int("".join(c for c in EP.name if c.isdigit()) or 1))
FINAL = EP / f"FINAL_ep{num:02d}.mp4"
B = EP / "montaje"; B.mkdir(exist_ok=True)
CACHE = B / "cache"

if FINAL.exists() and not A.reemplazar:
    print(f"AVISO: ya existe {FINAL.name}. No lo toco.\n"
          f"Si quieres uno nuevo, vuelve a correr con --reemplazar (el anterior se guarda en {EP.name}/_anteriores/).")
    sys.exit(3)

# ------------------------------------------------------------------ 0 · tomas
escenas = E.get("escenas", [])
if A.solo:
    quiero = {x.strip() for x in A.solo.split(",") if x.strip()}
    escenas = [e for e in escenas if e["id"] in quiero]
faltan = [e["id"] for e in escenas if not (EP / "tomas" / f"{e['id']}.mp4").exists()]
if faltan:
    sys.exit("Faltan estas tomas en " + str(EP / "tomas") + ": " + ", ".join(faltan) +
             "\nGenéralas con la skill happy-wan-480p (o cambia el nombre del archivo a escNN.mp4).")
if not escenas:
    sys.exit("No hay escenas para montar en escenas.json.")

# ------------------------------------------------------------------ 1 · recorte por voz + transcripción
print("1/6 · Midiendo la voz de cada toma…")
info = []
for e in escenas:
    toma = EP / "tomas" / f"{e['id']}.mp4"
    D = dur(toma)
    guion = guion_de(e)
    if guion:
        ini, fin, hay = recorte_por_voz(toma)
        if not hay:
            ini, fin = 0.0, D
    else:                                   # escena sin diálogo: se usa entera (máx. su duración)
        ini, fin, hay = 0.0, min(D, float(e.get("duracion") or D)), False
    pal = palabras_de(toma, ini, fin, guion, CACHE, A.modelo) if guion else []
    fuente = "whisper"
    if pal is None:
        # sin whisper la energía no distingue voz de música de fondo: el final no pasa de la última
        # línea del guion (escalada a la toma) + 1,5 s
        k = D / float(e.get("duracion") or D)
        ult = max((float(l.get("fin", 0)) for l in e.get("lineas", [])), default=0) * k
        if ult > 0:
            fin = min(fin, max(ini + 1.0, ult + 1.5))
        pal, fuente = palabras_del_guion(e, D, ini, fin), "tiempos del guion"
    if fuente == "whisper" and pal:
        a2, b2 = afinar_con_palabras(toma, ini, fin, pal)
        pal = [[w[0], round(w[1] + ini - a2, 3), round(w[2] + ini - a2, 3)] for w in pal]
        ini, fin = a2, b2
    pal, parecido = con_ortografia_del_guion(pal, guion) if (guion and fuente == "whisper") else (pal, 1.0 if pal else 0.0)
    # quita palabras que whisper inventa en el silencio final o antes del recorte
    largo = fin - ini
    pal = [w for w in pal if w[1] < largo - 0.05]
    info.append(dict(e=e, toma=toma, D=D, ini=ini, fin=fin, pal=pal, fuente=fuente, parecido=parecido, hay_voz=hay))
    print(f"   {e['id']}: {D:5.1f} s → se usa {ini:5.2f}–{fin:5.2f} ({fin - ini:4.1f} s) · {len(pal)} palabras ({fuente})"
          + (f" · parecido al guion {parecido:.0%}" if fuente == "whisper" else ""))

# ------------------------------------------------------------------ 2 · cortar, escalar y unir
print("2/6 · Cortando, escalando a 1080x1920 y uniendo con corte seco…")
FADE = 0.008
VF = (f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
      "unsharp=5:5:0.55:5:5:0.0")
ACAB = de_ficha(SERIE)
if A.acabado == "ninguno":
    ACAB = None
elif A.acabado and ACAB:
    ACAB = (ACAB[0], A.acabado)
elif A.acabado:
    sys.exit("Para usar --acabado hace falta mi-serie/ficha_visual.json con una estética (skill biblia-de-mi-serie).")
print(f"   acabado de cine: {ACAB[0]} · {ACAB[1]}" if ACAB else "   sin acabado de cine (solo un grano leve)")
lista, t, cortes = [], 0.0, []
for i, s in enumerate(info):
    nfr = max(1, round((s["fin"] - s["ini"]) * FPS)); d = nfr / FPS
    o = B / f"seg{i:02d}.mkv"
    sh("ffmpeg", "-v", "error", "-y", "-ss", f"{s['ini']:.3f}", "-i", s["toma"], "-frames:v", nfr, "-filter_complex",
       filtro(*ACAB, W, H, FPS, d, previo=VF) if ACAB else f"[0:v]{VF},noise=alls=4:allf=t,format=yuv420p[v]",
       "-map", "[v]", "-map", "0:a",
       "-af", f"aresample=48000,aformat=channel_layouts=stereo,highpass=f=70,"
              f"afade=t=in:d={FADE},afade=t=out:st={max(0, d - FADE):.3f}:d={FADE},apad,atrim=0:{d:.4f}",
       "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "pcm_s16le", o)
    s["t0"], s["d"] = t, d
    if i:
        cortes.append(t)
    t += d
    lista.append(ruta_concat(o))
TOTAL = t
(B / "lista.txt").write_text("\n".join(lista) + "\n", encoding="utf-8")
sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B / "lista.txt", "-c", "copy", B / "base.mkv")

# ------------------------------------------------------------------ 3 · bloques de letras
print("3/6 · Armando las letras…")
DEBILES = set("a al de del la el los las un una unos unas y e o u en que con sin su sus tu tus mi mis te me se le "
              "les lo nos yo para por como es son era no ni si pero ya asi este esta ese esa muy tan mas hay "
              "fue va voy".split())


def lim(w):
    n = norm(w)
    return n[0] if n else ""


def limpio(w):
    return w.strip("¿?¡!.,:;…«»\"'()—-")


CLAVE_FIJA = set(norm((E.get("regalo") or {}).get("palabra", "")))      # la palabra del regalo siempre va grande
for s in info:
    for l in s["e"].get("lineas", []):
        for c in l.get("clave", []) or []:
            CLAVE_FIJA.update(norm(c))


def trozos(ws):
    """Bloques de 1 a 3 palabras: corta en la puntuación y en las pausas, nunca termina en conector
    y nunca deja un conector solo. No se pierde ninguna palabra."""
    out, cur = [], []
    for k, w in enumerate(ws):
        if cur and w[1] - cur[-1][2] > 0.6:            # pausa: empieza bloque nuevo
            out.append(cur); cur = []
        cur.append(w)
        pun = w[0][-1:] in ".?!:,;…"
        lleno = [x for x in cur if lim(x[0]) not in DEBILES]
        if pun or (len(cur) >= 3 and lleno) or len(cur) >= 5:
            arr = []
            if not pun:
                while len(cur) > 1 and lim(cur[-1][0]) in DEBILES:
                    arr.insert(0, cur.pop())
                if len(cur) == 1 and arr and len(cur) + len(arr) < 5:   # no dejar una palabra sola
                    cur += arr; continue
            out.append(cur); cur = arr
    if cur:
        out.append(cur)
    # un conector suelto se pega al bloque que sigue (o al anterior si es el último)
    limpio_ = []
    for i, c in enumerate(out):
        if all(lim(x[0]) in DEBILES for x in c):
            if i + 1 < len(out) and out[i + 1][0][1] - c[-1][2] < 0.6:
                out[i + 1] = c + out[i + 1]; continue
            if limpio_:
                limpio_[-1] += c; continue
        limpio_.append(c)
    return limpio_


def lineas_bloque(tz):
    """Línea 1 = conectores chicos; línea 2 = la palabra clave grande (y lo que la sigue)."""
    cand = [i for i, w in enumerate(tz) if lim(w[0]) in CLAVE_FIJA]
    if not cand:
        cand = [i for i, w in enumerate(tz) if lim(w[0]) not in DEBILES and (len(lim(w[0])) >= 4 or lim(w[0]).isdigit())]
        if not cand:                                   # «por pan»: la palabra con contenido aunque sea corta
            cand = [i for i, w in enumerate(tz) if lim(w[0]) not in DEBILES] or list(range(len(tz)))
        cand = sorted(cand, key=lambda i: (len(lim(tz[i][0])), i))[-1:]
    if not cand:
        return [[(limpio(w[0]), w[1], False) for w in tz]]
    k = cand[-1]
    l1 = [(limpio(w[0]), w[1], False) for w in tz[:k]]
    l2 = [(limpio(tz[k][0]), tz[k][1], True)] + [(limpio(w[0]), w[1], False) for w in tz[k + 1:]]
    return [[x for x in l if x[0]] for l in (l1, l2) if [x for x in l if x[0]]]


def forzado(s, t):
    """"letras": "arriba" | "abajo" puesto a mano en un plano (o en toda la escena) manda sobre el automático."""
    e = s["e"]
    k = s["D"] / float(e.get("duracion") or s["D"])
    en_toma = t - s["t0"] + s["ini"]
    for p in e.get("planos", []):
        if p.get("letras") and float(p.get("ini", 0)) * k <= en_toma < float(p.get("fin", 0)) * k:
            return p["letras"]
    return e.get("letras")


bloques = []
for s in info:
    fin_esc = s["t0"] + s["d"]
    ws = [[w[0], s["t0"] + w[1], s["t0"] + w[2]] for w in s["pal"] if limpio(w[0])]
    tzs = trozos(ws)
    for i, tz in enumerate(tzs):
        a = max(s["t0"], tz[0][1] - 0.04)
        b = tzs[i + 1][0][1] - 0.04 if i + 1 < len(tzs) else tz[-1][2] + 0.6
        b = min(b, tz[-1][2] + 1.0, fin_esc - 0.02)        # nunca pasa a la escena siguiente
        ln = lineas_bloque(tz)
        if ln:
            bloques.append(dict(a=a, b=b, ln=ln, esc=s["e"]["id"], forzar=forzado(s, a)))

# ------------------------------------------------------------------ 4 · dibujo + caras
REG, ITA = str(FUENTES / "EBGaramond.ttf"), str(FUENTES / "EBGaramond-Italic.ttf")
CREMA, BLANCO = (247, 240, 190), (255, 255, 255)
TC, TK, XMAX = 64, 124, 940
Y_ARRIBA, Y_ABAJO_FIN = 250, 1470          # abajo: el bloque termina antes de la zona de botones del celular


def gfont(p, sz, peso):
    f = ImageFont.truetype(p, max(8, int(sz)))
    try:
        f.set_variation_by_axes([peso])
    except Exception:
        pass
    return f


def medir(ln, fr, fk):
    fs = [fk if k else fr for _, _, k in ln]
    return sum(f.getlength(w) for (w, _, _), f in zip(ln, fs)) + sum(int(f.size * (0.24 if f is fr else 0.18)) for f in fs[:-1])


def fuentes(blq):
    esc = 1.0
    while True:
        fr, fk = gfont(REG, TC * esc, 440), gfont(ITA, TK * esc, 640)
        if max(medir(l, fr, fk) for l in blq["ln"]) <= XMAX or esc < 0.5:
            return fr, fk
        esc -= 0.04


def alto_bloque(blq):
    fr, fk = fuentes(blq)
    al = 0
    for i, ln in enumerate(blq["ln"]):
        cap = max((fk if k else fr).size * 0.72 for _, _, k in ln)
        al += cap + (int(cap * 0.18) + 14 if i < len(blq["ln"]) - 1 else 0)
    return al + fk.size * 0.25


def png_bloque(blq, hasta, path):
    """Dibuja el bloque con las palabras que ya se dijeron (las demás quedan en su lugar, invisibles)."""
    fr, fk = fuentes(blq)
    al = alto_bloque(blq)
    pad = 60
    capa = Image.new("RGBA", (W, int(al + 2 * pad)), (0, 0, 0, 0)); d = ImageDraw.Draw(capa); y = pad
    for i, ln in enumerate(blq["ln"]):
        fs = [fk if k else fr for _, _, k in ln]
        cap = max(f.size * 0.72 for f in fs); y += cap; x = W / 2 - medir(ln, fr, fk) / 2
        for (w, ti, k), f in zip(ln, fs):
            if ti - 0.04 <= hasta + 1e-6:
                d.text((x, y), w, font=f, fill=(CREMA if k else BLANCO) + (255,), anchor="ls")
            x += f.getlength(w) + int(f.size * (0.24 if f is fr else 0.18))
        if i < len(blq["ln"]) - 1:
            y += int(cap * 0.18) + 14
    a = capa.split()[3]
    som = Image.new("RGBA", capa.size, (0, 0, 0, 0)); som.putalpha(a.point(lambda v: int(v * 0.85)))
    halo = Image.new("RGBA", capa.size, (0, 0, 0, 0)); halo.putalpha(a.filter(ImageFilter.MaxFilter(7)).point(lambda v: int(v * 0.5)))
    capa = Image.alpha_composite(Image.alpha_composite(som.filter(ImageFilter.GaussianBlur(14)), halo.filter(ImageFilter.GaussianBlur(4))), capa)
    full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    full.alpha_composite(capa, (0, int(blq["y"] - pad)))
    full.save(path)


# caras (en un proceso aparte: OpenCV y whisper no conviven bien en el mismo)
print("4/6 · Buscando caras para que las letras no las tapen…")
T_ROTULO = (0.5, 1.5, 2.5)
momentos = sorted({round(x, 3) for b in bloques for x in (b["a"] + 0.1, (b["a"] + b["b"]) / 2, b["b"] - 0.1) if 0 <= x < TOTAL}
                  | {x for x in T_ROTULO if x < TOTAL})
(B / "momentos.json").write_text(json.dumps(momentos))
r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "caras.py"), str(B / "base.mkv"),
                    str(B / "momentos.json"), str(B / "caras.json")], capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
CARAS = json.loads((B / "caras.json").read_text()) if r.returncode == 0 and (B / "caras.json").exists() else None
if CARAS is None:
    print("   (sin detector de caras: las letras van arriba; revisa los cuadros a ojo)")


def choques(y0, y1, cajas):
    """Cuánto se monta el texto (y0–y1, al centro) sobre las caras (frente a barbilla)."""
    tot = 0
    for x, y, w, h in cajas:
        ya, yb = y - h * 0.15, y + h * 1.05            # un poco de frente y de barbilla
        xa, xb = x - w * 0.1, x + w * 1.1
        if xb < (W - XMAX) / 2 or xa > (W + XMAX) / 2:
            continue
        tot += max(0, min(y1, yb) - max(y0, ya)) * max(0, min(xb, (W + XMAX) / 2) - max(xa, (W - XMAX) / 2))
    return tot


registro = []
for blq in bloques:
    al = alto_bloque(blq)
    arriba = (Y_ARRIBA, Y_ARRIBA + al)
    abajo = (Y_ABAJO_FIN - al, Y_ABAJO_FIN)
    cajas = []
    if CARAS:
        for x in (blq["a"] + 0.1, (blq["a"] + blq["b"]) / 2, blq["b"] - 0.1):
            cajas += CARAS.get(f"{round(x, 3):.3f}", [])
    if blq["forzar"] in ("arriba", "abajo"):
        lugar = blq["forzar"]
    else:
        ca, cb = choques(*arriba, cajas), choques(*abajo, cajas)
        lugar = "arriba" if ca == 0 or ca <= cb * 0.5 else "abajo"
    blq["lugar"] = lugar
    blq["y"] = arriba[0] if lugar == "arriba" else abajo[0]
    pisa = choques(blq["y"], blq["y"] + al, cajas) > 0
    registro.append((blq["a"], blq["b"], blq["esc"], lugar, "TOCA CARA" if pisa else "",
                     " / ".join(" ".join(w for w, _, _ in l) for l in blq["ln"])))

print("5/6 · Dibujando las letras…")
TX = B / "letras"
if TX.exists():
    shutil.rmtree(TX)
TX.mkdir()
ev = []
for i, blq in enumerate(bloques):
    ts = sorted({blq["a"]} | {ti - 0.04 for ln in blq["ln"] for _, ti, _ in ln if blq["a"] < ti - 0.04 < blq["b"]})
    for j, t0 in enumerate(ts):
        t1 = ts[j + 1] if j + 1 < len(ts) else blq["b"]
        q = TX / f"b{i:03d}_{j}.png"; png_bloque(blq, t0, q); ev.append((round(t0, 3), round(t1, 3), q))

if A.rotulo:
    lugar = (escenas[0].get("lugar") or "").split(",")[0].strip()
    serie = E.get("serie") or ""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # el rótulo va arriba a la izquierda o abajo (debajo de las letras), donde no haya caras
    caj = [c for x in T_ROTULO for c in (CARAS or {}).get(f"{x:.3f}", [])]
    def toca(y0, y1):
        return sum(1 for x, yy, w, h in caj if x < 620 and yy - h * 0.15 < y1 and yy + h * 1.05 > y0)
    y = 230 if toca(120, 290) <= toca(1510, 1640) else 1600
    f1, f2 = gfont(ITA, 66, 600), gfont(REG, 38, 520)
    d.rectangle((90, y - 92, 150, y - 89), fill=CREMA + (255,))
    d.text((90, y), serie, font=f1, fill=CREMA + (255,), anchor="ls")
    cx = 92
    for ch in lugar.upper():
        d.text((cx, y + 56), ch, font=f2, fill=BLANCO + (255,), anchor="ls"); cx += f2.getlength(ch) + 4
    a3 = im.split()[3]; som = Image.new("RGBA", (W, H), (0, 0, 0, 0)); som.putalpha(a3.point(lambda v: int(v * 0.8)))
    Image.alpha_composite(som.filter(ImageFilter.GaussianBlur(12)), im).save(TX / "rotulo.png")
    ev.append((0.3, round(min(3.0, TOTAL), 3), TX / "rotulo.png"))

vacio = TX / "vacio.png"; Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(vacio)
bordes = sorted({0.0, round(TOTAL, 3)} | {x for a, b, _ in ev for x in (a, b) if 0 <= x <= TOTAL})
lines, cache = [], {}
for a, b in zip(bordes, bordes[1:]):
    if b - a < 0.001:
        continue
    act = tuple(str(q) for s0, e0, q in ev if s0 <= a + 1e-4 and e0 >= b - 1e-4)
    if not act:
        img = vacio
    elif len(act) == 1:
        img = act[0]
    else:
        img = cache.get(act)
        if not img:
            im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            for q in act:
                im.alpha_composite(Image.open(q).convert("RGBA"))
            img = TX / f"mezcla{len(cache):03d}.png"; im.save(img); cache[act] = img
    lines += [ruta_concat(img), f"duration {b - a:.3f}"]
lines += [ruta_concat(vacio)]
(B / "letras.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", B / "letras.txt",
   "-vf", f"fps={FPS},format=rgba", "-c:v", "qtrle", B / "letras.mov")

# ------------------------------------------------------------------ 5 · sonido
print("6/6 · Sonido (voces a −16 LUFS, sin agudos) y exportando…")
sh("ffmpeg", "-v", "error", "-y", "-i", B / "base.mkv", "-vn",
   "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000", "-ac", "2", "-c:a", "pcm_s16le", B / "voz.wav")
entradas = ["-i", B / "voz.wav"]; n_in = 1
mezcla = ["[0:a]asplit=2[voz][llave]"]
pistas = ["[voz]"]
musica = None
for ext in ("mp3", "wav", "m4a", "aac", "ogg", "flac"):
    hall = sorted((SERIE / "musica").glob(f"*.{ext}")) if (SERIE / "musica").exists() else []
    if hall:
        musica = hall[0]; break
if musica:
    entradas += ["-stream_loop", "-1", "-i", musica]; n_in += 1
    mezcla.append(f"[1:a]atrim=0:{TOTAL:.3f},aresample=48000,aformat=channel_layouts=stereo,highpass=f=60,lowpass=f=3000,"
                  f"volume=-20dB,afade=t=in:d=0.6,afade=t=out:st={max(0, TOTAL - 1.2):.3f}:d=1.2[m0];"
                  "[m0][llave]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[mus]")
    pistas.append("[mus]")
else:
    mezcla[0] = "[0:a]anull[voz]"
if cortes and not A.sin_efectos:
    k = n_in
    for j, tc in enumerate(cortes):
        entradas += ["-f", "lavfi", "-t", "0.55", "-i", "anoisesrc=c=brown:a=0.6:r=48000"]
        mezcla.append(f"[{k + j}:a]highpass=f=60,lowpass=f=700,afade=t=in:d=0.25,afade=t=out:st=0.25:d=0.3,"
                      f"volume=-14dB,aformat=channel_layouts=stereo,adelay={int(max(0, tc - 0.3) * 1000)}:all=1[fx{j}]")
        pistas.append(f"[fx{j}]")
if len(pistas) > 1:
    mezcla.append("".join(pistas) + f"amix=inputs={len(pistas)}:duration=first:normalize=0,alimiter=limit=0.89:level=false[a]")
else:
    mezcla.append("[voz]alimiter=limit=0.89:level=false[a]")
sh("ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(mezcla), "-map", "[a]",
   "-t", f"{TOTAL:.3f}", "-c:a", "pcm_s16le", B / "audio.wav")

if FINAL.exists():
    viejo = EP / "_anteriores"; viejo.mkdir(exist_ok=True)
    destino = viejo / f"FINAL_ep{num:02d}_{time.strftime('%Y%m%d-%H%M')}.mp4"
    shutil.move(str(FINAL), str(destino))
    print(f"   El FINAL anterior quedó guardado en {destino}")
sh("ffmpeg", "-v", "error", "-y", "-i", B / "base.mkv", "-i", B / "letras.mov", "-i", B / "audio.wav",
   "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "2:a",
   "-c:v", "libx264", "-crf", "18", "-maxrate", "14M", "-bufsize", "28M", "-preset", "medium", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k",
   "-ar", "48000", "-t", f"{TOTAL:.3f}", "-movflags", "+faststart", FINAL)

# ------------------------------------------------------------------ revisión para Claude
cuadros = [((b["a"] + b["b"]) / 2) for b in bloques]
paso = max(1, len(cuadros) // 12)
hoja_de_cuadros(FINAL, (cuadros[::paso][:12] or [TOTAL / 2]), B / "revision_letras.jpg")

rev = [f"# Revisión del montaje · {FINAL.name}", "", f"Duración: {TOTAL:.1f} s · {len(info)} tomas · {len(bloques)} bloques de letras"
       + (f" · acabado {ACAB[0]} {ACAB[1]}" if ACAB else " · sin acabado")
       + (f" · música: {musica.name}" if musica else " · sin música"), "",
       "| toma | largo original | se usa | p/s | palabras de | parecido al guion |", "|---|---|---|---|---|---|"]
for s in info:
    hab = (s["pal"][-1][2] - s["pal"][0][1]) if len(s["pal"]) > 1 else 0
    ps = len(s["pal"]) / hab if hab > 0 else 0
    rev.append(f"| {s['e']['id']} | {s['D']:.1f} s | {s['ini']:.2f}–{s['fin']:.2f} s | {ps:.1f}{' ⚠' if ps > 4 else ''} | {s['fuente']} | "
               + (f"{s['parecido']:.0%}{' ⚠ revisar' if s['parecido'] < 0.6 else ''}" if s["fuente"] == "whisper" else "—") + " |")
rev += ["", "## Letras (dónde quedó cada bloque)", "", "| desde | hasta | toma | lugar | aviso | texto |", "|---|---|---|---|---|---|"]
rev += [f"| {a:.2f} | {b:.2f} | {e} | {l} | {m} | {t} |" for a, b, e, l, m, t in registro]
(B / "REVISION.md").write_text("\n".join(rev) + "\n", encoding="utf-8")
malos = [x for x in registro if x[4]]
print(f"\nLISTO: {FINAL}  ({dur(FINAL):.1f} s)")
print(f"Revisión: {B / 'REVISION.md'}  ·  cuadros con letras: {B / 'revision_letras.jpg'}")
if malos:
    print(f"OJO: {len(malos)} bloques tocan una cara (están en REVISION.md). Se puede forzar \"letras\": \"arriba\"/\"abajo\" en esa escena.")
