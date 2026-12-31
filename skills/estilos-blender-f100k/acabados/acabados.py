# Los 10 acabados: convierte las capas de Blender en dibujo (cómic, plano, mapa, cuaderno, afiche, blanco y negro, pixel)
# y termina los tres que ya salen en 3D (archivo lunar, plastilina, estudio). Lo llama estilos.mjs.
import sys,os,json,math,time
AQUI=os.path.dirname(os.path.abspath(__file__));sys.dont_write_bytecode=True
if __name__=='__main__' or os.environ.get('F100K_PAQUETES'):sys.path.insert(0,os.environ.get('F100K_PAQUETES',''))
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(2)
A=json.loads(sys.argv[1]);FI=A.get('ficha',{});TX=FI.get('textos',{});COL=FI.get('colores',{});MOD=bool(FI.get('modelo'));LUNAR=FI.get('escenario','simple' if MOD else 'luna')=='luna'
RW,RH=A['tam'];S=RW/720;W,H=720,1280          # se dibuja en 720×1280 y se pinta al tamaño real
L_=lambda n:os.path.join(AQUI,'letras',n)
MONO,COMIC,MANO,FINA=L_('JetBrainsMono.ttf'),L_('Bangers-Regular.ttf'),L_('PatrickHand-Regular.ttf'),L_('PinyonScript-Regular.ttf')
yy,xx=(np.mgrid[0:RH,0:RW].astype(np.float32)+.5)/S
hx=lambda h:np.array([int(h.lstrip('#')[i:i+2],16) for i in(0,2,4)],np.float32)/255
st=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
G=lambda a,s:cv2.GaussianBlur(a.astype(np.float32),(0,0),s*S)
KN=lambda n:np.ones((max(1,round(n*S)|1),)*2,np.uint8)
def afin(a,M):M=np.float32(M);M[:,2]*=S;return cv2.warpAffine(a.astype(np.float32),M,(RW,RH),borderMode=cv2.BORDER_REPLICATE)
osc=lambda c,k=.42,t='#3a2070',m=.35:mix(np.asarray(c,np.float32)*k,hx(t),m)   # la sombra de un color
mix=lambda a,b,t:a+(b-a)*(t[...,None] if np.ndim(t)==2 and (np.ndim(a)==3 or np.ndim(b)==3 or np.ndim(a)==1) else t)
def ruido(s,sem=0,oct=4):
    r=np.random.default_rng(sem);o=np.zeros((RH,RW),np.float32);a=1;t=0
    for k in range(oct):
        n=max(2,int(H/s*2**k)),max(2,int(W/s*2**k));o+=a*cv2.resize(r.random(n,np.float32),(RW,RH),interpolation=cv2.INTER_CUBIC);t+=a;a*=.55
    return o/t
grano=lambda sem=0:np.random.default_rng(sem).normal(0,1,(RH,RW)).astype(np.float32)
E_=json.load(open(os.path.join(A['capas'],'encuadre.json'))) if A.get('capas') and os.path.exists(os.path.join(A['capas'],'encuadre.json')) else {'az':58,'el':5,'espejo':True,'propio':False,'caja':[190,254,549,1042],'izq':[239,380],'der':[480,345]}
az,el=math.radians(E_['az']),math.radians(5);ESP=E_['espejo'];PRO=E_['propio'];DR=np.array([math.cos(az),math.sin(az),0])
D=np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)]);UP=np.cross(D,DR);RI=-DR if ESP else DR
def capas(f):
    import OpenImageIO as oiio
    d={};i=oiio.ImageInput.open(f);k=0
    if not i:raise SystemExit('Error: no pude leer '+f)
    while i.seek_subimage(k,0):
        e=i.spec();p=np.asarray(i.read_image(k,0,0,e.nchannels,'float'),np.float32).reshape(e.height,e.width,-1)
        for j,c in enumerate(e.channelnames):d[c]=p[...,j]
        k+=1
    i.close()
    for k in list(d):              # Blender 4.x nombra distinto dos capas
        d[k.replace('.DiffCol.','.Diffuse Color.').replace('.DiffDir.','.Diffuse Direct.')]=d[k]
    return d
class Q:pass
def cargar(f):
    d=capas(f);g=lambda k:np.nan_to_num(d['ViewLayer.'+k][:,::-1 if ESP else 1].copy());q=Q()
    q.id=g('id.X');q.pt=g('parte.X');q.C=np.clip(np.stack([g('Diffuse Color.'+c) for c in'RGB'],-1),0,1)**(1/2.2)
    q.L=np.clip(g('Diffuse Direct.G'),0,1);q.Z=np.minimum(g('Depth.Z'),200);n=np.stack([g('Normal.'+c) for c in'XYZ'],-1)
    q.n=np.stack([n@RI,n@UP,n@D],-1).astype(np.float32)
    q.m=st(.6,.95,q.id);q.mb=(q.id>.75);q.lm=(np.abs(q.id-.5)<.12)&(q.Z>10);q.ti=(np.abs(q.id-.25)<.04)&(q.Z>60);q.su=(q.id>.05)&(q.id<.2)
    q.cielo=~(q.mb|q.lm|q.ti|q.su)&(q.id<.05)
    q.v=q.mb&(np.abs(q.pt-1)<.3);q.gu=q.mb&(np.abs(q.pt-2)<.3);q.bo=q.mb&(np.abs(q.pt-3)<.3);q.ar=q.mb&(np.abs(q.pt-4)<.3);q.pe=q.mb&(np.abs(q.pt-5)<.3);q.pd=q.mb&(np.abs(q.pt-6)<.3)
    if RW!=q.id.shape[1]:raise SystemExit('Error: las capas tienen otro tamaño')
    return q
def luz(q,l,s=0):
    l=np.array(l,float);l/=np.linalg.norm(l);k=(q.n@l).astype(np.float32)
    if s:w=G(q.mb,s)+1e-4;k=G(k*q.mb,s)/w
    return k
def tinta(q,det=.5,mask=None):     # lineas interiores por cambio de forma y de pieza
    M=q.mb if mask is None else mask;e=np.zeros((RH,RW),np.float32)
    n=q.n
    for dx,dy in((1,0),(0,1),(1,1),(1,-1)):
        T=np.float32([[1,0,dx],[0,1,dy]]);f=lambda a:afin(a,T)
        e=np.maximum(e,st(det,det+.35,1-(n*f(n)).sum(-1)));e=np.maximum(e,st(.035,.07,np.abs(q.Z-f(q.Z))/np.maximum(q.Z/7,1)));e=np.maximum(e,(np.abs(np.round(q.pt)-np.round(f(q.pt)))>.6)*1.)
    return e*cv2.dilate(M.astype(np.uint8),KN(3))
def costuras(q):   # las costuras de la textura
    g=q.C.mean(-1);return st(.012,.045,G(g,2.6)-G(g,.7))*q.mb*(~q.bo)*(~q.v)
def borde(mb,r):
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*round(r*S)+1,)*2);a=cv2.dilate(mb.astype(np.uint8),k).astype(np.float32)-mb;return np.clip(G(a,.8)*1.15,0,1)
def gordo(e,r):return np.clip(G(cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(round(r*S)|1,)*2)),.7)*1.1,0,1)
def F(n,s,peso=0):
    f=ImageFont.truetype(n,s)
    if peso:f.set_variation_by_axes([peso])
    return f
def cabe(t,n,s,ancho,peso=0):      # achica la letra hasta que el texto entre
    while s>16 and F(n,s,peso).getlength(t)>ancho:s-=2
    return F(n,s,peso)
T=lambda k,d:str(TX.get(k,d))
def capa(fn):   # dibujo con PIL a doble tamaño -> alfa
    im=Image.new('L',(W*2,H*2),0);fn(ImageDraw.Draw(im));return np.asarray(im.resize((RW,RH),Image.LANCZOS),np.float32)/255
def trama(paso,ang,off=0):
    c,s=math.cos(ang),math.sin(ang);u=(xx*c+yy*s+off)/paso;v=(-xx*s+yy*c)/paso;return .5+.25*(np.cos(u*2*np.pi)+np.cos(v*2*np.pi))
P={}      # lo que no cambia entre cuadros se pinta una sola vez
# ------------------------------------------------ 
def vivo(q,k=1.25):      # los colores del modelo, limpios y con más fuerza
    c=cv2.bilateralFilter(q.C.astype(np.float32),0,.12,4*S);g=c.mean(-1,keepdims=True);return np.clip((g+(c-g)*k)*1.12+.03,0,1)
# ------------------------------------------------
def comic(q,f):
    if 'c' not in P:P['c']=(trama(9,.5),ruido(260,2),ruido(6,5,2))
    dot,nb,_=P['c'];ink=hx('#120d1f')
    cie=mix(hx('#27134d'),hx('#0b8f8c'),st(100,760,yy+nb*160));o=cie*np.ones((RH,RW,1),np.float32)
    ry=np.arctan2(yy-150,xx-570);o=mix(o,hx('#3a2070'),(np.sin(ry*22)>.35)*st(900,150,np.hypot(xx-570,yy-150))*.55)
    for M,cs in((q.su,('#17324f','#2c7d8a','#b9e4c0')),(q.ti,('#2b2a6b','#2f8fd0','#d9f5ee')),(q.lm,('#3a1f4e','#c9572f','#ffd66b'))):
        if M.any():
            l=G(q.L,.8);t=l+(dot-.5)*.42;c=np.where((t>.62)[...,None],hx(cs[2]),np.where((t>.24)[...,None],hx(cs[1]),hx(cs[0])));o=np.where(M[...,None],c,o)
    e=tinta(q,.35,q.lm);o=mix(o,ink,np.clip(e*q.lm*1.,0,1));o=mix(o,ink,borde(q.lm,2)*.9);o=mix(o,ink,borde(q.ti,2)*.9)
    ed=tinta(q,.5,q.su)*q.su;o=mix(o,ink,G(ed,.7)*.9)
    k=luz(q,(-.45,.5,.75) if PRO else (-.62,.62,.5),2.2);base=np.zeros((RH,RW,3),np.float32)+hx('#fff1d6');sh=np.zeros((RH,RW,3),np.float32)+hx('#8b6fc0')
    if 'traje' in COL:base[:]=hx(COL['traje']);sh[:]=osc(hx(COL['traje']),.6)
    dt=COL.get('detalle','#ff6a3d');vi=COL.get('visor','#19c3c9')
    for M,a,b in((q.gu,dt,'#a02a4f'),(q.bo,dt,'#8e2350'),(q.ar,'#ffc93c','#c9702f'),(q.pe,'#ffc93c','#c9702f'),(q.v,vi,'#12305e'),(q.pd,'#ffc93c','#c9702f')):base[M]=hx(a);sh[M]=hx(b) if a[0]=='#' and a in('#ff6a3d','#ffc93c','#19c3c9') else osc(hx(a))
    if PRO:c_=vivo(q);base=np.where((q.mb&~q.pd)[...,None],c_,base);sh=np.where((q.mb&~q.pd)[...,None],osc(c_,.5),sh)
    t=k+(dot-.5)*.36;c=np.where((t>.22)[...,None],base,sh);c=np.where((k<-.30)[...,None],sh*.55,c)
    c=np.where((q.v&(k>.80))[...,None],1,c);bri=q.v&(np.abs(xx*.6+yy*.8-(np.median((xx*.6+yy*.8)[q.v]) if q.v.any() else 0)-14)<9);c=np.where(bri[...,None],c*.4+.6,c)
    rim=(q.n[...,0]>.55)&(q.n[...,2]<.62)&q.mb;c=np.where(rim[...,None],hx('#6ff0e0'),c)
    o=mix(o,c,q.m);o=mix(o,ink,np.clip(costuras(q)*.55,0,1));o=mix(o,ink,gordo(tinta(q,.42),3)*cv2.dilate(q.mb.astype(np.uint8),KN(3)));o=mix(o,ink,borde(q.mb,5))
    ls=[l for l in T('cartel','' if MOD else 'MAR DE LA|TRANQUILIDAD, 1969').upper().split('|') if l.strip()][:2]
    if not ls:return o
    if 'ct' not in P:
        fo=cabe(max(ls,key=len),COMIC,60,1180);an=max(fo.getlength(l) for l in ls)+40;al=len(ls)*60+44
        def fn(d):d.rectangle((56,64,86+an,64+al),fill=255)
        P['ct']=(capa(fn),capa(lambda d:d.rectangle((66,74,76+an,54+al),fill=255)),capa(lambda d:[d.text((96,82+i*60),l,font=fo,fill=255) for i,l in enumerate(ls)]))
    a,b,c=P['ct'];o=mix(o,ink,a);o=mix(o,hx('#ffd84a'),b);o=mix(o,ink,c);return o
def plano(q,f):
    if 'p' not in P:
        g=np.maximum((xx%24<1)*.10,(xx%120<1.4)*.22);g=np.maximum(g,np.maximum((yy%24<1)*.10,(yy%120<1.4)*.22));P['p']=(g,ruido(300,7),grano(3))
        fo=F(MONO,27);fg=F(MONO,36,700);x0,y0,x1,y1=[v*2 for v in E_['caja']];cx=min(1290,max(x1+70,1120));piso=2052;med=T('medida','' if MOD else '1,93 m')
        def fn(d):
            d.rectangle((36,36,W*2-36,H*2-36),outline=255,width=3);d.rectangle((52,52,W*2-52,H*2-52),outline=150,width=2)
            if med:
                d.line((cx,y0,cx,piso-2),fill=255,width=3)
                for y in(y0,piso-2):d.line((cx-28,y,cx+28,y),fill=255,width=3);k=26 if y<1000 else -26;d.polygon([(cx,y),(cx-10,y+k),(cx+10,y+k)],fill=255)
                for i in range(1,24):
                    y=piso-2-i*80
                    if y>y0:d.line((cx,y,cx+18 if i%5 else cx+32,y),fill=200,width=2)
                t=Image.new('L',(300,54),0);ImageDraw.Draw(t).text((0,0),med,font=fg,fill=255);t=t.crop((0,0,int(fg.getlength(med))+4,54)).rotate(90,expand=1);d._image.paste(t,(int(cx)+36,int((y0+piso)/2-t.size[1]/2)))
            ti=T('titulo','MI PRODUCTO' if MOD else 'TRAJE LUNAR');d.text((84,84),ti,font=cabe(ti,MONO,52,1200,700),fill=255);d.text((84,152),T('subtitulo','' if MOD else 'estudio de la caminata'),font=fo,fill=210)
            ce=[(a.strip().upper(),b.strip()) for a,_,b in(x.partition(':') for x in T('ficha','' if MOD else 'Pieza:ASTRONAUTA 01|Alto:1,93 m|Hoja:1').split('|')) if b.strip()][:3]
            if ce:
                d.rectangle((84,2290,1356,2476),outline=255,width=3);co=[84,760,1060] if len(ce)==3 else [84,760] if len(ce)==2 else [84]
                for i,(a,b) in enumerate(ce):
                    if i:d.line((co[i],2290,co[i],2476),fill=255,width=3)
                    an=(co+[1356])[i+1]-co[i]-44;d.text((co[i]+24,2312),a,font=cabe(a,MONO,27,an),fill=190);d.text((co[i]+24,2374),b,font=cabe(b,MONO,36,an,700),fill=255)
            i_,d_=[[v*2 for v in E_[k]] for k in('izq','der')] if MOD else ([478,760],[960,690])
            for (a0,b0),lado,t in((d_,1,T('señal1','' if MOD else 'visor dorado')),(i_,-1,T('señal2','' if MOD else 'mochila con aire'))):
                if not t:continue
                b1=max(250,b0-330);wd=fo.getlength(t);a1=min(W*2-96-wd,a0+110) if lado>0 else max(96,a0-wd-60);an=a1 if lado>0 else a1+wd
                d.line((a0,b0,an,b1),fill=235,width=3);d.line((a1,b1,a1+wd,b1),fill=235,width=3);d.text((a1,b1-42),t,font=fo,fill=255);d.ellipse((a0-7,b0-7,a0+7,b0+7),fill=255)
        P['pt']=capa(fn)
        def fr(d):
            for x in range(60,W*2-60,34):d.line((x,2052,x-26,2084),fill=150,width=2)
            d.line((60,2052,W*2-60,2052),fill=230,width=4)
        P['ps']=capa(fr)
    g,nb,gr=P['p'];o=mix(hx('#0d3f8f'),hx('#1458b4'),nb)*np.ones((RH,RW,1),np.float32)+gr[...,None]*.008;o=mix(o,1.,g);o=mix(o,1.,P['ps']*.8)
    k=luz(q,(-.5,.6,.6),2);hat=st(.30,.0,k)*(np.abs(((xx+yy)%9)-4.5)<.9)*.55
    o=mix(o,hx('#0b357c'),q.m*.82);o=mix(o,hx('#7fb4ff'),q.m*hat+0*q.m);o=mix(o,hx('#bcd9ff'),q.v*st(.35,.9,k)*.55)
    e=np.clip(gordo(tinta(q,.30),2)+costuras(q)*.75,0,1);o=mix(o,1.,np.clip(e,0,1)*.92);o=mix(o,1.,borde(q.mb,2));o=mix(o,1.,P['pt']*.95);return o
def mapa(q,f):
    if 'm' not in P:
        t=cv2.imdecode(np.fromfile(os.path.join(AQUI,'datos','crater.jpg'),np.uint8),0).astype(np.float32)/255;h,w=t.shape;s=1.02*max((RH+20)/h,(W+300)*S/w);t=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);
        lv=G(t,14)*22;cn=np.abs(lv-np.round(lv));gx=np.hypot(cv2.Sobel(lv,5,1,0),cv2.Sobel(lv,5,0,1))/8*S+1e-3;cu=np.clip(1.4-cn/gx,0,1)*(gx>.004);P['m']=(t,cu,(t-G(t,70))*3.6+.40+(G(t,70)-t.mean())*1.6)
        fo=F(MONO,34);l1,l2=(T('mapa','' if MOD else '0,674° N   23,473° E|20 · 07 · 1969')+'|').split('|')[:2]
        P['mt']=capa(lambda d:(d.text((64,70),l1,font=cabe(l1,MONO,34,1300) if l1 else fo,fill=255),d.text((64,120),l2,font=cabe(l2,MONO,34,1300) if l2 else fo,fill=255)))
    t,cu,cu2=P['m'];mx=max(1,t.shape[1]-RW);dx=int(f*1.1*S)%(2*mx);dx=min(dx,2*mx-1-dx);sl=(slice(0,RH),slice(dx,dx+RW));b=np.clip(cu2[sl],0,1)
    o=mix(hx('#03141c'),hx('#5fb0ae'),b**1.25);o=mix(o,hx('#c8fff0'),cu[sl]*.20)
    vi=st(330,760,np.hypot((xx-360)*1.3,yy-640));o=o*(1-.6*vi[...,None])
    som=G(np.roll(q.mb.astype(np.float32),(round(26*S),round(-22*S)),(0,1)),13);o=o*(1-.75*som[...,None])
    k=luz(q,(.55,.62,.55));tx=q.C.mean(-1)
    if PRO and q.mb.any():lo,hi=np.percentile(tx[q.mb&~q.pd] if (q.mb&~q.pd).any() else tx[q.mb],(4,98));tx=np.clip((tx-lo)/max(hi-lo,.25),0,1)*1.25-.1      # sin color, lo claro y lo oscuro se separan más para que las letras se lean
    c=mix(hx('#06222b'),hx('#e6fff8'),np.clip(.10+.72*np.clip(k,0,1)*(.45+.7*tx)+.12*tx,0,1));c=np.where(q.v[...,None],mix(hx('#04161d'),hx('#ffd23e'),np.clip(k,0,1)**2.2),c)
    o=mix(o,c,q.m);o=mix(o,hx('#04161d'),gordo(tinta(q,.5),2)*.6*q.mb);o=mix(o,1.,borde(q.mb,4))
    n=min(1,f/16);n=1-(1-n)**2
    def fn(d):
        pts=[(720+(592+10*math.sin(3*a))*math.cos(a),1290+(960+16*math.sin(2*a+1))*math.sin(a)) for a in np.linspace(-2.1,-2.1+6.55*n,int(200*n)+2)];d.line(pts,fill=255,width=11,joint='curve')
        for i in range(int(26*min(1,f/26))):
            x=60+i*27;y=2290+50*math.sin(i*.33)-i*4;d.ellipse((x-7,y-7,x+7,y+7),fill=255)
    o=mix(o,hx('#ffcf33'),capa(fn));o=mix(o,1.,P['mt']);return o
def cuaderno(q,f):
    sep=hx('#3a2415')
    if 'n' not in P:
        b=mix(hx('#ecdcb4'),hx('#f7ecd0'),ruido(300,4));b=b-.10*st(.60,.75,ruido(150,9))[...,None]*hx('#4b7da8')[::1]*.6;b=b+grano(2)[...,None]*.012;vi=st(330,760,np.hypot(xx-360,(yy-640)*.6));b=b*(1-.22*vi[...,None]*np.array([.6,.9,1.4]))
        if not MOD:
         hu=cv2.imdecode(np.fromfile(os.path.join(AQUI,'datos','huella.jpg'),np.uint8),0).astype(np.float32)/255
         hh0,hw0=hu.shape;cx,cy,r_=int(.655*hw0),int(.655*hh0),int(.185*hw0);h=cv2.resize(hu[cy-r_:cy+r_,cx-r_:cx+r_],(270,270),interpolation=cv2.INTER_AREA);h=cv2.rotate(h,cv2.ROTATE_90_COUNTERCLOCKWISE);Y,X=np.mgrid[0:270,0:270]
         rr=np.hypot(X/135-1,Y/135-1);d=st(.62,.30,h)*(.55+.45*(((X+Y)%6)<3))+st(.36,.18,h)*.6;d=np.clip(d,0,1)*st(1.0,.78,rr);z=round(222*S);d=cv2.resize(d.astype(np.float32),(z,z));lay=np.zeros((RH,RW),np.float32);j,i=round(1046*S),round(40*S);lay[j:j+z,i:i+z]=d[:RH-j];b=mix(b,sep,lay*.9)
        # lejanias a la acuarela
        r=ruido(170,12);c1=880+44*np.sin(xx/95+1)+24*np.sin(xx/37)+r*70-70;aw=st(0,14,yy-c1)*st(1010,930,yy);b=mix(b,hx('#8fa3a6'),aw*.42*(.6+.8*r));e=np.exp(-((yy-c1-3)/2.)**2);b=mix(b,sep,e*.35)
        P['n']=b
        nt=[l for l in T('notas','' if MOD else 'en la Luna no hay viento:|la huella sigue ahí').split('|') if l.strip()][:2];ti=T('fig','Fig. 1');nx=640 if not MOD else 96;sn=cabe(max(nt,key=len),MANO,58,W*2-nx-80) if nt else None;sg=cabe(ti,FINA,96,1200) if ti else None
        def fn(d):
            
            if ti:d.text((66,50),ti,font=sg,fill=255,stroke_width=1);d.line((66,172,76+sg.getlength(ti),166),fill=255,width=4)
            for i,l in enumerate(nt):d.text((nx,2204+i*72),l,font=sn,fill=255)
            if nt:y=2218+72*len(nt);d.line((nx,y,nx+sn.getlength(nt[-1]),y-6),fill=255,width=4)
        P['nt']=capa(fn)
        P['ht']=[(np.abs(((xx*math.cos(a)+yy*math.sin(a)+1.6*np.sin((xx*math.sin(a)-yy*math.cos(a))/21))%p)-p/2),p) for a,p in((.75,6.2),(2.2,7.0),(1.25,5.2))]
    o=P['n'].copy();gy=1062
    k=luz(q,(.55,.65,.5),1.0);tx=q.C.mean(-1);ha=np.zeros((RH,RW),np.float32);fz=[(.34,.0),(.02,-.35),(-.22,-.6)]
    for (h_,p),(a,b) in zip(P['ht'],fz):
        an=p*.32*st(a,b,k)+ .9*st(.62,.25,tx)*(p<6.5);ha=np.maximum(ha,st(an+.5,an-.5,h_)*(an>.12))
    so=((np.hypot((xx-430)/235,(yy-gy+4)/15)<1))*(yy>1040)*(P['ht'][0][0]<1.0);o=mix(o,sep,so*.6)
    c=mix(hx('#cdb898'),hx('#fbf3df'),st(-.3,.6,k));c=c*(.62+.42*tx[...,None])
    for M,a in((q.v,COL.get('visor','#d99a2b')),(q.ar,'#3f6fa8'),(q.gu,COL.get('detalle','#8a7763')),(q.bo,COL.get('detalle','#5b4a3f')),(q.pe,'#c98a3a'),(q.pd,'#c98a3a')):c=np.where(M[...,None],mix(hx(a)*.55,np.minimum(hx(a)*1.3,1),st(-.2,.9,k)),c)
    if PRO:c=np.where((q.mb&~q.pd)[...,None],mix(hx('#f3e6c8'),vivo(q,1.05),np.float32(.72))*(.72+.30*st(-.2,.7,k))[...,None],c)
    elif 'traje' in COL:c=np.where((q.mb&~(q.v|q.gu|q.bo|q.ar|q.pe))[...,None],mix(c,hx(COL['traje'])*(.7+.3*st(-.3,.6,k))[...,None],np.float32(.7)),c)
    rj=np.bool_(not PRO and 'traje' not in COL)&q.mb&((q.C[...,0]-q.C[...,1])>.22);c=np.where(rj[...,None],hx('#b23a2a'),c)
    o=mix(o,c,q.m*.93);o=mix(o,sep,ha*q.mb*.80);o=mix(o,sep,np.clip(gordo(tinta(q,.35),2)*.9+costuras(q)*.6,0,1));o=mix(o,sep,borde(q.mb,2));o=mix(o,sep,P['nt']*.9);return o
def afiche(q,f):
    if 'a' not in P:
        o=np.zeros((RH,RW,3),np.float32)+hx('#ff6f61');g=ruido(5,3,2);r=np.hypot(xx-395,yy-470);n=grano(5)
        for R,c in((520,'#ff8466'),(410,'#ff9d6c'),(300,'#ffe3a6')):o=np.where((r<R)[...,None],hx(c),o)
        som=st(-170,260,(xx-395)*.6+(yy-470)*.5+n*70);o=np.where(((r<300)&(som>.5))[...,None],hx('#ffcf86'),o)
        for i,(b,am,c,c2) in enumerate(((800,80,'#b8446e','#97345f'),(880,56,'#6b2a5e','#54204f'))):
            pk=np.abs(((xx/(150-i*30)+i*.4)%2)-1)*am*1.7+np.abs(((xx/71+.7)%2)-1)*am*.5;y=b+am-pk;M=yy>y;o=np.where(M[...,None],hx(c),o);l=M&((((xx/(150-i*30)+i*.4)%2)+n*.10+(yy-y)*.0006)>1.);o=np.where(l[...,None],hx(c2),o)
        o=np.where((yy>985)[...,None],hx('#ffc168'),o);o=np.where(((yy>985)&(yy-985<60+n*26))[...,None],hx('#f7a556'),o)
        for x,y,rx in((110,1160,86),(610,1210,120),(560,1050,50),(250,1245,60)):
            a=np.hypot((xx-x)/rx,(yy-y)/(rx*.26));o=np.where((a<1)[...,None],hx('#e88a4a'),o);o=np.where((np.hypot((xx-x)/rx,(yy-y-rx*.07)/(rx*.24))<.92)[...,None],hx('#ffd48a'),o)
        P['a']=(o,n)
    o,n=P['a'];o=o.copy()
    s=q.mb.astype(np.float32);M=np.float32([[1,-.42,.42*1040],[0,-.23,1040*1.23]]);sh=afin(s,M);o=mix(o,hx('#a83a63'),(G(sh,1)>.5)*(yy>1030)*1.)
    k=luz(q,(.75,.45,.35),6);kk=k+n*.045;P3=lambda a,b,c:np.where((kk>.42)[...,None],hx(a),np.where((kk>-.02)[...,None],hx(b),hx(c)))
    c=P3('#fff4dc','#f4b9a0','#8e3d72');Pc=lambda c:np.where((kk>.42)[...,None],mix(c,hx('#fff4dc'),np.float32(.22)),np.where((kk>-.02)[...,None],mix(c*.86,hx('#e8665a'),np.float32(.22)),osc(c,.42,'#54204f',.5)))
    if 'traje' in COL:c=Pc(hx(COL['traje']))
    if PRO:c=Pc(vivo(q))
    for M_,t in((q.v,('#2fd0c3','#137c93','#123a63')),(q.gu,('#ff8a5c','#d9485f','#6b2458')),(q.bo,('#d9485f','#8e2f66','#4a1d4f')),(q.ar,('#2fd0c3','#137c93','#123a63')),(q.pe,('#ffc168','#e8804a','#a83a63')),(q.pd,('#ffe3a6','#f4a261','#a83a63'))):c=np.where(M_[...,None],P3(*t),c)
    for M_,k_ in((q.v,'visor'),(q.gu|q.bo,'detalle')):
        if k_ in COL and not PRO:c=np.where(M_[...,None],Pc(hx(COL[k_])),c)
    kv=luz(q,(.2,.75,.6));c=np.where((q.v&(kv>.93))[...,None],hx('#eafff6'),c)
    e=G(tinta(q,.75),.8);o=mix(o,c,q.m);o=mix(o,hx('#5a1f58'),e*.55*q.mb);return o
def blanconegro(q,f):
    if 'b' not in P:
        ban=(xx+18*np.sin(yy/210)>205)&(xx+14*np.sin(yy/160+2)<430);P['b']=ban
    ban=P['b'];hor=930
    fo=np.zeros((RH,RW),bool);fo|=ban&(yy<hor);r=np.hypot(xx-575,yy-215);fo^=(r<92);fo^=((np.hypot(xx-545,yy-195)<17)|(np.hypot(xx-610,yy-240)<24)|(np.hypot(xx-585,yy-165)<10))
    pi=yy>=hor;c=(xx-318)/(yy-hor+70);fo=np.where(pi,(np.abs(c-.0)<.95),fo)
    for x,y,a in((110,1010,70),(640,1100,90),(560,980,40),(80,1190,80)):
        d=np.hypot((xx-x)/a,(yy-y)/(a*.25));fo=np.where(pi,fo^((d<1)&(np.hypot((xx-x)/a,(yy-y-a*.08)/(a*.25))>.9)),fo)
    fo^=(np.abs(yy-hor)<2)&~ban
    s=q.mb.astype(np.float32);M=np.float32([[1,.55,-.55*1060],[0,-.30,1060*1.30]]);sh=G(afin(s,M),1.5)>.5;fo=np.where(pi&sh,~fo,fo)
    k=luz(q,(.72,.45,.4),2.4);neg=k<.10;neg|=q.v;neg|=q.bo&(k<.72);neg|=q.gu&(k<.45);neg|=np.bool_(PRO)&(q.C.mean(-1)<.33);kv=luz(q,(.15,.7,.62));neg&=~(q.v&((kv>.93)|((kv>.60)&(kv<.68))))
    ln=(np.clip(gordo(tinta(q,.38),3)+costuras(q)*.9,0,1)>.5);neg=np.where(ln,~(neg&~(k>.10)) if 0 else np.where(neg,False,True),neg)
    der=q.mb&(xx>1e9);per=np.where(q.mb,neg,fo)
    inv=ban&q.mb;per=np.where(inv,~per if 0 else per,per)
    bo=borde(q.mb,4)>.4;out=np.where(bo,np.where(cv2.dilate((q.mb&neg).astype(np.uint8),KN(13))>0,False if 0 else ~fo,~fo),per)
    lum=1-out.astype(np.float32);lum=st(.3,.7,G(lum,.9));return mix(hx('#0a0a0a'),hx('#fbfaf6'),lum)
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def pixel(q,f):
    w,h=135,240;R=lambda a:cv2.resize(a.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA);N_=lambda a:R(a)>.5;b=np.tile(BAY,(h//4+1,w//4+1))[:h,:w];Y,X=np.mgrid[0:h,0:w]
    def ramp(v,cs,d=.9):
        cs=np.stack([hx(c) for c in cs]);i=np.clip(np.floor(v*len(cs)+b*d),0,len(cs)-1).astype(int);return cs[i]
    o=ramp(np.clip(Y/160,0,1),('#0b0a2a','#151244','#231a63','#3b2a86','#6a3fa0'),1.0)
    rg=np.random.default_rng(6)
    for i in range(75):
        y,x=rg.integers(0,140),rg.integers(0,w);o[y,x]=hx('#fff7d6' if (i+f//10)%7 else '#8f86d8')
        if i%15==0 and 0<y<138 and 0<x<w-1:o[y-1,x]=o[y+1,x]=o[y,x-1]=o[y,x+1]=hx('#8f86d8')
    ex,ey,er=95,43,31;d=np.hypot(X-ex,Y-ey);nx,ny=(X-ex)/er,(Y-ey)/er;nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1));l=np.clip(-.5*nx-.5*ny+.7*nz,0,1);
    if 'px' not in P:P['px']=(cv2.resize(ruido(260,21),(w,h)),cv2.resize(ruido(130,23),(w,h)))
    t1,t2=P['px'];t1=np.roll(t1,f//20,1);t2=np.roll(t2,f//10,1);E=ramp(l,('#0f1f5c','#1746a0','#2a7fd8','#5cc3f0'));la=ramp(l,('#123c3a','#1f7a4d','#63b84f','#b9e07a'));nu=ramp(l,('#4a5aa8','#9db4e6','#e8f3ff','#ffffff'));E=np.where((t1>.53)[...,None],la,E);E=np.where((t2>.57)[...,None],nu,E);
    if LUNAR:o=np.where((d<er)[...,None],E,o);o=np.where(((d>=er)&(d<er+1.3))[...,None],hx('#7fd0ff'),o)
    su=N_(q.su)|N_(q.lm)|N_(q.mb)|N_(q.ti)&(Y>120);L=R(q.L);hz=N_(q.su)
    z=R(np.minimum(q.Z,60));o=np.where(hz[...,None],np.where((z>16)[...,None],ramp(L*.95,('#241a4d','#3d2f72','#5b4a96','#7f6cb8')),ramp(L*1.05,('#2a1d4f','#4b3a7c','#7a68a8','#a99acb','#d8cfe6'))),o)
    lm=N_(q.lm);C=np.stack([R(q.C[...,i]) for i in range(3)],-1);au=(C[...,0]-C[...,2])>.12;o=np.where(lm[...,None],np.where(au[...,None],ramp(L*1.1,('#5a2a1e','#a8541f','#e8952b','#ffd95a')),ramp(L*1.05,('#2b2550','#5b5a8c','#a3a8cc','#f0f3ff'))),o)
    m=N_(q.mb);wm=R(q.mb)+1e-3;k=R(luz(q,(-.60,.60,.55))*q.mb)/wm;tx=R(q.C.mean(-1)*q.mb)/wm;v=np.clip(.46+.5*k,0,1)*(.70+.36*tx)
    c=ramp(v,('#3a2c5e','#6d5f92','#a79dc0','#d9d2e2','#fffaf0'),.55);NV=np.float32([.30,.52,.78,1.0,1.18]);Pp=lambda c:np.clip(mix(hx('#2a1d4f'),c,np.float32(.88))*NV[np.clip(np.floor(v*5+b*.55),0,4).astype(int)][...,None]+.02,0,1)
    if PRO:B8=np.stack([R(vivo(q,1.35)[...,i]*q.mb) for i in range(3)],-1)/wm[...,None];c=Pp(np.round(B8*7)/7)
    elif 'traje' in COL:c=Pp(hx(COL['traje']))
    for M,cs in((q.v,('#5a1f1a','#b4481c','#f08a24','#ffd44a','#fff6c0')),(q.gu,('#1c1838','#3a3560','#62608c','#9a9cc0')),(q.bo,('#15122c','#2c2750','#4c4878','#8280ac')),(q.ar,('#13307a','#1f5fd0','#4aa0ff')),(q.pe,('#a8541f','#ffd95a')),(q.pd,('#5a2a1e','#a8541f','#e8952b','#ffd95a'))):c=np.where(N_(M)[...,None],ramp(np.clip(.45+.55*k,0,1)**(1.6 if M is q.v else 1),cs,.6),c)
    for M,k_ in((q.v,'visor'),(q.gu|q.bo,'detalle')):
        if k_ in COL and not PRO:c=np.where(N_(M)[...,None],Pp(hx(COL[k_])),c)
    li=cv2.resize(tinta(q,.55),(w,h),interpolation=cv2.INTER_AREA)>.34;c=np.where((li&m)[...,None],c*.55+hx('#1a1236')*.35,c);o=np.where(m[...,None],c,o)
    out=(cv2.dilate(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0)&~m;o=np.where(out[...,None],hx('#120c2b'),o);iz=np.roll(m,-1,1)&~m;o=np.where((iz)[...,None],hx('#8fd8ff'),o)
    return cv2.resize(o.astype(np.float32),(RW,RH),interpolation=cv2.INTER_NEAREST)
# ------------------------------------------------ los que ya vienen en 3D
def foto(ruta):
    im=cv2.imdecode(np.fromfile(ruta,np.uint8),1);im=im[:,::-1] if ESP else im
    return cv2.resize(im,(RW,RH),interpolation=cv2.INTER_LANCZOS4 if im.shape[1]<RW else cv2.INTER_AREA)[...,::-1].astype(np.float32)/255
def luna(ruta,f):       # copia de película: brillo que se derrama, grano, viñeta y las crucecitas de la cámara
    a=foto(ruta);a=a+np.clip(G(a,14)-.47,0,None)*.35;a=a*np.array([1.05,.99,.93],np.float32)+np.array([.043,.035,.039],np.float32);a=a+G(np.random.default_rng(f//2).normal(0,1,(RH,RW)),.8)[...,None]*.043*S
    if 'cr' not in P:
        cr=np.zeros((RH,RW),np.float32)
        for x in(120,360,600):
            for y in range(160,1240,240):cr=np.maximum(cr,((np.abs(xx-x)<.6)&(np.abs(yy-y)<9.5))|((np.abs(yy-y)<.6)&(np.abs(xx-x)<9.5)))
        P['cr']=cr
    return (a*(1-.7*P['cr'][...,None]))*(1-.35*np.clip(np.hypot((xx-360)/360,(yy-640)/640)-.55,0,1))[...,None]
estudio=plasti=lambda ruta,f:foto(ruta)
PASO={'comic':2,'plano':2,'mapa':1,'cuaderno':2,'afiche':2,'blanconegro':2,'pixel':3,'luna':1,'estudio':1,'plasti':3}
def guardar(ruta,im):
    ok,b=cv2.imencode('.png',(np.clip(im,0,1)[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1]);t=ruta+'.tmp';b.tofile(t);os.replace(t,ruta)
if __name__=='__main__':
    # trabajos: [[acabado, cuadro, entrada, salida]…]; espera a que Blender deje cada entrada y la borra cuando ya nadie la usa
    n=0;t0=time.time()
    for e,f,ent,sal,ult in A['trabajos']:
        if not os.path.exists(sal):
            while not os.path.exists(ent):
                if os.path.exists(A['fin']) and not os.path.exists(ent):print('FALTAN_CUADROS');sys.exit(0)
                time.sleep(.15)
            im=globals()[e](ent,f) if e in('luna','estudio','plasti') else globals()[e](cargar(ent),f+1);guardar(sal,im);n+=1
        if ult and os.path.exists(ent):os.remove(ent)
    print('ACABADOS',n,round(time.time()-t0,1))
