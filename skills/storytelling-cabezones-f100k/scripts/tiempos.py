#!/usr/bin/env python3
"""uv run --with faster-whisper python3 tiempos.py <corto> [--modelo small]
voz/NN.* + lineas.json -> audio/NN.wav + tiempos.js: en qué segundo se dice cada palabra y cuánta energía hay (para la boca)."""
import json,os,sys,subprocess,glob,re,wave,array,math,difflib,unicodedata
a=[z for z in sys.argv[1:] if not z.startswith('--')];mod=sys.argv[sys.argv.index('--modelo')+1] if '--modelo' in sys.argv else 'small'
os.chdir(a[0] if a else '.');L=json.load(open('lineas.json',encoding='utf-8'));os.makedirs('audio',exist_ok=True)
nm=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
import numpy as np
from faster_whisper import WhisperModel
def pcm(f): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-']),np.float32)   # decodifica ffmpeg, no PyAV
W=WhisperModel(mod,compute_type='int8',cpu_threads=max(2,(os.cpu_count() or 4)//2))
R=[];t=0;mal=[]
for i,l in enumerate(L):
    src=sorted(f for f in glob.glob(f'voz/{i:02d}.*'))
    if not src: sys.exit(f'Falta el audio de la frase {i} en voz/{i:02d}.* («{l["texto"][:40]}…»)')
    w=f'audio/{i:02d}.wav';rec='silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src[0],'-vn','-af',f'{rec},atempo={l.get("vel",1)},loudnorm=I=-16:TP=-2','-ar','48000','-ac','1','-c:a','pcm_s16le',w],check=True)
    f=wave.open(w);N=f.getnframes();s=array.array('h',f.readframes(N));d=N/48000
    if d<.3: sys.exit(f'La frase {i} quedó vacía: revisa voz/{i:02d}')
    O=[(p.start,p.word) for g in W.transcribe(pcm(w),language='es',word_timestamps=True,condition_on_previous_text=False)[0] for p in g.words]
    T=l['texto'].split();A=[nm(z) for z in T];B=[nm(p[1]) for p in O];c=[None]*len(T);ok=0
    for x,y,k in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for j in range(k): c[x+j]=O[y+j][0];ok+=1
    c[0]=0;c.append(d)
    j=1
    while j<len(c):   # lo que no se oyó igual se reparte por largo de palabra
        if c[j] is None:
            k=next(z for z in range(j,len(c)) if c[z] is not None);p=[len(T[z])+1 for z in range(j-1,k)];tot=sum(p);b=c[j-1];ac=0
            for z in range(j,k): ac+=p[z-j];c[z]=b+(c[k]-b)*ac/tot
        c[j]=max(c[j],c[j-1]);j+=1
    env=[]
    for k in range(int(d*24)+1):
        z=s[k*2000:(k+1)*2000]
        if not z: break
        env.append([round(math.sqrt(sum(q*q for q in z)/len(z))/32768,3),round(sum(1 for q,r in zip(z,z[1:]) if q*r<0)/len(z),3)])
    t+=l.get('aire',.12 if i==0 else .3)
    R.append(dict(q=l['quien'],t0=round(t,3),d=round(d,3),f=w,env=env,pal=[[round(t+c[j],2),round(t+c[j+1],2),T[j]] for j in range(len(T))]));t+=d
    if ok/len(T)<.75: mal.append(i)
    print(f'{i:2d} {l["quien"]} {R[-1]["t0"]:6.2f}–{t:6.2f} {ok}/{len(T)}',' '.join(p[1].strip() for p in O))
open('tiempos.js','w',encoding='utf-8').write('window.VOZ='+json.dumps(R,ensure_ascii=False));json.dump(R,open('tiempos.json','w',encoding='utf-8'),ensure_ascii=False)
print(f'TOTAL {t:.1f} s');
if mal: print('⚠️ Se oye distinto al guion (escúchalas o usa --modelo large-v3-turbo):',mal)
