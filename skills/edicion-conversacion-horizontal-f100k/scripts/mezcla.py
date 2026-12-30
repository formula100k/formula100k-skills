"""Voz + música baja que cede ante la voz + golpe grave en cada lienzo.
uso: mezcla.py plan.json mudo.mp4 voz.mov MUSICA GOLPE final.mp4   (escribe - en MUSICA para ir sin música, y - en GOLPE para usar el golpe grave que trae la skill)"""
import sys,json,subprocess as sp
if len(sys.argv)!=7: raise SystemExit(__doc__)
pl,mudo,voz,mus,gol,fin=sys.argv[1:]; P=json.load(open(pl,encoding='utf8')); d=P['dur']
T=[e['t'] for e in P['escenas'] if e['tipo']!='camara' and e['t']>0]+[c['en'] for e in P['escenas'] if e['tipo']=='columnas' for c in e['c'][1:]]
ent=['-i',mudo,'-i',voz]; ent+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo'] if mus=='-' else ['-stream_loop','-1','-i',mus]
ent+=['-f','lavfi','-i',"aevalsrc='0.9*sin(2*PI*(52+40*exp(-t*22))*t)*exp(-t*13)':d=0.45:s=48000"] if gol=='-' else ['-i',gol]
nor='' if mus=='-' else 'loudnorm=I=-29,'
f=f"[1:a]atrim=0:{d},aresample=48000,aformat=channel_layouts=stereo,asplit=2[v][k];[2:a]atrim=0:{d},aresample=48000,aformat=channel_layouts=stereo,{nor}afade=t=out:st={d-.8}:d=0.8[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=350[m]"
if T:
    f+=f";[3:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:0.45,lowpass=f=2400,volume=0.35,asplit={len(T)}"+''.join(f'[g{i}]' for i in range(len(T)))
    f+=''.join(f";[g{i}]adelay={int(t*1000)}:all=1[h{i}]" for i,t in enumerate(T))
f+=';[v][m]'+''.join(f'[h{i}]' for i in range(len(T)))+f"amix=inputs={len(T)+2}:normalize=0:duration=first,loudnorm=I=-14.3:TP=-2,aresample=48000,alimiter=limit=0.8:level=false[a]"
sp.run(['ffmpeg','-v','error','-y',*ent,'-filter_complex',f,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k','-t',str(d),'-movflags','+faststart',fin],check=True)
