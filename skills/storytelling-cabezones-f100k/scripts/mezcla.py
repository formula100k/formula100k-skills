#!/usr/bin/env python3
"""uv run --with numpy python3 mezcla.py <corto> [salida.mp4]
mudo.mp4 + voces + música y efectos fabricados aquí mismo (sin licencias). Usa datos.json, que escribe render.mjs."""
import json,os,sys,subprocess,wave
import numpy as np
os.chdir(sys.argv[1] if len(sys.argv)>1 else '.');SAL=sys.argv[2] if len(sys.argv)>2 else 'FINAL.mp4'
D=json.load(open('datos.json'));V=json.load(open('tiempos.json',encoding='utf-8'));SR=48000;N=int(D['frames']/24*SR);r=np.random.default_rng(7)
def grave(s,fc=2600):   # filtro por FFT: nada agudo
    F=np.fft.rfft(s);f=np.fft.rfftfreq(len(s),1/SR);return np.fft.irfft(F/(1+(f/fc)**6),len(s))
def tono(f0,f1,d,ca): n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR)*np.exp(-t*ca)
def ruido(d,forma,fc): n=int(d*SR);return grave(r.standard_normal(n),fc)*forma(np.linspace(0,1,n))
EF={'pop':lambda:tono(230,520,.11,26),'golpe':lambda:tono(120,42,.42,10)+.25*ruido(.42,lambda u:np.exp(-u*22),500),'swish':lambda:2.2*ruido(.34,lambda u:np.sin(np.pi*u)**2,1500),
 'papel':lambda:1.6*ruido(.26,lambda u:np.sin(np.pi*u)*(.5+.5*np.sign(np.sin(u*46))),2300),'burbuja':lambda:np.concatenate([tono(180,330,.08,18),tono(240,470,.1,20)])}
# clima: acordes (Hz) · segundos por acorde · brillo
AC={'calma':([[110,164.8,220,277.2],[98,146.8,196,246.9]],6,900),'misterio':([[98,146.8,196,233.1],[87.3,130.8,174.6,207.7]],7,600),'esperanza':([[130.8,196,261.6,329.6],[98,146.8,246.9,293.7],[110,164.8,220,329.6],[87.3,174.6,220,261.6]],4,1300),
 'tension':([[82.4,123.5,164.8,174.6]],5,450),'juego':([[130.8,196,261.6,311.1],[116.5,174.6,233.1,293.7]],2.4,1200)}
def musica(c,d):
    if c=='silencio': return np.zeros(int(d*SR))
    A,s,fc=AC[c];n=int(d*SR);o=np.zeros(n+SR*3);k=0
    while k*s<d:
        L=int((s+2.5)*SR);t=np.arange(L)/SR;e=np.minimum(1,t/1.6)*np.minimum(1,(s+2.5-t)/2.2);y=np.zeros(L)
        for j,f in enumerate(A[k%len(A)]):
            for q in(-.0025,.0025): y+=np.sin(2*np.pi*f*(1+q)*t+.7*j+.25*np.sin(2*np.pi*.21*t+j))/(1+j*.35)
        i=int(k*s*SR);m=min(L,len(o)-i);o[i:i+m]+=(y*e)[:m]
        for z in range(int(s*(2 if c=='juego' else 1))):   # nota suelta encima
            g=tono(*(2*[A[k%len(A)][(z*3+k)%4]*2]),1.4,3.2);p=i+int((z+.5)*s/int(s*(2 if c=='juego' else 1))*SR);m=min(len(g),len(o)-p);
            if m>0:o[p:p+m]+=1.1*g[:m]
        k+=1
    o=grave(o[:n],fc);return o/(np.sqrt(np.mean(o**2))+1e-9)
voz=np.zeros(N)
for v in V:
    w=wave.open(v['f']);s=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;i=int(v['t0']*SR);m=min(len(s),N-i);voz[i:i+m]+=s[:m]
mus=np.zeros(N);C=D['climas'] or [[0,'calma']]
for i,(t,c) in enumerate(C):
    if c not in AC and c!='silencio': sys.exit(f'No existe el clima «{c}». Hay: silencio, '+', '.join(AC))
    fin=C[i+1][0] if i+1<len(C) else N/SR;a=max(0,t-(.4 if i else 0));d=min(N/SR,fin+.6)-a;s=musica(c,d);e=np.ones(len(s));z=int(.6*SR);e[:z]=np.linspace(0,1,z)[:len(e)] if i else 1;e[-z:]*=np.linspace(1,0,min(z,len(e)));p=int(a*SR);m=min(len(s),N-p);mus[p:p+m]+=(s*e)[:m]
k=int(.25*SR);env=np.sqrt(np.convolve(np.pad(voz**2,(k//2,k-k//2-1)),np.ones(k)/k,'valid')) if k<6000 else None
if env is None:
    cs=np.cumsum(np.insert(voz**2,0,0));i0=np.clip(np.arange(N)-k//2,0,N);i1=np.clip(np.arange(N)+k//2,0,N);env=np.sqrt(np.maximum(0,cs[i1]-cs[i0])/k)
mus*=.05/(1+np.minimum(env,.12)*11)   # baja sola cuando alguien habla
ef=np.zeros(N)
for t,n,g in D['sonidos']:
    if n not in EF: sys.exit(f'No existe el sonido «{n}». Hay: '+', '.join(EF))
    s=EF[n]();s=grave(np.concatenate([s,np.zeros(400)]));s=s/np.max(np.abs(s))*g*.42;i=int(t*SR);m=min(len(s),N-i)
    if m>0:ef[i:i+m]+=s[:m]
y=voz+mus+ef;f=.5;y[-int(f*SR):]*=np.linspace(1,0,int(f*SR));pk=np.max(np.abs(y));y=y/max(1,pk/.95)
w=wave.open('mezcla.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','mudo.mp4','-i','mezcla.wav','-map','0:v','-map','1:a','-af','acompressor=threshold=0.18:ratio=3:attack=8:release=120,loudnorm=I=-14:TP=-1.8:LRA=7,aresample=48000','-ac','2','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',SAL],check=True)
print(SAL,f'{N/SR:.1f} s ·',len(D['sonidos']),'efectos')
