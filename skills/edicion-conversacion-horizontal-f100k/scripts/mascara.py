"""Recorte de BORRADOR de la persona (RVM, procesador, un cuadro de cada dos), para planear textos antes del recorte final. uso, desde la carpeta del proyecto:
  uv run --python 3.12 --with onnxruntime --with pillow --with numpy python3 mascara.py
Lee _g/f y escribe _g/m."""
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
import onnxruntime as ort
MOD=Path.home()/'.cache/formula100k/rvm_resnet50_fp32.onnx'
if not MOD.exists():
    MOD.parent.mkdir(parents=True,exist_ok=True); tmp=MOD.with_suffix('.tmp')
    subprocess.run(['curl','-fL','-o',str(tmp),'https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_resnet50_fp32.onnx'],check=True); tmp.replace(MOD)
s=ort.InferenceSession(str(MOD),providers=['CPUExecutionProvider']); rec=[np.zeros((1,1,1,1),np.float32)]*4
F=sorted(Path('_g/f').glob('*.jpg')); Path('_g/m').mkdir(exist_ok=True)
if not F: raise SystemExit('No hay cuadros en _g/f: corre antes el paso de los cuadros.')
for k,(i,f) in enumerate([(0,F[0])]*8+list(enumerate(F))[::2]):                       # calienta con el primer cuadro repetido
    im=Image.open(f).convert('RGB').resize((960,540)); x=np.asarray(im,np.float32).transpose(2,0,1)[None]/255
    _,p,*rec=s.run(None,dict(src=x,r1i=rec[0],r2i=rec[1],r3i=rec[2],r4i=rec[3],downsample_ratio=np.array([.5],np.float32)))
    if k>=8:
        a=Image.fromarray((p[0,0]*255).astype('uint8')).resize((1920,1080),2)
        for g in F[i:i+2]: a.save(f'_g/m/{g.stem}.png',compress_level=1)
print(len(F),'máscaras de borrador en _g/m')
