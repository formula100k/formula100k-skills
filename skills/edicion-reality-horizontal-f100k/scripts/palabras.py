"""Transcribe con el segundo exacto de cada palabra. uso: palabras.py base_corte.mov palabras.json [--idioma es]"""
import sys, json, subprocess as sp
import numpy as np
from faster_whisper import WhisperModel
idi = sys.argv[sys.argv.index('--idioma') + 1] if '--idioma' in sys.argv else 'es'
voz = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
def oir(disp): return list(WhisperModel('large-v3-turbo', device=disp, compute_type='int8').transcribe(voz, language=idi, word_timestamps=True, condition_on_previous_text=False)[0])
try: S = oir('auto')
except Exception as e: print('sigo con el procesador:', e); S = oir('cpu')
W = [[w.word.strip(), round(float(w.start), 2), round(float(w.end), 2)] for s in S for w in s.words if w.word.strip()]
# a veces una palabra sale estirada sobre una pausa: se queda con su tramo de voz más largo
e = np.sqrt(np.convolve(voz ** 2, np.ones(480) / 480, 'same')[::160] + 1e-9); U = np.percentile(e, 90) * .16
for w in W:
    if w[2] - w[1] <= .9: continue
    i = int(w[1] * 100); q = e[i:int(w[2] * 100)] > U; tr = []; a = None; z = 0
    for k, v in enumerate([*q, *[False] * 13]):
        if v: a = k if a is None else a; z = k
        elif a is not None and k - z > 12: tr.append((a, z)); a = None
    if tr: a, z = max(tr, key=lambda x: x[1] - x[0]); w[1], w[2] = round(max(w[1], w[1] + a / 100 - .04), 2), round(min(w[2], w[1] + z / 100 + .08), 2)
if not W: sys.exit('✗ No se oye ninguna palabra: revisa que la toma tenga sonido.')
json.dump(W, open(sys.argv[2], 'w', encoding='utf8'), ensure_ascii=False)
print(' '.join(f'{i}:{w}@{a:.2f}' for i, (w, a, _) in enumerate(W)))
