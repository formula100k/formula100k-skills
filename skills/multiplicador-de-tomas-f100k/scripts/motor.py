"""Motor de la tanda: tomas divididas + voz + subtítulos + gancho entero desde el cuadro 0.
uso: motor.py <carpeta de trabajo> <id>      (lee tanda.py; sin id, hace todos)"""
import difflib,json,os,re,subprocess,sys,unicodedata,wave
import numpy as np
from comun import AQUI,escuchar,necesita,tanda,trabajo
from PIL import ImageOps,Image,ImageDraw,ImageFont,ImageFilter
W,H,F=1080,1920,30
FG=os.path.join(AQUI,'..','fuentes','');REG,ITA=FG+'InstrumentSerif-Regular.ttf',FG+'InstrumentSerif-Italic.ttf'
FULL=[(0,0,1080,1920)];DOS=[(0,0,1080,955),(0,965,1080,955)];TRES=[(0,0,1080,634),(0,643,1080,634),(0,1286,1080,634)]
def sh(*a,**k): return subprocess.run(a,check=True,capture_output=True,**k)
def dur(f): return float(sh('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).stdout)
def nz(s): return re.sub(r'[^a-z0-9ñ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
def oir(f):
    """transcripción guardada junto al audio; se rehace si el audio cambió"""
    o=f'{f}.palabras.json';k=[os.path.getsize(f),int(os.path.getmtime(f))]
    if os.path.exists(o):
        j=json.load(open(o,encoding='utf-8'))
        if j['audio']==k: return j['palabras']
    w=escuchar(f);json.dump(dict(audio=k,palabras=w),open(o,'w',encoding='utf-8'),ensure_ascii=False);return w
def palabras(audio,frases):
    """tiempo de cada palabra: alinea el guion conocido con lo que se oye en el audio completo"""
    J=[(nz(a),b,c) for a,b,c in oir(audio) if nz(a)];T=[(i,t) for i,f in enumerate(frases) for t in f.split()];N=[nz(t) for _,t in T];t=[None]*len(T);D=dur(audio)
    m=0
    for a,b,n in difflib.SequenceMatcher(None,N,[x[0] for x in J],autojunk=False).get_matching_blocks():
        m+=n
        for k in range(n): t[a+k]=J[b+k][1]
    if m<.6*len(T): print(f'AVISO: solo reconocí {m} de {len(T)} palabras del guion en {audio}. ¿Grabaste otro texto?')
    if t[0] is None: t[0]=J[0][1] if J else 0.
    t.append(min(D,J[-1][2]+.1) if J else D)
    for i in range(len(t)):
        if t[i] is None:
            j=next(k for k in range(i,len(t)) if t[k] is not None);t[i]=t[i-1]+(t[j]-t[i-1])/(j-i+1)
    F=[[] for _ in frases]
    for k,(i,w) in enumerate(T): F[i].append((w,t[k],t[k+1]))
    return F
def golpe(ruta):
    """efecto de cambio de toma: golpe corto y grave, hecho por código (sin archivos ajenos)"""
    n=np.arange(int(.16*48000))/48000;s=np.sin(2*np.pi*(150*n-260*n*n))*np.exp(-n*32)*np.minimum(1,n/.004)
    with wave.open(ruta,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((s*22000).astype('<i2').tobytes())
def dibuja_gancho(lineas,y=130,alto=360):
    """título completo, centrado arriba; * marca la palabra que resalta"""
    L=[[(w.lstrip('*'),w.startswith('*')) for w in l.split()] for l in lineas];tam=190
    while True:
        an=[sum(fu(ITA if c else REG,int(tam*(1.1 if c else 1))).getlength(t) for t,c in l)+tam*.22*(len(l)-1) for l in L]
        if max(an)<=960 and tam*.95*len(L)<=alto: break
        tam-=4
    im=Image.new('RGBA',(W,H));velo=Image.new('L',(1,H));tope=y+tam*.95*len(L)+150
    velo.putdata([int(150*max(0,1-max(0,k-y)/(tope-y))) for k in range(H)]);im.paste((0,0,0,255),(0,0),velo.resize((W,H)))
    for n,l in enumerate(L): im.alpha_composite(texto(l,int(y+tam*.8+n*tam*.95),tam,1.1))
    return im
_fc={}
def fu(p,s): return _fc.setdefault((p,s),ImageFont.truetype(p,s))
def texto(trozos,y,tam=92,mayor=1.22):
    """trozos=[(texto,clave)] centrado en y, sombra suave, sin caja"""
    fs=[fu(ITA if c else REG,int(tam*(mayor if c else 1))) for _,c in trozos]
    ws=[f.getlength(t) for f,(t,_) in zip(fs,trozos)];esp=tam*.22;tot=sum(ws)+esp*(len(ws)-1)
    if tot>980: return texto(trozos,y,int(tam*940/tot),mayor)
    im=Image.new('RGBA',(W,H));so=Image.new('RGBA',(W,H));x=(W-tot)/2
    for f,(t,c),w in zip(fs,trozos,ws):
        ImageDraw.Draw(so).text((x,y+4),t,font=f,fill=(0,0,0,235),anchor='ls',stroke_width=5,stroke_fill=(0,0,0,190))
        ImageDraw.Draw(im).text((x,y),t,font=f,fill=(247,245,154,255) if c else (255,255,255,255),anchor='ls');x+=w+esp
    so=so.filter(ImageFilter.GaussianBlur(11));so.alpha_composite(im);return so
def etiqueta(t,x,y,tam=78,osc=0):
    if osc:
        im=Image.new('RGBA',(W,H));ImageDraw.Draw(im).text((x,y),t,font=fu(ITA,tam),fill=(92,52,30,255),anchor='ls');return im
    f=fu(ITA,tam);im=Image.new('RGBA',(W,H));so=Image.new('RGBA',(W,H))
    ImageDraw.Draw(so).text((x,y+2),t,font=f,fill=(0,0,0,220),anchor='ls',stroke_width=4,stroke_fill=(0,0,0,150))
    so=so.filter(ImageFilter.GaussianBlur(9));ImageDraw.Draw(im).text((x,y),t,font=f,fill=(255,255,255,255),anchor='ls');so.alpha_composite(im);return so
class Panel:
    def __init__(s,spec,box,n):
        s.b=box;s.n=n;w,h=box[2],box[3];s.im=None
        if 'img' in spec:
            im=ImageOps.exif_transpose(Image.open(os.path.expanduser(spec['img']))).convert('RGB')
            if 'c' in spec: im=im.crop(spec['c'])
            bg=spec.get('bg') or im.getpixel((3,3))
            k=(max if spec.get('cubre') else min)(w/im.width,h/im.height)*spec.get('z',1)
            im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
            s.im=Image.new('RGB',(w,h),bg);s.im.paste(im,((w-im.width)//2,(h-im.height)//2+spec.get('dy',0)))
            s.e=spec.get('push',.24)
        else:
            x,y,cw=spec.get('c') or (0,None,1080);ch=round(cw*h/w/2)*2;y=(1920-ch)//2 if y is None else y;sp=spec.get('sp',1)
            y=max(0,min(y,1920-ch));x=max(0,min(x,1080-cw))
            s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(spec['t']),'-i',f"base/{spec['v']}.mp4",'-vf',
              f"setpts=(PTS-STARTPTS)/{sp},fps={F},crop={cw}:{ch}:{x}:{y},scale={w}:{h}:flags=lanczos"+(f",pad={w}:{h+spec['baja']}:0:{spec['baja']},crop={w}:{h}:0:0,fillborders=top={spec['baja']}:mode=smear" if 'baja' in spec else ''),'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
            s.last=None;s.falta=0
    def cuadro(s,k):
        w,h=s.b[2],s.b[3]
        if s.im is not None:
            z=1+s.e*k/max(1,s.n);cw,ch=w/z,h/z
            return s.im.resize((w,h),Image.BICUBIC,box=((w-cw)/2,(h-ch)/2,(w+cw)/2,(h+ch)/2))
        d=s.p.stdout.read(w*h*3)
        if len(d)<w*h*3: s.falta+=1;return s.last
        s.last=Image.frombytes('RGB',(w,h),d);return s.last
def grupos(ws,claves):
    g=[];a=[]
    for t,i,f in ws:
        a.append((t,i,f))
        if len(a)==3 or re.search(r'[,.?!]$',t) or nz(t) in claves: g.append(a);a=[]
    if a: g.append(a)
    return g
def render(id_,X):
    V=X['plan'];fr=X.get('frases',[])
    # --- voz ---
    frases=[];T=0;pistas=[]
    if fr:
        a=next((f'voz/{id_}.{e}' for e in('m4a','mp3','wav','aac','ogg','mp4','mov') if os.path.exists(f'voz/{id_}.{e}')),None)
        if not a: sys.exit(f'Falta la voz de {id_}: grábala leyendo el guion y guárdala como voz/{id_}.m4a (corre guiones.py para tener el texto).')
        frases=palabras(a,fr);T=frases[-1][-1][2];ini0=max(0,frases[0][0][1]-.05)
        frases=[[(w,x-ini0,y-ini0) for w,x,y in f] for f in frases];T-=ini0;pistas.append((a,ini0))
    if 'captions' in V:
        frases=V['captions'];T=V['fin']
    co=V.get('corre',0)
    def ancla(a):
        if isinstance(a,(int,float)): return float(a)+(co if a else 0)
        if '+' in a: x,y=a.split('+');return ancla(x)+float(y)
        i,_,p=a.partition(':');i=int(i)
        if i>=len(frases): return T
        if not p: return frases[i][0][1] if i else 0.
        return next(w[1] for w in frases[i] if nz(w[0])==nz(p))
    tomas=V['tomas'];ini=[ancla(t['a']) for t in tomas]
    fin=ini[-1]+tomas[-1]['d'] if 'd' in tomas[-1] else T+.35
    ini=[round(x*F) for x in ini]+[round(fin*F)]
    assert all(b>a for a,b in zip(ini,ini[1:])),(id_,ini)
    N=ini[-1];hook=round(ancla(V.get('hook_hasta','1'))*F)
    # --- subtítulos ---
    subs=[];cl=set(nz(c) for c in V.get('claves',[]))
    for ws in frases:
        for g in grupos(ws,cl): subs.append((round(g[0][1]*F),round(g[-1][2]*F),[(re.sub(r'[,.]$','',t),nz(t) in cl) for t,_,_ in g]))
    for a,b,t in [(a+co,b+co,t) for a,b,t in V.get('dice',[])]:
        ts=[(p.strip('*').replace('_',' '),p.startswith('*')) for p in t.split()];subs.append((round(a*F),round(b*F),ts))
    for a,b,t in V.get('dice7',[]): subs.append((round((T+a)*F),round((T+b)*F),[(p.strip('*').replace('_',' '),p.startswith('*')) for p in t.split()]))
    subs=sorted([s for s in subs if s[1]>hook]);subs=[(max(s[0],hook),min(s[1]+6,subs[i+1][0]) if i+1<len(subs) else s[1]+10,s[2]) for i,s in enumerate(subs)]
    gancho=dibuja_gancho(X['gancho'],V.get('hook_y',130),V.get('hook_alto',360))   # título COMPLETO desde el cuadro 0
    # --- video ---
    os.makedirs('finales',exist_ok=True);mudo=f'finales/_{id_}.mudo.mp4';out=f'finales/{id_}.mp4'
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',mudo],stdin=subprocess.PIPE)
    cache={};avisos=[]
    for ti,t in enumerate(tomas):
        n=ini[ti+1]-ini[ti];ps=t['p'];box=t.get('box') or {1:FULL,2:DOS,3:TRES}[len(ps)]
        P=[Panel(p,b,n) for p,b in zip(ps,box)]
        y=t.get('suby',1010 if len(ps)==2 and 'box' not in t else 1420)
        et=[etiqueta(e,x,yy,*r) for e,x,yy,*r in t.get('et',[])]
        for k in range(n):
            f=ini[ti]+k;im=Image.new('RGB',(W,H),(250,246,236))
            for p in P: im.paste(p.cuadro(k),(p.b[0],p.b[1]))
            for e in et: im.paste(e,(0,0),e)
            if f<hook:
                im.paste(gancho,(0,0),gancho)
            else:
                for a,b,ts in subs:
                    if a<=f<b:
                        key=(tuple(ts),y)
                        if key not in cache: cache[key]=texto(ts,y)
                        s=cache[key];im.paste(s,(0,0),s);break
            enc.stdin.write(im.tobytes())
        for p in P:
            if p.im is None:
                p.p.stdout.close();p.p.wait()
                if p.falta>1: avisos.append(f'toma {ti}: faltaron {p.falta} cuadros')
    enc.stdin.close();enc.wait()
    # --- audio ---
    D=N/F;inp=['-i',mudo];fc=[];v=[];k=1
    for f,t0 in pistas: inp+=['-ss',f'{t0:.3f}','-i',f];fc.append(f'[{k}:a]highpass=f=80,aresample=48000[v{k}]');v.append(f'[v{k}]');k+=1
    for ti,t in enumerate(tomas):
        if t.get('real'):
            p=next(p for p in t['p'] if 'v' in p);d=(ini[ti+1]-ini[ti])/F;t0=ini[ti]/F
            inp+=['-ss',str(p['t']),'-t',str(d),'-i',f"base/{p['v']}.mp4"];fc.append(f"[{k}:a]highpass=f=110,dynaudnorm=f=250:g=7:m=8,volume={t['real']},afade=t=in:d=0.04,afade=t=out:st={d-.06}:d=0.06,aresample=48000,adelay={int(t0*1000)}:all=1[v{k}]");v.append(f'[v{k}]');k+=1
    if 'audio' in V: inp+=['-i',V['audio']];fc.append(f'[{k}:a]aresample=48000[v{k}]');v.append(f'[v{k}]');k+=1
    if not v: inp+=['-f','lavfi','-t',str(D),'-i','anullsrc=r=48000:cl=stereo'];v=[f'[{k}:a]'];k+=1
    fc.append(''.join(v)+f'amix=inputs={len(v)}:normalize=0:duration=longest,apad,atrim=0:{D},loudnorm=I=-15:TP=-2,aresample=48000,asplit[voz][lado]')
    mu=os.path.join('musica',V['mus']) if V.get('mus') else None
    if mu and not os.path.exists(mu): sys.exit(f'No encuentro la música {mu}')
    inp+=['-stream_loop','-1','-i',mu] if mu else ['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
    fc.append(f'[{k}:a]atrim=0:{D},volume={V.get("vm",.2)},afade=t=out:st={D-.8}:d=0.8,aresample=48000[m0];[m0][lado]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300[mus]');k+=1
    golpe('finales/_golpe.wav');pp=[]
    for x in list(ini[1:-1])+[s*F for s in V.get('sfx',[])]:
        inp+=['-i','finales/_golpe.wav'];fc.append(f'[{k}:a]volume=0.22,aresample=48000,adelay={int(x/F*1000)}:all=1[p{k}]');pp.append(f'[p{k}]');k+=1
    fc.append(f'[voz][mus]{"".join(pp)}amix=inputs={2+len(pp)}:normalize=0:duration=first,alimiter=limit=0.8:level=0[mx]')
    tmp=f'finales/_{id_}.wav';sh('ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[mx]','-ar','48000','-ac','2',tmp)
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',tmp,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    L=max(-40,float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]))
    sh('ffmpeg','-v','error','-y','-i',mudo,'-i',tmp,'-af',f'volume={-14-L}dB,alimiter=limit=0.8:level=0','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out)
    os.remove(mudo);os.remove(tmp);os.remove('finales/_golpe.wav')
    c=[x/F for x in ini];json.dump({'dur':D,'hook':hook/F,'cortes':c},open(f'finales/{id_}.json','w'))
    # hoja para mirar: el cuadro 0, uno por toma y el último
    ts=[0]+[(a+b)/2 for a,b in zip(c,c[1:])]+[D-.1];co=6;hoja=Image.new('RGB',(co*270,-(-len(ts)//co)*480))
    for n,t in enumerate(ts):
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',out,'-frames:v','1','-vf','scale=270:480','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if len(b)==270*480*3: hoja.paste(Image.frombytes('RGB',(270,480),b),(n%co*270,n//co*480))
    hoja.save(f'finales/{id_}.hoja.jpg',quality=88)
    lentas=[f'{a:.1f}–{b:.1f}' for a,b in zip(c,c[1:]) if b-a>4]
    if lentas: avisos.append('tomas de más de 4 s: '+', '.join(lentas))
    print(id_,f'{D:.1f} s · {len(tomas)} tomas ·',avisos or 'ok',f'· mira finales/{id_}.hoja.jpg')
if __name__=='__main__':
    necesita();trabajo();T=tanda()
    for k in sys.argv[2:] or list(T):
        if k not in T: sys.exit(f'No existe {k} en tanda.py')
        render(k,T[k])
