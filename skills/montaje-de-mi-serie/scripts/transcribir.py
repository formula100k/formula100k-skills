"""transcribir.py <audio.wav> <salida.json> [--modelo small] [--texto "guion"]

Saca cada palabra con su tiempo real. Usa faster-whisper y, si no está, openai-whisper.
Si no hay ninguno, sale con código 2 y un mensaje (montar.py usa entonces los tiempos del guion).
Para instalar (Claude lo hace):  python -m pip install faster-whisper
"""
import argparse
import json
import sys

ap = argparse.ArgumentParser()
ap.add_argument("audio"); ap.add_argument("salida")
ap.add_argument("--modelo", default="small"); ap.add_argument("--texto", default="")
a = ap.parse_args()
pista = (a.texto or "")[:800] or None   # el guion ayuda a escribir bien nombres y palabras raras

pal = []
try:
    from faster_whisper import WhisperModel
    import wave
    import numpy as np
    with wave.open(a.audio, "rb") as wf:          # se lee aquí para no depender de PyAV
        audio = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768.0
    m = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language="es", word_timestamps=True, vad_filter=False,
                           initial_prompt=pista, condition_on_previous_text=False)
    for s in segs:
        for w in (s.words or []):
            if w.word.strip():
                pal.append([w.word.strip(), round(w.start, 3), round(w.end, 3)])
    motor = "faster-whisper"
except ImportError:
    try:
        import whisper
        m = whisper.load_model(a.modelo)
        r = m.transcribe(a.audio, language="es", word_timestamps=True, initial_prompt=pista,
                         condition_on_previous_text=False)
        for s in r["segments"]:
            for w in s.get("words", []):
                if w["word"].strip():
                    pal.append([w["word"].strip(), round(w["start"], 3), round(w["end"], 3)])
        motor = "openai-whisper"
    except ImportError:
        print("No hay whisper instalado (python -m pip install faster-whisper)")
        sys.exit(2)

with open(a.salida, "w", encoding="utf-8") as f:
    json.dump({"motor": motor, "modelo": a.modelo, "palabras": pal}, f, ensure_ascii=False)
print(motor, len(pal), "palabras")
