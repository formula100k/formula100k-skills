"""Paso 1: mira TODO lo grabado. uso: inventario.py <carpeta de tomas> <carpeta de trabajo>
Deja base/<ID>.mp4 (1080x1920, 60 fps, SDR, con audio), hojas/<ID>.jpg (cuadros con su segundo escrito),
hojas/<ID>.txt (lo que se dice, con tiempos) y tomas.json. No toca los originales."""
import glob,hashlib,json,os,re,subprocess,sys,tempfile
from comun import escuchar,necesita
from PIL import Image,ImageDraw,ImageFont
necesita()
if len(sys.argv)<3: sys.exit(__doc__)
src,out=[os.path.abspath(os.path.expanduser(x)) for x in sys.argv[1:3]]
for d in('base','hojas','voz','img','musica','finales'): os.makedirs(f'{out}/{d}',exist_ok=True)
run=lambda *a: subprocess.run(a,capture_output=True,text=True,stdin=subprocess.DEVNULL)
vistos={};T={}
for f in sorted(glob.glob(src+'/**/*',recursive=True)):
    if not re.search(r'\.(mov|mp4|m4v)$',f,re.I): continue
    h=hashlib.md5(open(f,'rb').read(4<<20)+str(os.path.getsize(f)).encode()).hexdigest()
    if h in vistos: print('repetido, lo salto:',os.path.basename(f));continue
    vistos[h]=f
    n=re.sub(r'^(IMG|VID|MVI)_','',os.path.splitext(os.path.basename(f))[0]);n=re.sub(r'\W+','-',n).strip('-')
    while n in T: n+='b'
    j=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',f).stdout)
    v=next(s for s in j['streams'] if s['codec_type']=='video');au=any(s['codec_type']=='audio' for s in j['streams'])
    rot=any(abs(int(d.get('rotation',0)))%180==90 for d in v.get('side_data_list',[]))
    w,hh=(v['height'],v['width']) if rot else (v['width'],v['height'])
    hdr=v.get('color_transfer') in('arib-std-b67','smpte2084')
    tono='zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,' if hdr else ''
    b=f'{out}/base/{n}.mp4'
    if not os.path.exists(b):
        fin=['-r','60','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',b]
        esc='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
        r=run('ffmpeg','-v','error','-y','-i',f,'-vf',tono+esc,*fin)
        if r.returncode and tono: print('AVISO: sin conversión de color HDR en',n);r=run('ffmpeg','-v','error','-y','-i',f,'-vf',esc,*fin)
        if r.returncode: print('NO PUDE con',f,r.stderr[-300:]);continue
    d=float(j['format']['duration']);N=max(6,min(40,round(d*(2 if d<12 else 1 if d<40 else .5))));c=8;fi=-(-N//c)
    H=Image.new('RGB',(c*200,fi*356));ft=ImageFont.load_default(26)
    with tempfile.TemporaryDirectory() as t:
        for k in range(N):
            s=d*(k+.5)/N;run('ffmpeg','-v','error','-y','-ss',f'{s:.2f}','-i',b,'-frames:v','1','-vf','scale=198:-2',f'{t}/a.png')
            if not os.path.exists(f'{t}/a.png'): continue
            im=Image.open(f'{t}/a.png').convert('RGB');g=ImageDraw.Draw(im);g.rectangle((0,0,74,34),fill=0);g.text((5,1),f'{s:.1f}',fill=(255,230,0),font=ft);H.paste(im,(k%c*200,k//c*356));os.remove(f'{t}/a.png')
        H.save(f'{out}/hojas/{n}.jpg',quality=86);dice=''
        if au:
            r=[]
            for a,x,y in escuchar(b):
                if not r or x-r[-1][1]>.7 or len(r[-1][2])>90: r.append([x,y,a])
                else: r[-1][1]=y;r[-1][2]+=' '+a
            dice='\n'.join(f'{a:.1f}–{b_:.1f}  {t}' for a,b_,t in r)
    dice='\n'.join(l for l in dice.splitlines() if not re.search(r'gracias por ver|subt[ií]tulos|amara\.org|suscr[ií]b|^\s*$',l,re.I))   # whisper inventa esto en tomas mudas
    open(f'{out}/hojas/{n}.txt','w',encoding='utf-8').write(dice)
    T[n]=dict(archivo=f,dur=round(d,1),horizontal=w>hh,audio=au,hdr=hdr);print(n,f'{d:.1f}s','HORIZONTAL (recortada al centro)' if w>hh else '',dice[:90].replace('\n',' '))
json.dump(T,open(out+'/tomas.json','w',encoding='utf-8'),ensure_ascii=False,indent=1);print(len(T),'tomas ·',round(sum(t['dur'] for t in T.values())),'s en total ·',out)
