# EXR (zonas+profundidad) → dibujo: relleno PNG + líneas vectoriales que salen del MISMO borde.
# El temblor es un campo de deformación del plano entero: mueve línea y color juntos, nunca se separan.
import OpenEXR,numpy as np,cv2,sys,glob,json,os
src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
C={'piel':(1,0,0),'camisa':(0,1,0),'pantalon':(0,0,1),'zapato':(1,1,0),'pelo':(0,1,1),'pantalla':(1,0,1)};N=list(C)
H,W=1080,1920
def campo(sem,am,esc):
    r=np.random.default_rng(sem);g=r.normal(size=(int(H/esc)+4,int(W/esc)+4)).astype('f4')
    b=cv2.resize(g,(W+int(esc*3),H+int(esc*3)),interpolation=cv2.INTER_CUBIC)[:H,:W];return b/b.std()*am
def arcos(lab,z):
    # aristas entre pixeles: cambia la zona, o salta la profundidad dentro de la misma zona
    z=np.where(lab<0,50,z)
    def saltos(ax):
        a=np.diff(z,axis=ax);p=np.pad(np.abs(a),[(1,1) if i==ax else (0,0) for i in(0,1)])
        n=p.shape[ax];v=np.minimum(np.take(p,range(0,n-2),ax),np.take(p,range(2,n),ax))
        m=np.minimum(*( [z[:,:-1],z[:,1:]] if ax else [z[:-1],z[1:]]));return np.abs(a)>.012*m+6*v+.004
    lh=lab[:,1:]!=lab[:,:-1];lv=lab[1:]!=lab[:-1]
    # un salto de profundidad pegado al borde de zona es el mismo borde: no se dibuja dos veces
    b=np.zeros(lab.shape,'u1');b[:,1:]|=lh;b[:,:-1]|=lh;b[1:]|=lv;b[:-1]|=lv;b=cv2.dilate(b,np.ones((9,9),'u1'))>0
    ph=saltos(1)&~lh&~b[:,1:];pv=saltos(0)&~lv&~b[1:]
    ad={}
    def une(p,q,t):ad.setdefault(p,{})[q]=t;ad.setdefault(q,{})[p]=t
    for m,t in((lh,1),(ph,2)):
        for y,x in zip(*np.nonzero(m)):une((x+1,y),(x+1,y+1),t)
    for m,t in((lv,1),(pv,2)):
        for y,x in zip(*np.nonzero(m)):une((x,y+1),(x+1,y+1),t)
    res=[];vis=set();clave=lambda a,b:(a,b) if a<b else (b,a)
    def sigue(p,q):
        r=[p,q];vis.add(clave(p,q));t=[ad[p][q]]
        while len(ad[r[-1]])==2:
            s=[w for w in ad[r[-1]] if clave(r[-1],w) not in vis]
            if not s:break
            vis.add(clave(r[-1],s[0]));t.append(ad[r[-1]][s[0]]);r.append(s[0])
        return r,sum(v==2 for v in t)>len(t)/2
    for p in [p for p in ad if len(ad[p])!=2]:
        for q in list(ad[p]):
            if clave(p,q) not in vis:res.append(sigue(p,q))
    for p in ad:
        for q in ad[p]:
            if clave(p,q) not in vis:res.append(sigue(p,q))
    o=[]
    for r,int_ in res:
        L=len(r)
        if L<(26 if int_ else 14):continue
        a=np.array(r,'f4')
        if all(v[0]<=1 or v[0]>=W-1 or v[1]<=1 or v[1]>=H-1 for v in r):continue
        cerr=r[0]==r[-1];k=cv2.getGaussianKernel(13,2.6)[:,0]
        pad=np.concatenate([a[-7:-1],a,a[1:7]]) if cerr else np.concatenate([2*a[0]-a[6:0:-1],a,2*a[-1]-a[-2:-8:-1]])
        s=np.stack([np.convolve(pad[:,i],k,'valid') for i in(0,1)],1)
        # tramos rectos cortos: contorno de mano que dibuja por golpes, no curva de computadora
        d=cv2.approxPolyDP(s.reshape(-1,1,2).astype('f4'),1.25,False)[:,0]
        o.append({'p':[[round(float(x),1),round(float(y),1)] for x,y in d],'i':int(int_),'c':int(cerr)})
    return o
def limpia(m,mn): # manchas chicas y huecos chicos fuera: la sombra es una forma, no ruido
    m=(cv2.GaussianBlur(m.astype('f4'),(0,0),2.4)>.5).astype('u1')
    for inv in(0,1):
        q=(1-m) if inv else m;n,l,s,_=cv2.connectedComponentsWithStats(q,connectivity=4);ch=np.isin(l,[i for i in range(1,n) if s[i,4]<mn]);m[ch]=inv
    return m>0
def sombras(lab,luz):
    im=np.zeros((H,W,4),'u1');pl=[]
    for k,um in(('piel',.27),('camisa',.36),('pelo',.5)):
        i=N.index(k);m=(lab==i).astype('f4')
        if m.sum()<50:continue
        b=lambda s:cv2.GaussianBlur(luz*m,(0,0),s)/np.maximum(cv2.GaussianBlur(m,(0,0),s),1e-3)
        f=b(3.2);z=(f>um) if k=='pelo' else (f<um);z=limpia(z&(m>0),420)&(m>0);im[z]=(*[int(c*255) for c in C[k][::-1]],255)
        if k=='camisa':  # fondo de pliegue: marca de tinta fina
            # valle de la tela → línea central → trazo de pluma con puntas
            from skimage.morphology import skeletonize
            d=b(2.6)-b(15);e=cv2.erode(m.astype('u1'),np.ones((11,11),'u1'));sk=skeletonize(limpia((d<-.045)&(e>0),160));n,l,s,_=cv2.connectedComponentsWithStats(sk.astype('u1'),connectivity=8)
            for i2 in range(1,n):
                if s[i2,4]<34:continue
                pts=[tuple(q) for q in np.argwhere(l==i2)];S=set(pts)
                def lejos(o):
                    pr={o:None};fila=[o]
                    for u in fila:
                        for dy in(-1,0,1):
                            for dx in(-1,0,1):
                                v=(u[0]+dy,u[1]+dx)
                                if v in S and v not in pr:pr[v]=u;fila.append(v)
                    c=[fila[-1]]
                    while pr[c[-1]] is not None:c.append(pr[c[-1]])
                    return fila[-1],c
                o,_c=lejos(pts[0]);_o,c=lejos(o)
                if len(c)<34:continue
                v=np.array([(x,y) for y,x in c],'f4');K=cv2.getGaussianKernel(25,6)[:,0];pad=np.concatenate([np.repeat(v[:1],12,0),v,np.repeat(v[-1:],12,0)]);v=np.stack([np.convolve(pad[:,q],K,'valid') for q in(0,1)],1)[::9]
                pl.append({'p':[[round(float(q),1) for q in w] for w in v],'f':round(float(-np.mean([d[y,x] for y,x in c])),3)})
    return im,pl
P=json.load(open(src+'/puntos.json'));gx,gy=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'));T={}
for f in sorted(glob.glob(src+'/[0-9]*.exr')):
    n=int(os.path.basename(f)[:3]);p=OpenEXR.File(f,separate_channels=True).parts[0].channels
    g=lambda s:next(v.pixels for k,v in p.items() if k.endswith(s))
    rgb=np.dstack([g('Combined.R'),g('Combined.G'),g('Combined.B')]);z=g('Depth.Z').astype('f4');lab=np.full((H,W),-1,'i2')
    for i,k in enumerate(N):lab[(np.abs(rgb-C[k]).sum(2)<.3)&(g('Combined.A')>.5)]=i
    dx=campo(n*2+1,2.3,60)+campo(n*2+2,.9,16);dy=campo(n*2+101,2.3,60)+campo(n*2+102,.9,16)
    lab=cv2.remap(lab,gx+dx,gy+dy,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE);z=cv2.remap(z,gx+dx,gy+dy,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
    # bordes de zona sin dientes: mayoría local
    v=[cv2.GaussianBlur((lab==i).astype('f4'),(0,0),1.6) for i in range(-1,len(N))];lab=(np.argmax(v,0)-1).astype('i2')
    # hueco chico de fondo encerrado entre pelo y piel = pelo
    nc,l,s,_=cv2.connectedComponentsWithStats((lab<0).astype('u1'),connectivity=4)
    for i in range(1,nc):
        if s[i,4]<900 and np.any(lab[cv2.dilate((l==i).astype('u1'),np.ones((5,5),'u1'))>0]==4):lab[l==i]=4
    # isla chica de cualquier color = pasa al color que la rodea (si no, queda color sin línea)
    for z0 in range(-1,len(N)):
        nc,l,s,_=cv2.connectedComponentsWithStats((lab==z0).astype('u1'),connectivity=4)
        for i in range(1,nc):
            if s[i,4]<900 and s[i,2]<34 and s[i,3]<34:
                b=lab[(cv2.dilate((l==i).astype('u1'),np.ones((5,5),'u1'))>0)&(l!=i)]
                if len(b):v,c=np.unique(b,return_counts=True);lab[l==i]=v[c.argmax()]
    lf=f'{src}/luz_{n:03d}.exr'
    if os.path.exists(lf):
        q=OpenEXR.File(lf,separate_channels=True).parts[0].channels;luz=np.clip(next(v.pixels for k,v in q.items() if k.endswith('Combined.R')),0,1).astype('f4')
        luz=cv2.remap(luz,gx+dx,gy+dy,cv2.INTER_LINEAR);so,pl=sombras(lab,luz);cv2.imwrite(f'{out}/s{n:03d}.png',so)
    im=np.zeros((H,W,4),'u1')
    for i,k in enumerate(N):im[lab==i]=(*[int(c*255) for c in C[k][::-1]],255)
    cv2.imwrite(f'{out}/{n:03d}.png',im);T[n]={'arcos':arcos(lab,z),'pt':P[str(n)],**({'pl':pl} if os.path.exists(lf) else {})}
json.dump(T,open(out+'/lineas.json','w'));open(out+'/lineas.js','w').write(f'window.CALCO=window.CALCO||{{}};CALCO["{os.path.basename(out)}"]='+json.dumps(T,separators=(',',':')))
print(out,{n:len(t['arcos']) for n,t in T.items()})
