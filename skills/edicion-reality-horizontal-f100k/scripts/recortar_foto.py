"""Recorta el objeto principal de una foto y le quita el fondo. uso: recortar_foto.py entrada.jpg salida.png"""
import sys, urllib.request
from pathlib import Path
import numpy as np, onnxruntime as ort
from PIL import Image, ImageOps
MOD = Path.home() / '.cache/formula100k/isnet-general-use.onnx'
if not MOD.exists():
    MOD.parent.mkdir(parents=True, exist_ok=True); t = MOD.with_suffix('.tmp'); print('bajo el modelo para recortar fotos (una sola vez, ~170 MB)…', flush=True)
    urllib.request.urlretrieve('https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx', t); t.rename(MOD)
im = ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('RGB'); im.thumbnail((2400, 2400)); s = ort.InferenceSession(str(MOD), providers=['CPUExecutionProvider'])
x = np.asarray(im.resize((1024, 1024), 1), np.float32); x = (x / max(x.max(), 1) - .5).transpose(2, 0, 1)[None]; m = s.run(None, {s.get_inputs()[0].name: x})[0][0, 0]
m = (m - m.min()) / (m.max() - m.min() + 1e-6); a = Image.fromarray((m * 255).astype('uint8')).resize(im.size, 1); r = im.copy(); r.putalpha(a); a = np.asarray(a); y, x = np.where(a > 30)
if len(x) < a.size * .01: sys.exit('✗ No encontré un objeto claro en la foto: usa otra con el fondo más limpio.')
r = r.crop((max(0, x.min() - 6), max(0, y.min() - 6), x.max() + 6, y.max() + 6)); r.save(sys.argv[2]); print(sys.argv[2], r.size, '· ábrela y mira que no le falte un pedazo')
