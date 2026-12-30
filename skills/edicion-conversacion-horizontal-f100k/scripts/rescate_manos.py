"""Rescata manos rápidas que el recorte fino pierde por un cuadro. uso, desde la carpeta del proyecto:
  uv run --python 3.12 --with onnxruntime --with pillow --with numpy --with scipy python3 rescate_manos.py base_corte.mov.edl.json
Pasa RVM (sigue el movimiento) por cada tramo del corte y suma a _g/mf SOLO los trozos grandes que falten -> _g/mz (editar.py lo prefiere)."""
import sys,json,os,subprocess
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
from scipy import ndimage as nd
MOD=next((p for p in(Path.home()/'.cache/formula100k/rvm_resnet50_fp32.onnx',) if p.exists()),None)
def tramo(ab):
    import onnxruntime as ort
    a,b,mod=ab; o=ort.SessionOptions(); o.intra_op_num_threads=3; s=ort.InferenceSession(mod,o,providers=['CPUExecutionProvider']); rec=[np.zeros((1,1,1,1),np.float32)]*4; r=[]
    orden=list(range(min(b,a+12),a,-1))+list(range(a,b+1))          # arranca al revés para que el primer cuadro ya tenga memoria
    for j,k in enumerate(orden):
        f=Path(f'_g/f/{k:05d}.jpg'); x=np.asarray(Image.open(f).convert('RGB'),np.float32).transpose(2,0,1)[None]/255
        _,p,*rec=s.run(None,dict(src=x,r1i=rec[0],r2i=rec[1],r3i=rec[2],r4i=rec[3],downsample_ratio=np.array([.3],np.float32)))
        m=Path(f'_g/mf/{k:05d}.png')
        if j<len(orden)-(b-a+1) or not m.exists(): continue
        fino=np.asarray(Image.open(m).convert('L'),np.float32)/255; v=p[0,0]; h=(v>.45)&(fino<.5)
        q=nd.binary_opening(h[::4,::4],iterations=4); lab,n=nd.label(q); c=x[0,:,::4,::4]*255; rojo=c[0]-c[2]; cuerpo=(fino[::4,::4]>.9)&(c.mean(0)>100)
        piel=.6*np.median(rojo[cuerpo]) if cuerpo.sum()>200 else 50   # una mano tiene su tono de piel; el hueco entre brazo y torso, no
        q=np.isin(lab,[i for i in range(1,n+1) if (lab==i).sum()>q.size*.0025 and rojo[lab==i].mean()>piel]) if n else q
        area=0
        if q.any():
            z=nd.binary_dilation(q,iterations=6); z=np.asarray(Image.fromarray((z*255).astype('uint8')).resize((fino.shape[1],fino.shape[0]),2),np.float32)/255
            z=nd.gaussian_filter(z,5); fino=np.maximum(fino,v*z); area=q.mean()*100
        Image.fromarray((fino*255).astype('uint8')).save(f'_g/mz/{k:05d}.png',compress_level=1)
        if area: r.append((round(k/30,2),round(float(area),2)))
    return r
if __name__=='__main__':
    if not MOD:
        MOD=Path.home()/'.cache/formula100k/rvm_resnet50_fp32.onnx'; MOD.parent.mkdir(parents=True,exist_ok=True)
        subprocess.run(['curl','-fL','-o',str(MOD),'https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_resnet50_fp32.onnx'],check=True)
    Path('_g/mz').mkdir(exist_ok=True); N=len(list(Path('_g/f').glob('*.jpg'))); T=[]; c=0.
    for a,b in json.load(open(sys.argv[1],encoding='utf8')):
        i=round(c*30)+1; c+=b-a; T.append((i,min(N,round(c*30)),str(MOD)))
    T=[t for t in T if t[0]<=t[1]]; T[-1]=(T[-1][0],N,T[-1][2])
    with ProcessPoolExecutor(5) as ex: r=sum(ex.map(tramo,sorted(T,key=lambda t:t[0]-t[1])),[])
    print('cuadros con rescate (segundo, % de pantalla):',sorted(r))
