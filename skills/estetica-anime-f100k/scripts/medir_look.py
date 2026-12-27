#!/usr/bin/env python3
"""Mide si un video, hoja o cuadro se ve como el estilo de anime elegido.
uso: medir_look.py archivo [archivo...] [--estilo combate]     (python con opencv-python-headless y numpy)
plano = zonas lisas · textura = papel/grano · linea = cuánta tinta · linea_L = claridad de la línea (0 negro) · repetido = cuadros sostenidos"""
import cv2,sys,argparse,json,numpy as np
# rangos: salen de clips oficiales medidos el 26-dic-2026 (references/mediciones.md), con holgura. None = no se exige
R={ # plano_min, textura_max, linea_max, negro(min,max), luz(min,max), repetido_min
"combate":(45,32,3,(0,25),(28,75),10),"pose":(36,30,8,(0,25),(28,80),8),"silueta":(55,25,3,(15,95),(0,60),10),
"deporte":(48,28,5,(0,12),(40,90),10),"tierno":(44,26,7,(0,10),(50,95),10),"linea-viva":(55,22,6,(0,8),(55,95),20),
"cel90":(38,32,7,(0,30),(15,60),8),"pincel":(28,42,9,(0,8),(50,98),15)}
def cuadro(f):
    h,w=f.shape[:2]; k=(854*480/(h*w))**.5
    f=cv2.resize(f,(round(w*k),round(h*k)),interpolation=cv2.INTER_AREA)
    L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32); l=L[...,0]*100/255
    cols=l.max(0)>4; rows=l.max(1)>4; L=L[rows][:,cols]; l=l[rows][:,cols]
    if l.size<90000 or l.std()<8: return None
    m=cv2.blur(l,(5,5)); sd=np.sqrt(np.maximum(cv2.blur(l*l,(5,5))-m*m,0))
    ln=(cv2.morphologyEx(l,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))-l)>10; c=np.hypot(L[...,1]-128,L[...,2]-128)
    return dict(plano=100*(sd<.6).mean(),textura=100*((sd>=.6)&(sd<3)).mean(),linea=100*ln.mean(),
      linea_L=float(np.median(l[ln])) if ln.any() else np.nan,negro=100*(l<10).mean(),luz=float(np.median(l)),croma=float(c.mean()))
def medir(p):
    im=cv2.imread(p)
    if im is not None: return cuadro(im)
    cap=cv2.VideoCapture(p); fps=round(cap.get(5)) or 24; r=[];d=[];prev=None;i=0
    while True:
        ok,f=cap.read()
        if not ok: break
        s=cv2.cvtColor(cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is not None: d.append(np.percentile(np.abs(s-prev),99))
        prev=s
        if i%fps==fps//2:
            q=cuadro(f); r+= [q] if q else []
        i+=1
    if not r: raise SystemExit(f"{p}: no se pudo leer o está vacío")
    o={k:float(np.nanmedian([x[k] for x in r])) for k in r[0]}; o["repetido"]=100*float((np.array(d)<3).mean()); return o
if __name__=="__main__":
    a=argparse.ArgumentParser(); a.add_argument("arch",nargs="+"); a.add_argument("--estilo",choices=R); a=a.parse_args(); mal=0
    for p in a.arch:
        o=medir(p)
        if o is None: print(p,"cuadro vacío"); mal=1; continue
        print(p.split("/")[-1],json.dumps({k:round(v,1) for k,v in o.items()}))
        if a.estilo:
            pl,tx,li,ne,lu,rp=R[a.estilo]; F=[]
            if o["plano"]<pl: F.append(f"faltan zonas lisas ({o['plano']:.0f} < {pl})")
            if o["textura"]>tx: F.append(f"sobra textura de papel/grano ({o['textura']:.0f} > {tx})")
            if o["linea"]>li: F.append(f"demasiada tinta o rayado ({o['linea']:.1f} > {li})")
            if "repetido" in o:
                if not ne[0]<=o["negro"]<=ne[1]: F.append(f"negro fuera de rango ({o['negro']:.0f}, va {ne[0]}–{ne[1]})")
                if not lu[0]<=o["luz"]<=lu[1]: F.append(f"luz fuera de rango ({o['luz']:.0f}, va {lu[0]}–{lu[1]})")
                if o["repetido"]<rp: F.append(f"se mueve a 24 dibujos/s, parece IA ({o['repetido']:.0f} % sostenido < {rp})")
            print("  PASA" if not F else "  NO PASA: "+" · ".join(F)); mal|=bool(F)
    sys.exit(mal)
