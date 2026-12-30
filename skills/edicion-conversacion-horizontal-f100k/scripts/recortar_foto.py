"""Quita el fondo de fotos (BiRefNet). uso: uv run --python 3.12 --with onnxruntime --with pillow --with numpy python3 recortar_foto.py foto1.jpg [foto2.jpg …]
Deja r_foto1.png al lado de cada una, ya ajustada al objeto."""
import subprocess,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageOps
import onnxruntime as ort
if len(sys.argv)<2: raise SystemExit(__doc__)
MOD=Path.home()/'.cache/formula100k/birefnet-general.onnx'
if not MOD.exists():
    MOD.parent.mkdir(parents=True,exist_ok=True); tmp=MOD.with_suffix('.tmp')
    subprocess.run(['curl','-fL','-o',str(tmp),'https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-epoch_244.onnx'],check=True); tmp.replace(MOD)
s=ort.InferenceSession(str(MOD),providers=['CPUExecutionProvider']); M,D=np.array([.485,.456,.406]),np.array([.229,.224,.225])
for r in map(Path,sys.argv[1:]):
    im=ImageOps.exif_transpose(Image.open(r)).convert('RGB'); im.thumbnail((2400,2400))
    x=((np.asarray(im.resize((1024,1024),3))/255-M)/D).astype('float32').transpose(2,0,1)[None]
    y=1/(1+np.exp(-s.run(None,{s.get_inputs()[0].name:x})[0][0,0])); a=Image.fromarray((y*255).astype('uint8')).resize(im.size,3); im.putalpha(a)
    caja=a.point(lambda v:255*(v>40)).getbbox()
    if not caja: print(r.name,'→ no encontré un objeto claro: usa otra foto'); continue
    sal=r.with_name(f'r_{r.stem}.png'); im.crop(caja).save(sal); print(sal)
