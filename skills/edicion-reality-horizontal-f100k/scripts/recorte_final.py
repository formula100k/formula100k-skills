"""Recorte FINO de la persona (BiRefNet en la tarjeta gráfica). uso, desde la carpeta del proyecto:
  PYTORCH_ENABLE_MPS_FALLBACK=1 uv run --python 3.12 --with torch --with torchvision --with pillow --with onnx --with onnx2torch --with onnxslim python3 recorte_final.py plan.json
Lee _g/f y escribe _g/mf (reality.py las prefiere sobre _g/m). Solo hace los cuadros con una palabra detrás de la persona; si se corta, al repetirlo sigue donde quedó."""
import sys,os,json,time,subprocess
from pathlib import Path
import numpy as np,torch,onnx
from PIL import Image
import onnx2torch.node_converters.gather as G, onnx2torch.node_converters.split as SP
from onnx2torch import convert
MOD=Path.home()/'.cache/formula100k/birefnet-1024.onnx'
if not MOD.exists():                                   # una vez: baja el modelo (~930 MB) y lo simplifica
    MOD.parent.mkdir(parents=True,exist_ok=True); o=MOD.parent/'birefnet-general.onnx'
    if not o.exists():
        o=MOD.parent/'birefnet-general.onnx'; subprocess.run(['curl','-fL','-o',str(o),'https://github.com/danielgatis/rembg/releases/download/v0.0.0/BiRefNet-general-epoch_244.onnx'],check=True)
    ent=onnx.load(str(o)).graph.input[0].name; tmp=MOD.with_suffix('.tmp.onnx')
    subprocess.run(['onnxslim',str(o),str(tmp),'--input-shapes',f'{ent}:1,3,1024,1024'],check=True); tmp.rename(MOD)
# ── lo que onnx2torch no trae
def gnd(data,indices,batch_dims=0):
    b=batch_dims; N=int(np.prod(data.shape[:b],dtype=int)); d=data.reshape(N,*data.shape[b:]); i=indices.long().reshape(N,-1,indices.shape[-1]); k=i.shape[-1]
    a=torch.arange(N,device=d.device)[:,None].expand(N,i.shape[1]); return d[(a,*[i[...,j] for j in range(k)])].reshape(*indices.shape[:-1],*d.shape[1+k:])
for c in list(vars(G).values()):
    if isinstance(c,type) and hasattr(c,'_gather_nd'): c._gather_nd=staticmethod(gnd)
def uno(c):
    f=c.forward
    def g(self,x,*a):
        r=f(self,x,*a); return r[0] if isinstance(r,(tuple,list)) and len(r)==1 else r
    c.forward=g
for c in list(vars(SP).values()):
    if isinstance(c,type) and c.__module__==SP.__name__ and 'forward' in vars(c): uno(c)
dev='mps' if torch.backends.mps.is_available() else 'cuda' if torch.cuda.is_available() else 'cpu'
n=convert(onnx.load(str(MOD))).eval()
for q in n.modules():
    if isinstance(q,torch.nn.LayerNorm): q.normalized_shape=tuple(q.weight.shape)
n=n.to(dev)
P=json.load(open(sys.argv[1])); E=P['escenas']; F=sorted(Path('_g/f').glob('*.jpg')); out=Path('_g/mf'); out.mkdir(exist_ok=True); L=[]
PAL=json.load(open('palabras.json'))
for i,e in enumerate(E):                               # solo los cuadros donde una palabra pasa por detrás
    if not e.get('detras'): continue
    a=min(PAL[g['w']][1] for g in e['detras'])-.1; z=E[i+1]['t'] if i+1<len(E) else P['dur']; L+=range(max(0,int(max(a,e['t'])*30)-1),min(len(F),int(z*30)+2))
L=[F[k] for k in sorted(set(L))]; L=[f for f in L if not (out/f'{f.stem}.png').exists() or (out/f'{f.stem}.png').stat().st_mtime<f.stat().st_mtime]
print(len(L),'cuadros en',dev,flush=True); M,D=np.array([.485,.456,.406]),np.array([.229,.224,.225]); t0=time.time()
with torch.no_grad():
    for k,f in enumerate(L):
        im=Image.open(f).convert('RGB'); x=torch.tensor(((np.asarray(im.resize((1024,1024),3))/255-M)/D).astype('float32').transpose(2,0,1)[None]).to(dev)
        y=n(x); y=(y[-1] if isinstance(y,(list,tuple)) else y).sigmoid()[0,0].cpu().numpy()
        tmp=out/f'{f.stem}.tmp'; Image.fromarray((y*255).astype('uint8')).resize(im.size,3).save(tmp,'PNG'); os.replace(tmp,out/f'{f.stem}.png')
        if k%50==0: print(k,f'{time.time()-t0:.0f}s',flush=True)
print('listo',f'{time.time()-t0:.0f}s')
