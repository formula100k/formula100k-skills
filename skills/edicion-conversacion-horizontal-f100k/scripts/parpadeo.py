import numpy as np
from PIL import Image
from pathlib import Path
L=sorted(Path('_g/mz').glob('*.png')); A={int(p.stem):np.asarray(Image.open(p).resize((480,270)),np.float32)/255 for p in L}
r=[]
for k in A:
    if k-1 in A and k+1 in A:
        a,b,c=A[k-1],A[k],A[k+1]; r.append((float(((np.abs(b-(a+c)/2)>.5)&(np.abs(a-c)<.2)).mean()*100),k/30))
r.sort(reverse=True); print('parpadeo % de pantalla: peores',[(round(x,2),round(t,2)) for x,t in r[:8]],'mediana',round(np.median([x for x,_ in r]),3))
