#!/usr/bin/env python3
"""Acabado de cine: grano, halo en las luces y bordes suaves. No gasta créditos (lo hace ffmpeg).

Uso:
  python3 acabado.py imagen.png --serie mi-serie                → aplica el acabado de la ficha visual
  python3 acabado.py toma.mp4 --perfil sueno --nivel fuerte
  python3 acabado.py imagen.png --serie mi-serie --comparar     → una hoja: sin acabado, suave, normal y fuerte
Perfiles: sueno · niebla · pasion · espia · cuento.   montar.py lo aplica solo, antes de poner las letras.
"""
import argparse, json, subprocess, sys
from pathlib import Path

# hal: halo de las luces · tinte del halo · pre: color antes · curva: color de película · grano · viñeta · borde: dónde empieza a suavizar
PERFILES = {
    "sueno": dict(hal=.45, sig=14, umbral=.60, tinte=("0/0 0.5/0.56 1/1", "0/0 0.5/0.50 1/0.94", "0/0 0.5/0.42 1/0.86"), pre="null",
                  curva=("0/0 0.5/0.49 1/1", "0/0.015 0.3/0.31 1/1", "0/0.005 0.5/0.48 1/0.97"), eq="contrast=1.06:gamma=0.95",
                  grano=18, vin="PI/4.5", borde="PI/2.9"),
    "niebla": dict(hal=.48, sig=18, umbral=.52, tinte=("0/0 0.5/0.56 1/1", "0/0 0.5/0.51 1/0.95", "0/0 0.5/0.40 1/0.82"),
                   pre="colorchannelmixer=rr=0.34:rg=0.52:rb=0.14:gr=0.34:gg=0.52:gb=0.14:br=0.34:bg=0.52:bb=0.14",
                   curva=("0/0.04 0.22/0.22 0.55/0.60 0.85/0.89 1/0.96", "0/0.03 0.22/0.19 0.55/0.54 0.85/0.83 1/0.91",
                          "0/0.025 0.22/0.15 0.55/0.43 0.85/0.71 1/0.80"), eq="contrast=1.08:gamma=0.96", grano=19, vin="PI/4.3", borde="PI/2.8"),
    "pasion": dict(hal=.38, sig=15, umbral=.58, tinte=("0/0 0.5/0.60 1/1", "0/0 0.5/0.48 1/0.92", "0/0 0.5/0.38 1/0.80"), pre="eq=saturation=1.16",
                   curva=("0/0.01 0.25/0.26 0.60/0.64 1/0.99", "0/0.008 0.50/0.50 1/0.96", "0/0.012 0.50/0.47 1/0.92"),
                   eq="contrast=1.05:gamma=0.98", grano=14, vin="PI/5.2", borde="PI/3.1"),
    "espia": dict(hal=.44, sig=16, umbral=.54, tinte=("0/0 0.5/0.53 1/0.99", "0/0 0.5/0.53 1/0.98", "0/0 0.5/0.49 1/0.93"), pre="eq=saturation=0.92",
                  curva=("0/0.02 0.50/0.49 0.85/0.88 1/0.98", "0/0.025 0.45/0.47 0.85/0.88 1/0.98", "0/0.02 0.50/0.48 0.85/0.85 1/0.94"),
                  eq="contrast=1.04:gamma=0.99", grano=24, vin="PI/4.7", borde="PI/2.75"),
    "cuento": dict(hal=.26, sig=14, umbral=.62, tinte=("0/0 0.5/0.56 1/1", "0/0 0.5/0.50 1/0.95", "0/0 0.5/0.42 1/0.86"), pre="eq=saturation=1.06",
                   curva=("0/0 0.5/0.51 1/1", "0/0 0.5/0.50 1/0.99", "0/0 0.5/0.48 1/0.96"), eq="contrast=1.02:gamma=1.0",
                   grano=6, vin="PI/6", borde="PI/3.4"),
}
NIVELES = {"suave": (.72, .70, 3.6, .12), "normal": (1, 1, 5.2, .17), "fuerte": (1.25, 1.30, 7.2, .24)}   # halo, grano, borde, difusión


def filtro(perfil, nivel, w, h, fps, dur, previo="null", foto=False):
    """Grafo de ffmpeg de [0:v] a [v]. Todo el color va en RGB (gbrp): en YUV el halo vira a magenta."""
    p, (mh, mg, borde, dif) = PERFILES[perfil], NIVELES[nivel]
    c = lambda t: f"curves=r='{t[0]}':g='{t[1]}':b='{t[2]}'"
    k = max(w / 1080, .4)                        # el desenfoque es proporcional al tamaño
    return (f"color=c=white:s={w}x{h}:r={fps}:d={dur + 1:.3f},format=gray,vignette=angle={p['borde']},"
            f"curves=all='0/0 0.48/0.08 0.80/0.92 1/1',format=gbrp[mask];"
            f"[0:v]{previo},scale={w}:{h},{p['pre']},format=gbrp,split[a][b];[b]gblur=sigma={2.2 * k:.2f}[bb];"
            f"[a][bb]blend=all_mode=normal:all_opacity={1 - dif:.3f},split[nit][c];[c]gblur=sigma={borde * k:.2f}[bor];"
            f"[bor][nit][mask]maskedmerge=planes=7,split[base][d];"
            f"[d]curves=all='0/0 {p['umbral']}/0 1/1',{c(p['tinte'])},gblur=sigma={p['sig'] * k:.2f}[hal];"
            f"[base][hal]blend=all_mode=screen:all_opacity={min(.75, p['hal'] * mh):.3f},{c(p['curva'])},eq={p['eq']},"
            f"format={'yuv444p' if foto else 'yuv420p'},noise=alls={max(3, round(p['grano'] * mg))}:allf={'u' if foto else 't+u'},"
            f"vignette={p['vin']}[v]")


def de_ficha(serie):
    """(perfil, nivel) de mi-serie/ficha_visual.json, o None si no hay ficha o dice «ninguno»."""
    f = Path(serie) / "ficha_visual.json"
    if not f.exists():
        return None
    a = json.loads(f.read_text(encoding="utf-8")).get("acabado", {})
    if a.get("perfil") not in PERFILES or a.get("nivel") not in NIVELES:
        return None
    return a["perfil"], a["nivel"]


def _medir(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration",
                        "-of", "json", str(p)], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout); s = d["streams"][0]
    return s["width"] // 2 * 2, s["height"] // 2 * 2, s["r_frame_rate"], float(d.get("format", {}).get("duration") or 0)


def aplicar(ent, sal, perfil, nivel):
    w, h, fps, dur = _medir(ent)
    foto = Path(ent).suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(ent), "-filter_complex", filtro(perfil, nivel, w, h, 24 if foto else fps, 1 if foto else dur, foto=foto), "-map", "[v]"]
    cmd += ["-frames:v", "1"] if foto else ["-map", "0:a?", "-t", f"{dur:.3f}", "-c:a", "copy", "-c:v", "libx264", "-crf", "17", "-preset", "medium"]
    r = subprocess.run(cmd + [str(sal)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        sys.exit("ffmpeg no pudo poner el acabado:\n" + r.stderr[-1200:])
    return sal


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada"); ap.add_argument("--salida"); ap.add_argument("--serie", default="mi-serie")
    ap.add_argument("--perfil", choices=PERFILES); ap.add_argument("--nivel", choices=NIVELES); ap.add_argument("--comparar", action="store_true")
    A = ap.parse_args()
    ent = Path(A.entrada)
    if not ent.exists():
        sys.exit(f"No encuentro {ent}")
    f = de_ficha(A.serie) or (None, None)
    perfil, nivel = A.perfil or f[0], A.nivel or f[1] or "normal"
    if not perfil:
        sys.exit("No sé qué acabado usar: falta la ficha visual (skill biblia-de-mi-serie) o la opción --perfil.")
    if not A.comparar:
        sal = Path(A.salida) if A.salida else ent.with_name(f"{ent.stem}_acabado{ent.suffix}")
        print("LISTO:", aplicar(ent, sal, perfil, nivel)); return
    if ent.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
        sys.exit("--comparar es para una imagen.")
    from PIL import Image
    vistas = [Image.open(ent).convert("RGB")]
    for n in NIVELES:
        t = ent.with_name(f"_{ent.stem}_{n}.png"); aplicar(ent, t, perfil, n)
        vistas.append(Image.open(t).convert("RGB")); t.unlink()
    H = min(1280, vistas[0].height)
    vistas = [v.resize((round(v.width * H / v.height), H)) for v in vistas]
    hoja = Image.new("RGB", (sum(v.width for v in vistas) + 12 * 3, H), "white"); x = 0
    for v in vistas:
        hoja.paste(v, (x, 0)); x += v.width + 12
    sal = Path(A.salida) if A.salida else ent.with_name(f"{ent.stem}_comparar.jpg")
    hoja.save(sal, quality=93)
    print("LISTO (de izquierda a derecha: sin acabado · suave · normal · fuerte):", sal)


if __name__ == "__main__":
    main()
