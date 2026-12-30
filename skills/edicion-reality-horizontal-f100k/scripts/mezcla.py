"""voz + música que cede ante la voz + efectos graves que salen solos del plan. uso: mezcla.py plan.json mudo.mp4 voz.mov musica.mp3 final.mp4"""
import sys,json,subprocess as sp
from pathlib import Path
pl,mudo,voz,mus,fin=sys.argv[1:]; P=json.load(open(pl)); d=P['dur']; PAL=json.load(open(Path(pl).resolve().parent/'palabras.json')); X=Path(__file__).parent/'sfx'; na=lambda w:max(0,PAL[w][1]-.07); T=[]
for e in P['escenas']:
    k=e['tipo']; t=e['t']
    if k=='tele': T.append(('golpe_suave',t,.5))
    if k=='mesa': T+=[('desliza_grave',c['en'],.6) for c in e['cam'][1:]]
    if k=='tarjeta': T+=[('ov_papel_01',t,.45)]+[('desliza_grave',o['en'],.4) for o in e.get('ovalos',[])]
    if k=='nombre': T+=[('golpe_suave',t,.7),('pop_grave',t+.1,.5)]
    if k=='explota': T+=[('golpe_suave',t,1.0),('ov_papel_01',t+.04,.6)]
    if k=='foto': T+=[('desliza_grave',t,.35)]+([('pop_grave',e['marco']['en'],.5)] if e.get('marco') else [])
    T+=[('pop_grave',na(r['w']),.28) for r in e.get('p',[]) if 'w' in r]+[('golpe_suave',na(g['w']),.4) for g in e.get('detras',[])]
    if e.get('cursor'): T.append(('pop_grave',e['cursor']['en']+.4,.55))
ar=[]; f=f"[1:a]atrim=0:{d},aresample=48000,aformat=channel_layouts=stereo,asplit=2[v][k];[2:a]atrim=0:{d},aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-28,afade=t=out:st={d-.8}:d=0.8[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=350[m];"
for i,(a,t,v) in enumerate(T): ar+=['-i',str(X/f'{a}.wav')]; f+=f"[{i+3}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:0.6,lowpass=f=2400,volume={v},adelay={int(t*1000)}:all=1[h{i}];"
f+='[v][m]'+''.join(f'[h{i}]' for i in range(len(T)))+f"amix=inputs={len(T)+2}:normalize=0:duration=first,loudnorm=I=-14.3:TP=-2,aresample=48000,alimiter=limit=0.8:level=false[a]"
sp.run(['ffmpeg','-v','error','-y','-i',mudo,'-i',voz,'-i',mus,*ar,'-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-t',str(d),'-movflags','+faststart',fin],check=True); print(len(T),'efectos')
