"""caras.py <video> <tiempos.json> <salida.json>

Busca caras en el video en los segundos pedidos, para que las letras no las tapen.
Usa OpenCV (python -m pip install opencv-python-headless) con el detector YuNet de assets/modelos
y, si no puede, el detector clásico que trae OpenCV. Si OpenCV no está, sale con código 2 y las
letras van arriba (Claude igual revisa los cuadros a ojo).
Salida: {"t": [[x, y, w, h], ...], ...} en píxeles del video final (1080x1920).
"""
import json
import sys
from pathlib import Path

try:
    import cv2
except ImportError:
    print("No está OpenCV (python -m pip install opencv-python-headless)")
    sys.exit(2)

video, tiempos, salida = sys.argv[1], json.loads(Path(sys.argv[2]).read_text()), sys.argv[3]
yunet = Path(__file__).resolve().parent.parent / "assets" / "modelos" / "yunet.onnx"
SW, SH = 540, 960
det = None
try:
    det = cv2.FaceDetectorYN.create(str(yunet), "", (SW, SH), 0.6)
except Exception:
    det = None
haar = None
if det is None:
    haar = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def buscar(fr):
    fr = cv2.resize(fr, (SW, SH))
    if det is not None:
        _, f = det.detect(fr)
        return [] if f is None else [[float(v) * 2 for v in r[:4]] for r in f]
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    return [[float(v) * 2 for v in r] for r in haar.detectMultiScale(g, 1.1, 5, minSize=(40, 40))]


out = {}
cap = cv2.VideoCapture(video)
fps = cap.get(cv2.CAP_PROP_FPS) or 24
pedidos = sorted((int(round(t * fps)), t) for t in tiempos)
k, i = 0, 0
while k < len(pedidos):
    ok = cap.grab()
    if not ok:
        break
    while k < len(pedidos) and pedidos[k][0] == i:
        ok, fr = cap.retrieve()
        out[f"{pedidos[k][1]:.3f}"] = buscar(fr) if ok else []
        k += 1
    while k < len(pedidos) and pedidos[k][0] < i:
        k += 1
    i += 1
Path(salida).write_text(json.dumps(out))
print("caras revisadas en", len(out), "momentos")
