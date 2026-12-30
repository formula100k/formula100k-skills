"""Segundo pase de aire para tomas con ruido de sala: limpia el ruido, saca pausas y las frases que le pases.
uso: corte_aire.py ENTRADA.mov SALIDA.mov [--quitar a-b,a-b] [--min 0.20]"""
import sys,subprocess as sp,numpy as np,json
ent,sal=sys.argv[1:3]; arg=lambda k,d:sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
quitar=[tuple(map(float,x.split('-'))) for x in arg('--quitar','').split(',') if x]; MIN=float(arg('--min','0.20')); PAD=.06
LIMP='highpass=f=80,afftdn=nr=18:nf=-34:tn=1'
a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',ent,'-af',LIMP,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)/32768
h=160; e=np.array([20*np.log10(np.sqrt((a[i:i+h]**2).mean())+1e-7) for i in range(0,len(a)-h,h)])
e=np.convolve(e,np.ones(3)/3,'same'); piso=np.percentile(e,4); voz=np.percentile(e,90); U=float(next((x[9:] for x in sys.argv if x.startswith("--umbral=")),arg("--umbral",min(piso+9,voz-20))))
print(f'piso {piso:.1f} voz {voz:.1f} umbral {U:.1f}')
fuera=[]; i=0; q=e<U
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)/100>=MIN: fuera.append((i/100+(PAD if i else 0),j/100-PAD if j<len(q) else j/100))
        i=j
    else: i+=1
exacto='--exacto' in sys.argv
def valle(t):  # el borde a mano va al punto más callado a ±0,12 s
    k=min(len(e)-1,max(0,int(t*100))); r=range(max(0,k-12),min(len(e),k+13)) if not exacto else [k]; return min(r,key=lambda x:e[x])/100
fuera=sorted(fuera+[(valle(x),valle(y)) for x,y in quitar if y>x]); D=len(a)/16000; tr=[]; t=0
for x,y in fuera:
    if x-t>.12: tr.append((t,x))
    t=max(t,y)
if D-t>.25: tr.append((t,D))
tr=[(round(x*30)/30,round(y*30)/30) for x,y in tr]
f=''.join(f"[0:v]trim={x}:{y},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={y-x-.012}:d=0.012[a{i}];" for i,(x,y) in enumerate(tr))
f+=''.join(f'[v{i}][a{i}]' for i in range(len(tr)))+f'concat=n={len(tr)}:v=1:a=1[v][c];[c]{LIMP},loudnorm=I=-15:TP=-1.5[a]'
sp.run(['ffmpeg','-v','error','-y','-i',ent,'-filter_complex',f,'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-preset','veryfast','-crf','14','-ar','48000','-c:a','pcm_s16le',sal],check=True)
json.dump(tr,open(sal+'.edl.json','w')); print(f'{D:.1f} s → {sum(y-x for x,y in tr):.1f} s · {len(tr)} tramos · más largo {max(y-x for x,y in tr):.1f}')
