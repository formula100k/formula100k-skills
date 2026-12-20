"""Herramientas compartidas del montaje (Mac y Windows, Python 3.9+).

Lo usan montar.py y verificar.py. No hace falta correrlo solo.
"""
import json
import math
import re
import shutil
import subprocess
import sys
import unicodedata
from array import array
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
FUENTES = SKILL / "assets" / "fuentes"
MODELOS = SKILL / "assets" / "modelos"

W, H, FPS = 1080, 1920, 24

# En Windows la consola a veces no entiende acentos: que nunca se caiga por eso.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def falta_ffmpeg():
    """Devuelve un texto con cómo instalar ffmpeg si no está, o None si está todo bien."""
    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        return None
    if sys.platform.startswith("win"):
        como = ("En Windows: abre PowerShell y corre  winget install --id Gyan.FFmpeg -e\n"
                "Después cierra y vuelve a abrir la terminal (y Claude Code) para que lo encuentre.")
    elif sys.platform == "darwin":
        como = ("En Mac: corre  brew install ffmpeg\n"
                "Si no tienes Homebrew, primero instálalo con la línea que aparece en https://brew.sh")
    else:
        como = "En Linux: sudo apt install ffmpeg  (o el gestor de paquetes de tu sistema)."
    return "No encuentro ffmpeg (es el programa que corta y une el video).\n" + como


def sh(*a, ok=True):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if ok and r.returncode != 0:
        raise RuntimeError("Falló: " + " ".join(str(x) for x in a[:6]) + " …\n" + r.stderr[-1500:])
    return r


def dur(p):
    return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration",
                    "-of", "csv=p=0", p).stdout.strip())


def ruta_concat(p):
    """Ruta escrita para las listas de ffmpeg (sirve en Mac y Windows)."""
    return "file '" + Path(p).resolve().as_posix().replace("'", "'\\''") + "'"


def norm(s):
    """Palabras en minúscula, sin acentos ni signos (para comparar)."""
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return [w for w in "".join(c if c.isalnum() else " " for c in s).split() if w]


def cargar_escenas(ep):
    f = Path(ep) / "escenas.json"
    if not f.exists():
        sys.exit(f"No encuentro {f}. Primero corre la skill guion-de-episodio.")
    return json.loads(f.read_text(encoding="utf-8"))


def guion_de(esc):
    return " ".join(l.get("texto", "") for l in esc.get("lineas", [])).strip()


# ---------------------------------------------------------------- energía de la voz
def energia(video, paso=0.02):
    """dB por ventana de 20 ms del audio de la toma (sin numpy)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000",
                        "-f", "s16le", "-"], capture_output=True)
    a = array("h"); a.frombytes(r.stdout[: len(r.stdout) // 2 * 2])
    n = int(16000 * paso)
    out = []
    for i in range(0, len(a) - n + 1, n):
        s = 0
        for v in a[i:i + n]:
            s += v * v
        out.append(10 * math.log10(s / n + 1e-9) - 90.3)   # 0 dB = escala completa
    return out, paso


def recorte_por_voz(video, lead=0.12, tail=0.30):
    """Dónde empieza y termina la voz de verdad (no confía en whisper, que estira la última palabra
    y pone la primera en 0,0). Devuelve (ini, fin, hay_voz)."""
    db, paso = energia(video)
    D = dur(video)
    if not db:
        return 0.0, D, False
    orden = sorted(db)
    piso = orden[int(len(orden) * 0.10)]
    pico = orden[int(len(orden) * 0.98)]
    umbral = max(piso + 10, pico - 30)
    if pico - piso < 12:            # toma muda o puro ruido
        return 0.0, D, False
    voz = [v > umbral for v in db]
    seguidas, ini_i, fin_i = 0, None, None
    for i, v in enumerate(voz):       # primera racha de ≥ 80 ms
        seguidas = seguidas + 1 if v else 0
        if seguidas >= 4:
            ini_i = i - 3; break
    seguidas = 0
    for i in range(len(voz) - 1, -1, -1):
        seguidas = seguidas + 1 if voz[i] else 0
        if seguidas >= 4:
            fin_i = i + 4; break
    if ini_i is None or fin_i is None or fin_i <= ini_i:
        return 0.0, D, False
    ini = max(0.0, ini_i * paso - lead)
    fin = min(D, fin_i * paso + tail)
    return round(ini, 3), round(fin, 3), True


def afinar_con_palabras(video, ini, fin, pal, lead=0.12, tail=0.30):
    """Con whisper ya hecho: la voz empieza donde SUBE la energía que contiene la primera palabra y
    termina donde BAJA después del inicio de la última (no se usa el final que whisper estira).
    Sirve cuando la toma trae ambiente o música al principio o al final. Devuelve (ini, fin)."""
    if not pal:
        return ini, fin
    db, paso = energia(video)
    D = dur(video)
    orden = sorted(db)
    piso, pico = orden[int(len(orden) * 0.10)], orden[int(len(orden) * 0.98)]
    umbral = max(piso + 10, pico - 24)
    voz = [v > umbral for v in db]
    # inicio: desde el final de la primera palabra hacia atrás mientras haya voz (huecos de ≤ 60 ms)
    i = min(len(voz) - 1, int((ini + pal[0][2]) / paso)); hueco = 0
    while i > 0 and hueco <= 3:
        i -= 1
        hueco = 0 if voz[i] else hueco + 1
    a = max(0.0, (i + hueco) * paso - lead)
    # final: desde el inicio de la última palabra hacia adelante mientras haya voz (huecos de ≤ 120 ms)
    i0 = int((ini + pal[-1][1]) / paso); i = i0; hueco = 0
    while i < len(voz) - 1 and hueco <= 6 and (i - i0) * paso < 1.6:
        i += 1
        hueco = 0 if voz[i] else hueco + 1
    b = min(D, (i - hueco) * paso + tail)
    a = max(a, ini - 0.5)
    return round(a, 3), round(max(b, a + 0.5), 3)


# ---------------------------------------------------------------- transcripción (con caché)
def palabras_de(toma, ini, fin, guion, cache_dir, modelo="small"):
    """Palabras con su tiempo (segundos desde `ini`). Usa whisper si está; si no, devuelve None.
    Guarda el resultado para no transcribir dos veces lo mismo."""
    cache_dir = Path(cache_dir); cache_dir.mkdir(parents=True, exist_ok=True)
    st = Path(toma).stat()
    clave = f"{Path(toma).name}|{st.st_size}|{int(st.st_mtime)}|{ini:.3f}|{fin:.3f}|{modelo}"
    cf = cache_dir / (Path(toma).stem + "_palabras.json")
    if cf.exists():
        c = json.loads(cf.read_text(encoding="utf-8"))
        if c.get("clave") == clave:
            return c["palabras"]
    wav = cache_dir / (Path(toma).stem + "_voz16k.wav")
    sh("ffmpeg", "-v", "error", "-y", "-ss", f"{ini:.3f}", "-t", f"{fin - ini:.3f}", "-i", toma,
       "-vn", "-ac", "1", "-ar", "16000", wav)
    salida = cache_dir / (Path(toma).stem + "_whisper.json")
    r = subprocess.run([sys.executable, str(AQUI / "transcribir.py"), str(wav), str(salida),
                        "--modelo", modelo, "--texto", guion], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0 or not salida.exists():
        ult = ((r.stdout or "") + (r.stderr or "")).strip().splitlines()
        print("   (sin whisper: " + (ult[-1] if ult else "no respondió") + ")")
        return None
    pal = json.loads(salida.read_text(encoding="utf-8"))["palabras"]
    cf.write_text(json.dumps({"clave": clave, "palabras": pal}, ensure_ascii=False), encoding="utf-8")
    return pal


def palabras_del_guion(esc, D_toma, ini, fin):
    """Plan B sin whisper: los tiempos del escenas.json escalados al largo real de la toma."""
    total = float(esc.get("duracion") or 0) or D_toma
    k = D_toma / total if total else 1.0
    out = []
    for l in esc.get("lineas", []):
        ws = l.get("texto", "").split()
        if not ws:
            continue
        a, b = float(l.get("ini", 0)) * k - ini, float(l.get("fin", 0)) * k - ini
        if b <= a:
            b = a + 0.35 * len(ws)
        letras = sum(len(w) for w in ws) or 1
        t = a
        for w in ws:
            d = (b - a) * len(w) / letras
            out.append([w, round(max(0, t), 3), round(max(0, t + d), 3)])
            t += d
    return [w for w in out if w[2] > 0 and w[1] < fin - ini]


def con_ortografia_del_guion(pal, guion):
    """Deja los tiempos de whisper pero escribe las palabras como en el guion cuando se reconocen
    (whisper escribe «Colmo» por «colmo» o nombres raros). Lo que la toma dijo de más se queda."""
    import difflib
    gw = guion.split()
    if not gw or not pal:
        return pal, 0.0
    a = [" ".join(norm(w[0])) for w in pal]
    b = [" ".join(norm(w)) for w in gw]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out = [list(w) for w in pal]
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ("equal",) or (op == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                out[i1 + k][0] = gw[j1 + k]
    return out, sm.ratio()


def hoja_de_cuadros(video, tiempos, salida, ancho=270, cols=6):
    """Junta varios cuadros del video en una sola imagen (para revisarlos de un vistazo)."""
    import tempfile
    tiempos = list(tiempos)
    if not tiempos:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        for i, t in enumerate(tiempos):
            sh("ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t):.3f}", "-i", video, "-frames:v", "1",
               "-vf", f"scale={ancho}:-2", Path(tmp) / f"c{i:03d}.jpg", ok=False)
        filas = math.ceil(len(tiempos) / cols)
        sh("ffmpeg", "-v", "error", "-y", "-i", Path(tmp) / "c%03d.jpg",
           "-vf", f"tile={cols}x{filas}:padding=4:color=black", "-frames:v", "1", "-q:v", "3", salida, ok=False)
    return salida if Path(salida).exists() else None
