"""Sonido de Vendaval hecho por código: viento, latidos, golpe, papel y un fondo grave. Nada agudo ni música ajena.
Uso: uv run --with numpy python sonido.py video.mp4 [salida.mp4]   (sin salida: video-con-sonido.mp4)
Si mueves escenas en window.draw, cambia los cuadros de aquí."""
import os, subprocess, sys, tempfile, wave
import numpy as np
if len(sys.argv) < 2: sys.exit(__doc__)
VID = sys.argv[1]; SAL = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(VID)[0] + '-con-sonido.mp4'
SR, FPS, CUADROS = 48000, 24, 176
LATIDOS = [30, 42, 52, 60, 66]; GRITO = 71; CORTES = [73, 94, 97, 100]; VIENTO = 103; FINAL = 137
N = int(SR * CUADROS / FPS); t = np.arange(N) / SR; s = lambda c: c / FPS
rng = np.random.default_rng(7)

def banda(lo, hi, n=N):
    """ruido entre lo y hi Hz, con bordes suaves y volumen 1"""
    f = np.fft.rfftfreq(n, 1 / SR); g = 1 / (1 + (lo / np.maximum(f, 1)) ** 6) / (1 + (f / hi) ** 8)
    y = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * g, n); return y / y.std()
curva = lambda pts: np.interp(t, [s(c) for c, _ in pts], [v for _, v in pts])
def pon(x, y, c, v):
    i = int(s(c) * SR); y = y[:N - i]; x[i:i + len(y)] += y * v
def golpe(f0, f1, dur, caida):
    u = np.arange(int(dur * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-u * 18)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u * caida) * np.minimum(1, u * 400)
def papel(dur=.16):
    n = int(dur * SR); u = np.linspace(0, 1, n); return banda(250, 1500, n) * np.sin(np.pi * u ** .6) ** 2

def pista(lado):
    x = np.zeros(N); r = 1 + .3 * np.sin(2 * np.pi * .55 * t + lado) + .2 * np.sin(2 * np.pi * 1.3 * t + 2 * lado)  # ráfagas
    x += banda(90, 480) * r * .05 * curva([(0, .5), (55, 1), (69, .15), (71, 1), (176, 1)])                 # aire en calma
    x += banda(60, 900) * r * .17 * curva([(0, 0), (70, 0), (72, 1), (93, .9), (94, .25), (102, .25), (104, 1), (136, .8), (142, .22), (176, .05)])  # vendaval
    x += banda(30, 130) * .10 * curva([(0, 0), (50, 0), (69, 1), (70, 0), (72, 1.3), (94, .5), (104, 1), (137, .5), (176, 0)])                         # rugido
    for c in LATIDOS:
        pon(x, golpe(85, 48, .3, 16), c, .30 + .2 * (c > 55)); pon(x, golpe(75, 44, .3, 18), c + 5, .2)
    pon(x, golpe(150, 38, 1.4, 3.2), GRITO, .75)
    for c in CORTES: pon(x, papel(), c, .11); pon(x, golpe(110, 50, .3, 14), c, .3)
    pon(x, golpe(120, 42, .8, 5), VIENTO, .45); pon(x, golpe(90, 40, 1.2, 3.5), FINAL, .3)
    for f, v in [(98, 1), (146.8, .7), (196, .45), (246.9, .3)]:                                                                                        # la luna
        x += v * .05 * np.sin(2 * np.pi * f * t + lado * .6) * (1 + .15 * np.sin(2 * np.pi * .7 * t + f)) * curva([(0, .35), (55, .5), (66, 0), (137, 0), (150, 1), (168, .8), (176, 0)])
    return x
y = np.stack([pista(0), pista(1)], 1); y = np.tanh(y * 1.3)
F = np.fft.rfft(y, axis=0); f = np.fft.rfftfreq(N, 1 / SR); F *= (1 / (1 + (f / 2300) ** 12))[:, None]; y = np.fft.irfft(F, N, axis=0)
y *= .84 / np.abs(y).max(); fin = int(.12 * SR); y[-fin:] *= np.linspace(1, 0, fin)[:, None]; y[:480] *= np.linspace(0, 1, 480)[:, None]
P = np.abs(np.fft.rfft(y[:, 0])) ** 2; print(f'Energía sobre 3 kHz: {100 * P[f > 3000].sum() / P.sum():.4f} %')
w = os.path.join(tempfile.mkdtemp(), 's.wav')
with wave.open(w, 'wb') as a: a.setnchannels(2); a.setsampwidth(2); a.setframerate(SR); a.writeframes((y * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SAL], check=True); print('Listo:', SAL)
