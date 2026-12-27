#!/usr/bin/env python3
"""Acabado anime en post: limpia la textura de papel, anima «en doses/treses» y pone el revelado del estilo.
uso: acabado_anime.py entrada.mp4 salida.mp4 --estilo combate [--paso 2] [--limpieza 2] [--desde s --dur s]
Los cortes se respetan: cada plano reinicia su paso. Si la CÁMARA se mueve en el plano, ese plano queda a 24 (no salta)."""
import argparse,subprocess,cv2,numpy as np,os,tempfile
# linea: color (B,G,R) al que se tiñe la línea negra · brillo: bloom · sat · contraste
E={"combate":dict(linea=(24,26,44),brillo=.18,sat=.95,con=1.04),"pose":dict(linea=(18,8,14),brillo=.08,sat=1.12,con=1.06),
"silueta":dict(linea=None,brillo=.25,sat=1.15,con=1.10),"deporte":dict(linea=(28,34,58),brillo=.15,sat=1.03,con=1.0),
"tierno":dict(linea=(40,50,88),brillo=.14,sat=1.05,con=.98),"linea-viva":dict(linea=None,brillo=0,sat=1.0,con=1.0),
"cel90":dict(linea=None,brillo=.16,sat=.92,con=1.05),"pincel":dict(linea=None,brillo=0,sat=.85,con=.96)}
p=argparse.ArgumentParser(); p.add_argument("ent");p.add_argument("sal");p.add_argument("--estilo",choices=E,required=True)
p.add_argument("--paso",type=int,default=2);p.add_argument("--limpieza",type=int,default=2);p.add_argument("--desde",type=float,default=0);p.add_argument("--dur",type=float,default=0)
a=p.parse_args(); e=E[a.estilo]
cap=cv2.VideoCapture(a.ent); fps=cap.get(5); cap.set(1,int(a.desde*fps)); W,H=int(cap.get(3)),int(cap.get(4)); mx=int(a.dur*fps) or 10**9
def leer():
    n=0
    while n<mx:
        ok,f=cap.read()
        if not ok: break
        n+=1; yield f
def mini(f): return cv2.resize(f,(64,96),interpolation=cv2.INTER_AREA).astype(np.float32)
def gris(f): return cv2.cvtColor(cv2.resize(f,(240,int(240*H/W))),cv2.COLOR_BGR2GRAY)
def camara_movil(pl):
    """mediana del flujo en los bordes del cuadro: si el fondo entero se desplaza, es cámara."""
    if len(pl)<8: return False
    v=[]
    for i in np.linspace(0,len(pl)-5,4).astype(int):
        fl=cv2.calcOpticalFlowFarneback(gris(pl[i]),gris(pl[i+4]),None,.5,3,21,3,5,1.1,0); h,w=fl.shape[:2]; b=np.ones((h,w),bool); b[h//6:-h//6,w//6:-w//6]=False
        v.append(np.median(np.hypot(*fl[b].T))/4)
    return np.median(v)>.35
def look(f):
    for _ in range(a.limpieza): f=cv2.bilateralFilter(f,7,16,5)
    x=f.astype(np.float32)
    if e["linea"]:
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); bh=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)).astype(np.float32)-g
        k=(np.clip((bh-20)/40,0,1)*np.clip((90-g)/50,0,1))[...,None]*.8; x=np.maximum(x,x*(1-k)+np.array(e["linea"],np.float32)*k)
    if e["brillo"]:
        hi=np.clip((x-165)/90,0,1)*x; gl=cv2.GaussianBlur(hi,(0,0),W/45); x=255-(255-x)*(255-gl*e["brillo"])/255
    m=x.mean(2,keepdims=True); x=m+(x-m)*e["sat"]; x=(x-110)*e["con"]+110
    return np.clip(x,0,255).astype(np.uint8)
tmp=tempfile.mktemp(suffix=".mp4")
ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
est=[0,0]
def soltar(pl):
    mv=camara_movil(pl); paso=1 if mv else a.paso; est[0]+=1; est[1]+=mv
    for i,f in enumerate(pl):
        if i%paso==0: r=look(f).tobytes()
        ff.stdin.write(r)
pl=[];prev=None
for f in leer():
    s=mini(f)
    if prev is not None and (np.abs(s-prev).mean()>22 or len(pl)>=240): soltar(pl); pl=[]
    prev=s; pl.append(f)
if pl: soltar(pl)
ff.stdin.close(); ff.wait()
r=subprocess.run(["ffmpeg","-v","error","-y","-i",tmp,"-ss",str(a.desde)]+(["-t",str(a.dur)] if a.dur else [])+["-i",a.ent,"-map","0:v","-map","1:a?","-c:v","copy","-c:a","aac","-b:a","192k",a.sal]); os.path.exists(tmp) and os.remove(tmp)
print(f"{a.sal}: {est[0]} planos, {est[1]} con cámara móvil (quedan a 24)"); raise SystemExit(r.returncode)
