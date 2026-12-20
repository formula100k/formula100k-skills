#!/usr/bin/env python3
"""Revisa una toma de Happy Wan antes de aprobarla.

Uso: python3 verificar.py mi-serie/ep01/tomas/esc01.mp4

1. Tira de cuadros (escNN_tira.jpg): mírala para ver si los personajes se parecen a sus hojas,
   si hay letras o logos, si alguien cambió de ropa o de lugar.
2. Ritmo de la voz (si hay transcriptor): palabras por segundo por tramo.
   ⚠ arriba de 4 p/s, o si el último tercio va más rápido que el primero (el modelo aceleró el final).
Necesita ffmpeg. Para el ritmo usa faster-whisper (pip install faster-whisper) o openai-whisper si están.
"""
import os, subprocess, sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
f = sys.argv[1]
b = os.path.splitext(f)[0]

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                           capture_output=True, text=True).stdout.strip() or 0)
paso = max(dur / 12, 0.5)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", f"fps=1/{paso:.2f},scale=200:-1,tile=6x2",
                "-frames:v", "1", b + "_tira.jpg"])
print(f"Tira de cuadros: {b}_tira.jpg ({dur:.1f} s)")

segs = None
try:
    from faster_whisper import WhisperModel
    m = WhisperModel("small", compute_type="int8")
    segs = [(s.start, s.end, s.text.strip()) for s in m.transcribe(f, language="es")[0]]
except ImportError:
    try:
        import whisper
        r = whisper.load_model("small").transcribe(f, language="es")
        segs = [(s["start"], s["end"], s["text"].strip()) for s in r["segments"]]
    except ImportError:
        print("△ No hay transcriptor. Instálalo con: pip install faster-whisper  (y vuelve a correr esto)")

if segs:
    alertas = 0
    for a, z, t in segs:
        r = len(t.split()) / max(z - a, 0.1)
        marca = "⚠" if r > 4.0 else " "
        alertas += r > 4.0
        print(f"{marca} {a:5.1f}-{z:5.1f} s  {r:4.1f} p/s  {t[:90]}")
    if len(segs) >= 3:
        n = max(1, len(segs) // 3)
        rit = lambda ss: sum(len(t.split()) for _, _, t in ss) / max(sum(z - a for a, z, _ in ss), 0.1)
        ini, fin = rit(segs[:n]), rit(segs[-n:])
        if fin > ini * 1.25:
            alertas += 1
            print(f"⚠ El final va más rápido ({fin:.1f} p/s) que el principio ({ini:.1f} p/s): el modelo aceleró.")
    tot = sum(len(t.split()) for _, _, t in segs)
    print(f"{tot} palabras · termina de hablar en {segs[-1][1]:.1f} s · {'⚠ revisar' if alertas else 'ritmo OK ✓'}")
