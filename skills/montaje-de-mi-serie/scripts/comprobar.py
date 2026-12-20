"""comprobar.py · revisa que esté todo lo que necesita el montaje y dice cómo instalar lo que falte."""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import FUENTES, MODELOS, falta_ffmpeg

py = "py -m pip" if sys.platform.startswith("win") else "python3 -m pip"
ok = True
print(f"Python {sys.version.split()[0]} ({sys.executable})")
f = falta_ffmpeg()
print("ffmpeg: OK" if not f else "ffmpeg: FALTA\n  " + f.replace("\n", "\n  "))
ok &= not f
for mod, pip, para, obligatorio in (
        ("PIL", "pillow", "dibujar las letras", True),
        ("faster_whisper", "faster-whisper", "tiempos reales de cada palabra (si falta, usa los del guion)", False),
        ("cv2", "opencv-python-headless", "que las letras esquiven las caras (si falta, van arriba)", False)):
    hay = importlib.util.find_spec(mod) is not None
    if mod == "faster_whisper" and not hay:
        hay = importlib.util.find_spec("whisper") is not None
    estado = "OK" if hay else ("FALTA (obligatorio)" if obligatorio else "falta (recomendado)")
    print(f"{pip}: {estado} · sirve para {para}" + ("" if hay else f"\n  instalar: {py} install {pip}"))
    if obligatorio and not hay:
        ok = False
for a in ("EBGaramond.ttf", "EBGaramond-Italic.ttf"):
    if not (FUENTES / a).exists():
        print(f"Falta la letra {a} en {FUENTES}"); ok = False
if not (MODELOS / "yunet.onnx").exists():
    print("(no está assets/modelos/yunet.onnx: se usará el detector de caras básico de OpenCV)")
if sys.version_info >= (3, 14):
    print("Nota: con Python 3.14 o más nuevo, faster-whisper a veces no instala. Si falla, usa uv:\n"
          "  uv run -p 3.12 --with pillow --with faster-whisper --with opencv-python-headless python scripts/montar.py …")
print("\nTODO LISTO" if ok else "\nFalta algo obligatorio (arriba dice cómo instalarlo).")
sys.exit(0 if ok else 1)
