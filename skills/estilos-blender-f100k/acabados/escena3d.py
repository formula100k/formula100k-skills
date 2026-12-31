# Arma la escena 3D de los acabados y dibuja sus cuadros. Lo llama estilos.mjs: no hace falta correrlo a mano.
# modos: capas (la base de los 7 acabados dibujados), luna, estudio, plasti
import bpy,sys,math,numpy as np,random,os,json,time
from mathutils import Vector,Matrix,Quaternion
sys.dont_write_bytecode=True
A=json.loads(sys.argv[sys.argv.index('--')+1]);MODO=A['modo'];OUT=A['salida'];FI=A.get('ficha',{});TOTAL=A['total'];LISTA=A['lista']
AQUI=os.path.dirname(os.path.abspath(__file__));DATOS=os.path.join(AQUI,'datos');LM=os.path.join(DATOS,'modulo.glb')
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.fps=30;FPS=30;rnd=random.Random(4);V5=bpy.app.version>=(5,0,0)
MOD=FI.get('modelo');COL=FI.get('colores',{});AZ0=58;AZ=AZ0 if not MOD else -float(FI.get('angulo',28));CAMINA=not MOD;LUNAR=FI.get('escenario','simple' if MOD else 'luna')=='luna' or MODO=='luna'
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def lugar(az,el,dist,mira=(0,-.02,.98)):
    return Vector(mira)+Vector((math.sin(math.radians(az))*math.cos(math.radians(el)),-math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))))*dist
def mira_a(p,mira=(0,-.02,.98)):return (p-Vector(mira)).to_track_quat('Z','Y').to_matrix()
# El set se armó para una cámara a 58° que después se espeja. Con un modelo propio no se espeja nada (sus letras saldrían al revés): se espeja el set.
raiz=bpy.data.objects.new('Set',None);sc.collection.objects.link(raiz)
if MOD:raiz.matrix_world=Matrix.Rotation(math.radians(AZ),4,'Z')@Matrix.Scale(-1,4,(1,0,0))@Matrix.Rotation(math.radians(-AZ0),4,'Z')
# ---- materiales
class N:
    def __init__(s,n):
        s.m=bpy.data.materials.new(n);s.m.use_nodes=True;s.t=s.m.node_tree;s.t.nodes.clear();s.o=s.n('ShaderNodeOutputMaterial')
    def n(s,t,**k):
        x=s.t.nodes.new(t)
        for a,b in k.items():setattr(x,a,b)
        return x
    def l(s,a,b):s.t.links.new(a,b)
    def pbr(s,col,rough=.6,met=0,bump=None,**kw):
        b=s.n('ShaderNodeBsdfPrincipled')
        for nm,v in[('Base Color',col),('Roughness',rough),('Metallic',met)]+[(k.replace('_',' '),v) for k,v in kw.items()]:
            if hasattr(v,'node'):s.l(v,b.inputs[nm])
            else:b.inputs[nm].default_value=v
        if bump:s.l(bump,b.inputs['Normal'])
        s.l(b.outputs[0],s.o.inputs[0]);return b
    def ruido(s,esc,det=4,rug=.55,coord='Object'):
        c=s.n('ShaderNodeTexCoord');x=s.n('ShaderNodeTexNoise');x.inputs['Scale'].default_value=esc;x.inputs['Detail'].default_value=det;x.inputs['Roughness'].default_value=rug;s.l(c.outputs[coord],x.inputs['Vector']);return x.outputs[0]
    def bump(s,h,f=.3,d=.02):
        b=s.n('ShaderNodeBump');b.inputs['Strength'].default_value=f;b.inputs['Distance'].default_value=d;s.l(h,b.inputs['Height']);return b.outputs[0]
    def mezcla(s,f,a,b):
        x=s.n('ShaderNodeMix',data_type='RGBA');I=[i for i in x.inputs if i.enabled]
        for i,v in zip(I,(f,a,b)):
            if hasattr(v,'node'):s.l(v,i)
            else:i.default_value=v
        return next(o for o in x.outputs if o.enabled)
    def aov(s,nm,v):
        x=s.n('ShaderNodeOutputAOV');x.aov_name=nm
        if hasattr(v,'node'):s.l(v,x.inputs['Value'])
        else:x.inputs['Value'].default_value=v
    def parte(s,k):
        x=s.n('ShaderNodeAttribute',attribute_name='parte');c=s.n('ShaderNodeMath',operation='COMPARE');s.l(x.outputs['Fac'],c.inputs[0]);c.inputs[1].default_value=k;c.inputs[2].default_value=.45;return c.outputs[0]
# ---- el personaje incluido: traje espacial con la caminata de una persona real
PISADAS=[];CICLO=39.23;VEL=float(FI.get('avanza',0));ar=None
if CAMINA:
    d=np.load(os.path.join(DATOS,'astronauta.npz'));O=[str(x) for x in d['huesos']];VEL=float(d['velocidad'])
    me=bpy.data.meshes.new('Traje');me.from_pydata(d['co'].tolist(),[],d['caras'].tolist());u=me.uv_layers.new(name='UV');u.data.foreach_set('uv',(d['uv'].astype(np.float32)/65535).ravel())
    at=me.attributes.new('parte','FLOAT','FACE');at.data.foreach_set('value',d['parte'].astype(np.float32));m=bpy.data.objects.new('Traje',me);sc.collection.objects.link(m)
    W_=d['pesos'].astype(np.float32)/255
    for i,k in enumerate(O):
        g=m.vertex_groups.new(name=k);w=W_[:,i]
        for q in np.unique(w[w>0]):g.add(np.nonzero(w==q)[0].tolist(),float(q),'REPLACE')
    ad=bpy.data.armatures.new('Huesos');ar=bpy.data.objects.new('Huesos',ad);sc.collection.objects.link(ar);bpy.context.view_layer.objects.active=ar;bpy.ops.object.mode_set(mode='EDIT')
    for i,k in enumerate(O):b=ad.edit_bones.new(k);b.head=d['cabeza'][i];b.tail=d['cola'][i];b.matrix=Matrix(d['matriz'][i].tolist())
    for i,k in enumerate(O):
        if str(d['padre'][i]):ad.edit_bones[k].parent=ad.edit_bones[str(d['padre'][i])]
    bpy.ops.object.mode_set(mode='OBJECT')
    md=m.modifiers.new('Huesos','ARMATURE');md.object=ar;md.use_deform_preserve_volume=True;m.parent=ar
    for pb in ar.pose.bones:pb.rotation_mode='QUATERNION'
    GI,CA,AL=d['giros'],d['cadera'],d['alto']
    def pose(f):
        t=CICLO+f%CICLO;i=int(t);k=t-i
        for j,n_ in enumerate(O):ar.pose.bones[n_].rotation_quaternion=Quaternion(GI[i,j].tolist()).slerp(Quaternion(GI[i+1,j].tolist()),k)
        ar.pose.bones['Hips'].location=(CA[i]*(1-k)+CA[i+1]*k).tolist();ar.location.z=float(AL[i]*(1-k)+AL[i+1]*k)
    if MODO=='plasti':
        import bmesh
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-4);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    imgs={k:bpy.data.images.load(os.path.join(DATOS,n_)) for k,n_ in(('Color','color.jpg'),('Bump','relieve.jpg'))}
    def traje():
        if MODO=='plasti':
            n=N('plasti');c=lin(COL.get('traje','#f2ead8'));dt=COL.get('detalle','#e8553b')
            for k,h in((1,COL.get('visor','#2b2350')),(2,dt),(3,dt),(4,'#f4b73c'),(5,'#f4b73c')):c=n.mezcla(n.parte(k),c,lin(h))
            h=n.n('ShaderNodeMath',operation='ADD');n.l(n.ruido(9,2),h.inputs[0]);n.l(n.ruido(55,3),h.inputs[1])
            n.pbr(c,.46,bump=n.bump(h.outputs[0],.5,.016),Subsurface_Weight=.18,Subsurface_Scale=.05,Coat_Weight=.12);return n.m
        n=N('traje');t=n.n('ShaderNodeTexImage');t.image=imgs['Color'];b=n.n('ShaderNodeTexImage');b.image=imgs['Bump'];b.image.colorspace_settings.name='Non-Color';c=t.outputs[0]
        def tine(c,h):
            x=n.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');I=[i for i in x.inputs if i.enabled];I[0].default_value=1;n.l(c,I[1]);I[2].default_value=lin(h);return next(o for o in x.outputs if o.enabled)
        if 'traje' in COL:c=tine(c,COL['traje'])
        if 'detalle' in COL:
            for k in(2,3):c=n.mezcla(n.parte(k),c,lin(COL['detalle']))
        tela=n.n('ShaderNodeMath',operation='MULTIPLY_ADD');n.l(n.ruido(260,2),tela.inputs[0]);tela.inputs[1].default_value=.12;n.l(b.outputs[0],tela.inputs[2])
        v=n.parte(1);gl=n.mezcla(v,c,lin(COL.get('visor','#f0a93c' if MODO=='estudio' else '#e8a63a')))
        rg=n.n('ShaderNodeMapRange');n.l(v,rg.inputs[0]);rg.inputs[3].default_value=.72;rg.inputs[4].default_value=.07
        n.pbr(gl,rg.outputs[0],v,bump=n.bump(tela.outputs[0],.55,.012))
        n.aov('id',1.0);x=n.n('ShaderNodeAttribute',attribute_name='parte');n.aov('parte',x.outputs['Fac']);return n.m
    me.materials.append(traje());me.shade_smooth();me.set_sharp_from_angle(angle=math.radians(50))
    if MODO=='plasti':x=m.modifiers.new('s','SMOOTH');x.factor=.5;x.iterations=3
    def poner(f):
        pose(f)
        for o,g in PISADAS:o.hide_render=f<g
# ---- tu modelo: un producto o un personaje en .glb, .gltf, .obj, .fbx o .stl
else:
    if not os.path.isfile(MOD):raise SystemExit('Error: no encuentro el modelo '+MOD)
    x=os.path.splitext(MOD)[1].lower();antes=set(bpy.data.objects)
    imp={'.glb':bpy.ops.import_scene.gltf,'.gltf':bpy.ops.import_scene.gltf,'.obj':bpy.ops.wm.obj_import,'.fbx':bpy.ops.import_scene.fbx,'.stl':bpy.ops.wm.stl_import}.get(x)
    if not imp:raise SystemExit('Error: el modelo tiene que ser .glb, .gltf, .obj, .fbx o .stl')
    imp(filepath=MOD);nue=[o for o in bpy.data.objects if o not in antes]
    for o in list(nue):
        if o.type in('CAMERA','LIGHT') or (o.type=='MESH' and any(o.name in c.name for a_ in nue if a_.type=='ARMATURE' for pb in a_.pose.bones for c in [pb.custom_shape] if c)):nue.remove(o);bpy.data.objects.remove(o)
    eje=bpy.data.objects.new('Modelo',None);sc.collection.objects.link(eje);pies=bpy.data.objects.new('Pies',None);sc.collection.objects.link(pies);pies.parent=eje
    for o in nue:
        if o.parent is None:o.parent=pies
    mallas=[o for o in nue if o.type=='MESH'];acc=[a_ for a_ in bpy.data.actions]
    if not mallas:raise SystemExit('Error: ese archivo no trae ninguna forma 3D')
    if len(mallas)>4000:raise SystemExit('Error: el modelo trae demasiadas piezas; expórtalo unido')
    L0,L1=(min(a_.frame_range[0] for a_ in acc),max(a_.frame_range[1] for a_ in acc)) if acc else(1,1);ANIM=L1-L0>2
    def cajas(fs):
        P=[]
        for f in fs:
            sc.frame_set(int(f));dg=bpy.context.evaluated_depsgraph_get()
            for o in mallas:
                e=o.evaluated_get(dg);w=e.matrix_world;P+=[w@Vector(c) for c in e.bound_box]
        P=np.array([p[:] for p in P]);return P.min(0),P.max(0)
    fs=np.linspace(L0,L1,6) if ANIM else [1];mn,mx=cajas(fs);tam=np.maximum(mx-mn,1e-6);an_=math.radians(abs(AZ));ancho=tam[0]*math.cos(an_)+tam[1]*math.sin(an_) if ANIM else math.hypot(tam[0],tam[1])
    GIRO=float(FI.get('giro',0 if ANIM else 20));k=min(1.85/tam[2],(1.45 if ANIM else 1.35 if abs(GIRO)<=40 else 1.2)/ancho)*float(FI.get('tamano',1));alto=tam[2]*k;PED=0 if ANIM or alto>1.35 else min(.42,.12+alto*.4,1.72-alto)
    pies.scale=(k,)*3;c=(mn+mx)/2;pies.location=(-c[0]*k,-c[1]*k,-mn[2]*k);eje.location.z=PED
    print('MODELO alto',round(float(alto),2),'pedestal',round(float(PED),2),'animado',ANIM)
    hechos=set()
    for o in mallas:
        if not o.data.materials:o.data.materials.append(None)
        for q in o.material_slots:
            mm=q.material
            if mm is None:
                n=N('liso');n.pbr(lin(COL.get('traje','#e9e2d4')),.55);q.material=mm=n.m
            if mm in hechos:continue
            hechos.add(mm);mm.use_nodes=True;t=mm.node_tree;bs=[b for b in t.nodes if b.type=='BSDF_PRINCIPLED']
            if not bs and not any(b.type=='OUTPUT_MATERIAL' for b in t.nodes):
                b=t.nodes.new('ShaderNodeBsdfPrincipled');b.inputs['Base Color'].default_value=lin(COL.get('traje','#e9e2d4'));t.links.new(b.outputs[0],t.nodes.new('ShaderNodeOutputMaterial').inputs[0]);bs=[b]
            y=t.nodes.new('ShaderNodeOutputAOV');y.aov_name='id';y.inputs['Value'].default_value=1
            if MODO=='capas':
                for b in bs:b.inputs['Metallic'].default_value=0;[t.links.remove(l) for l in list(b.inputs['Metallic'].links)]
            if MODO=='plasti':
                n=N.__new__(N);n.m=mm;n.t=t;h=n.n('ShaderNodeMath',operation='ADD');n.l(n.ruido(9/k,2),h.inputs[0]);n.l(n.ruido(55/k,3),h.inputs[1])
                for b in bs:
                    for nm,v in(('Metallic',0),('Roughness',.46),('Subsurface Weight',.15),('Coat Weight',.12)):
                        [t.links.remove(l) for l in list(b.inputs[nm].links)];b.inputs[nm].default_value=v
                    b.inputs['Subsurface Scale'].default_value=.05;n.l(n.bump(h.outputs[0],.5,.016),b.inputs['Normal'])
    if PED:
        # la base se mide donde el objeto se apoya: un asa o una correa no la agrandan
        dg=bpy.context.evaluated_depsgraph_get();B=[]
        for o in mallas:
            e=o.evaluated_get(dg);q=e.to_mesh();v=np.empty(len(q.vertices)*3,np.float32);q.vertices.foreach_get('co',v);w=np.array(e.matrix_world);v=v.reshape(-1,3)@w[:3,:3].T+w[:3,3];e.to_mesh_clear();B.append(v[v[:,2]<PED+alto*.06])
        B=np.concatenate(B);cb=(B.min(0)+B.max(0))/2;rb=float(np.hypot(*(B[:,:2]-cb[:2]).T).max())
        bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=min(.62,max(.2,rb+.03)),depth=PED,location=(float(cb[0]),float(cb[1]),PED/2));o=bpy.context.object;w=o.modifiers.new('b','BEVEL');w.width=.02;w.segments=4;n=N('pedestal');n.pbr(lin(COL.get('detalle','#efe4d0')),.5);n.aov('id',1.0);n.aov('parte',6.0);o.data.materials.append(n.m);o.parent=eje;o.location.z-=PED
        for q in o.data.polygons:q.use_smooth=len(q.vertices)==4
    FRENTE=0 if ANIM or 'angulo' in FI else AZ-4      # un objeto mira a la cámara: su frente se lee todo el video
    def poner(f):
        if ANIM:sc.frame_set(int(L0+f%max(1,L1-L0)))
        eje.rotation_euler.z=math.radians(GIRO*((f/max(1,TOTAL-1))-.5)+FRENTE)
# ---- el lugar
env=bpy.data.objects.new('Entorno',None);sc.collection.objects.link(env);env.parent=raiz
def obj(n,me,mat,par=env):
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    if mat:me.materials.clear();me.materials.append(mat)
    o.parent=par;return o
def altura(X,Y,plano=False):
    r=np.random.default_rng(3);Z=np.zeros_like(X)
    for i in range(260):
        cx,cy=r.uniform(-34,14),r.uniform(-24,20);R=min(3.2,.18*(1-r.random())**(-.75))
        if abs(cx)<R*1.9+.45 :continue
        d=np.hypot(X-cx,Y-cy)/R
        Z+=np.where(d<1,(d*d-1)*.30*R,0)+np.exp(-((d-1.02)/.20)**2)*.085*R
    for k,am in((.35,.10),(.9,.035),(2.3,.012),(6,.005)):
        for j in range(5):
            th=r.uniform(0,6.28);Z+=am*.5*np.sin((X*math.cos(th)+Y*math.sin(th))*k*r.uniform(.7,1.5)+r.uniform(0,6))
    cal=np.exp(-(X/.55)**2);Z*=(1-cal*.93)
    lej=np.clip((-X-14)/20,0,1);Z+=lej**1.6*3.6*(.6+.4*np.sin(Y*.22+1)*np.sin(Y*.09))
    return Z
def suelo(mat):
    xs=np.concatenate([-np.geomspace(.01,38,520)[::-1],np.linspace(0,4,150)]);ys=np.concatenate([np.linspace(-26,-6,220,endpoint=False),np.linspace(-6,10,560,endpoint=False),np.linspace(10,22,130)])
    X,Y=np.meshgrid(xs,ys,indexing='ij');Z=altura(X,Y);P=np.stack([X,Y,Z],-1).reshape(-1,3);a,b=X.shape
    I=np.arange(a*b).reshape(a,b);F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('suelo');me.from_pydata(P.tolist(),[],F.tolist());me.shade_smooth();return obj('suelo',me,mat)
def rocas(mat,n=170):
    import bmesh
    from mathutils import noise
    base=[]
    for k in range(6):
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
        for v in bm.verts:
            q=v.co*1.1+Vector((k*7,0,0));v.co*=1+.38*noise.noise(q)+.14*noise.noise(q*2.7)+.05*noise.noise(q*7);v.co.z*=.68
        me=bpy.data.meshes.new('r');bm.to_mesh(me);bm.free();me.shade_smooth();me.materials.append(mat);base.append(me)
    for i in range(n):
        x=rnd.uniform(-16,1.6);y=rnd.uniform(-14,13);r=min(.55,.03*(1-rnd.random())**(-.7))
        if abs(x)<.55+r*1.3 :continue
        if x>0:r=min(r,.09)
        o=bpy.data.objects.new('roca',rnd.choice(base));sc.collection.objects.link(o);o.parent=env;o.scale=(r,r*rnd.uniform(.7,1.2),r*rnd.uniform(.7,1.1));o.rotation_euler=(0,0,rnd.uniform(0,6))
        o.location=(x,y,float(altura(np.array([x]),np.array([y]))[0])+r*.12)
def modulo(loc,giro,esc=1):
    pre=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=LM);n=[o for o in bpy.data.objects if o not in pre];e=bpy.data.objects.new('LM',None);sc.collection.objects.link(e)
    for o in n:
        if o.parent is None:o.parent=e
        if o.type=='MESH':
            for s_ in o.material_slots:
                mm=s_.material
                if mm and mm.use_nodes and not mm.get('ok'):
                    mm['ok']=1;x=mm.node_tree.nodes.new('ShaderNodeOutputAOV');x.aov_name='id';x.inputs['Value'].default_value=.5
                    for bs in mm.node_tree.nodes:
                        if bs.type=='BSDF_PRINCIPLED':
                            bc=bs.inputs['Base Color'];
                            for l_ in list(bc.links):      # sin bandera
                                if l_.from_node.type=='TEX_IMAGE' and 'TEXTURE' in l_.from_node.image.name:mm.node_tree.links.remove(l_);bc.default_value=lin('#b98a35')
                            c=bc.default_value
                            if c[0]>c[2]*1.6:bs.inputs['Metallic'].default_value=.85;bs.inputs['Roughness'].default_value=.32
    e.parent=env;e.location=loc;e.rotation_euler=(0,0,giro);e.scale=(esc,)*3;return e
def tierra(loc,r):
    n=N('tierra');co=n.ruido(.16,8,.62);rp=n.n('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.5;rp.color_ramp.elements[0].color=lin('#0d2f66');rp.color_ramp.elements[1].position=.53;rp.color_ramp.elements[1].color=lin('#6d6a45');n.l(co,rp.inputs[0])
    nb=n.ruido(2.6,8,.68,'Generated');r2=n.n('ShaderNodeMapRange');n.l(nb,r2.inputs[0]);r2.inputs[1].default_value=.50;r2.inputs[2].default_value=.66
    n.pbr(n.mezcla(r2.outputs[0],rp.outputs[0],(1,1,1,1)),.7);n.aov('id',.25)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r,location=loc);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(n.m);o.parent=raiz;return o
def huellas(mat):
    W,H=96,200;yy,xx=np.mgrid[0:H,0:W];u=(xx/W-.5)*2;v=yy/H
    an=np.interp(v,[0,.12,.32,.5,.72,.9,1],[.55,.8,.72,.66,.92,.8,.45]);bor=np.clip((an-np.abs(u))*9,0,1)*np.clip(np.minimum(v,1-v)*22,0,1);bar=(np.sin(v*math.pi*2*10)>-.1)
    pr=[]
    for s in'LR':
        q=[]
        for f in range(1,81):
            pose(f-1);bpy.context.view_layer.update();h=ar.matrix_world@ar.pose.bones['Foot'+s].head;t=ar.matrix_world@ar.pose.bones['Foot'+s].tail;q.append((h.x,h.y,h.z,t.z,t.x))
        q=np.array(q)
        for f in range(1,len(q)):
            if q[f-1,1]<.0<=q[f,1] and q[f,2]<.24:pr.append((f+1,q[f,0]*.5+q[f,4]*.5,s))
    ciclo=CICLO
    ext=[]
    for s in'LR':
        f0,x0=[(f,x) for f,x,ss in pr if ss==s][0]
        for k in range(-5,TOTAL//39+2):ext.append((f0+k*ciclo,x0,s))
    hm=(bor*(.35+.65*bar))
    nx,ny=60,130;ix=(np.linspace(0,W-1,nx)).astype(int);iy=(np.linspace(0,H-1,ny)).astype(int);hh=hm[np.ix_(iy,ix)];bb=bor[np.ix_(iy,ix)]
    for f,x,s in ext:
        if f>TOTAL+8:continue
        y=-(f-1)/FPS*VEL-.09
        P=[];U=np.linspace(-.075,.075,nx);Vv=np.linspace(.185,-.165,ny)
        XX,YY=np.meshgrid(U,Vv);zz=np.clip(altura(XX+x,YY+y),-1,1)+.0125*0+(.013-.021*hh)+.0
        rim=np.clip(1-np.maximum(np.abs(XX)/.075,np.abs(YY-.01)/.175),0,1);zz=zz+np.where(bb<.02,-.013+.012*np.clip(rim*8,0,1)*0+ .004,0)
        P=np.stack([XX+x,YY+y,zz],-1).reshape(-1,3);I=np.arange(nx*ny).reshape(ny,nx);F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)[(bb[:-1,:-1]>.02).ravel()]
        me=bpy.data.meshes.new('h');me.from_pydata(P.tolist(),[],F.tolist());me.shade_smooth();o=obj('huella',me,mat)
        PISADAS.append((o,f-1))
# ---- luces y cámara
def sol(el,az,fu,col=(1,1,1),ang=.5):
    l=bpy.data.lights.new('sol','SUN');l.energy=fu;l.color=col;l.angle=math.radians(ang);o=bpy.data.objects.new('sol',l);sc.collection.objects.link(o)
    d=Vector((math.sin(math.radians(az))*math.cos(math.radians(el)),-math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))));o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.parent=raiz;return o
def area(loc,a,tam,fu,col=(1,1,1)):
    l=bpy.data.lights.new('area','AREA');l.energy=fu;l.size=tam;l.color=col;o=bpy.data.objects.new('area',l);sc.collection.objects.link(o);o.location=loc;o.visible_camera=False;o.rotation_euler=(Vector(loc)-Vector(a)).to_track_quat('Z','Y').to_euler();o.parent=raiz;return o
def mundo(col,fu=1):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=col;b.inputs[1].default_value=fu;return w
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam
def encuadre(az,el,dist,lente):
    cam.location=lugar(az,el,dist);cam.rotation_euler=mira_a(cam.location).to_euler();cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36;cam.data.lens=lente;cam.data.clip_end=500
sc.render.resolution_x,sc.render.resolution_y=A['tam'];sc.render.resolution_percentage=100;sc.render.use_persistent_data=True
def cycles(mu):
    sc.render.engine='CYCLES';pr=bpy.context.preferences.addons['cycles'].preferences;gpu=False
    for t in('METAL','OPTIX','CUDA','HIP','ONEAPI'):
        try:pr.compute_device_type=t
        except TypeError:continue
        pr.refresh_devices() if hasattr(pr,'refresh_devices') else pr.get_devices()
        q=[d for d in pr.devices if d.type==t]
        if q:
            for d in pr.devices:d.use=d.type==t
            gpu=True;break
    sc.cycles.device='GPU' if gpu else 'CPU';print('DIBUJA_CON','tarjeta de video '+t if gpu else 'procesador (más lento)')
    sc.cycles.samples=mu if gpu else 16;sc.cycles.use_adaptive_sampling=True;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=5
if MODO in('capas','luna'):
    n=N('reg');c=n.mezcla(n.ruido(1.3,8,.6),lin('#5e5a55'),lin('#8d8880'));h=n.n('ShaderNodeMath',operation='ADD');n.l(n.ruido(18,8,.65),h.inputs[0]);n.l(n.ruido(120,4,.6),h.inputs[1]);n.pbr(c,.96,bump=n.bump(h.outputs[0],.55,.035));n.aov('id',.1);reg=n.m
    n=N('roca');n.pbr(n.mezcla(n.ruido(3,6),lin('#5a5650'),lin('#94908a')),.95,bump=n.bump(n.ruido(7,8,.65),.6,.06));n.aov('id',.15);ro=n.m
    suelo(reg)
    if LUNAR:rocas(ro);modulo((-14.2,5.6,float(altura(np.array([-14.2]),np.array([5.6]))[0])-.1),.9,.72)
    hm=N('hue');hm.pbr(lin('#69645e'),.97,bump=hm.bump(hm.ruido(60,4),.3,.01));hm.aov('id',.12);
    if CAMINA:huellas(hm.m)
    encuadre(AZ,5,7.4,86)
    if LUNAR:
        ti=tierra((-150,2,37),7.5);C0=lugar(AZ0,5,7.4);R0=mira_a(C0);ti.location=C0+R0@Vector((-7.2,13.2,-85));ti.scale=(.36,)*3
if MODO=='capas':
    sol(38,100,3.2,ang=1.5);mundo((1,1,1,1),.0);sc.render.engine='BLENDER_EEVEE' if V5 else 'BLENDER_EEVEE_NEXT';sc.eevee.taa_render_samples=24;sc.render.film_transparent=True
    vl=sc.view_layers[0];vl.use_pass_z=vl.use_pass_normal=vl.use_pass_diffuse_color=vl.use_pass_diffuse_direct=True
    for nm in('id','parte'):x=vl.aovs.add();x.name=nm;x.type='VALUE'
    im=sc.render.image_settings
    try:im.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='16';im.exr_codec='ZIP';sc.view_settings.view_transform='Raw'
elif MODO=='luna':
    sol(27,118,5.2,(1,.97,.92),.53);w=mundo((.004,.004,.006,1),1);area((2,-9,3),(0,0,1),4,90,(.9,.95,1));cycles(36);sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25
    cam.data.dof.use_dof=True;cam.data.dof.focus_distance=7.4;cam.data.dof.aperture_fstop=3.2
elif MODO=='estudio':
    n=N('p');n.pbr((.93,.93,.94,1),.12,Specular_IOR_Level=.5);bpy.ops.mesh.primitive_plane_add(size=60);o=bpy.context.object;o.data.materials.append(n.m);o.parent=raiz
    mundo((1,1,1,1),.95);area((5,-4,5.5),(0,0,1),3,420);area((-3,-5,3),(0,0,1),2,120);area((-4,4,4),(0,0,1.2),2,260)
    # tarjetas negras: dan contorno al blanco y dibujo en el visor
    nb=N('negro');nb.pbr((.01,.01,.012,1),.9)
    for loc,rz,s_ in(((3.2,-7.5,1.4),.2,(1.1,3)),((-3.4,-3.5,1.5),1.2,(1.0,3)),((2.3,4.8,1.5),-.4,(1.2,3))):
        bpy.ops.mesh.primitive_plane_add(size=1,location=loc);o=bpy.context.object;o.scale=(s_[0],s_[1],1);o.rotation_euler=(math.pi/2,0,rz);o.data.materials.append(nb.m);o.parent=raiz;o.visible_camera=False;o.visible_shadow=False
    cycles(36);encuadre(AZ,5,7.4,82);sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-.12
elif MODO=='plasti':
    n=N('sp');h=n.n('ShaderNodeMath',operation='ADD');n.l(n.ruido(3,3),h.inputs[0]);n.l(n.ruido(26,3),h.inputs[1]);n.pbr(n.mezcla(n.ruido(1.2,2),lin('#8a6fd1'),lin('#a68be3')),.5,bump=n.bump(h.outputs[0],.5,.04),Subsurface_Weight=.1,Subsurface_Scale=.05);sp=n.m
    def clay(h_,b=.4,e=14):
        n=N('c');n.pbr(lin(h_),.48,bump=n.bump(n.ruido(e,3),b,.03),Subsurface_Weight=.15,Subsurface_Scale=.05,Coat_Weight=.1);return n.m
    R=9.0;bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=R,location=(0,0,-R));pl=bpy.context.object;bpy.ops.object.shade_smooth();pl.data.materials.append(sp);pl.parent=env;pl.location=(0,0,0)
    env.location=(0,0,-R+.01)
    crm=clay('#7657bd');roj=clay('#f4b73c');mb=[clay(c) for c in('#ff8a5c','#5fd0c5','#f6d04d')]
    me=pl.data;co=np.array([v.co for v in me.vertices]);dr=co/np.linalg.norm(co,axis=1)[:,None];r=np.random.default_rng(8);dz=np.zeros(len(co))
    for i in range(150):
        q=r.normal(size=3);q/=np.linalg.norm(q)
        rr=r.uniform(.12,.5)
        if abs(q[0])*R<rr*1.5+.35:continue
        dd=np.linalg.norm(dr-q,axis=1)*R/rr;dz+=np.where(dd<1,(dd*dd-1)*.28*rr,0)+np.exp(-((dd-1.05)/.2)**2)*.11*rr
    co=dr*(R+dz)[:,None];me.vertices.foreach_set('co',co.ravel());me.update()
    for i in range(120):
        q=Vector(r.normal(size=3)).normalized()
        if abs(q.x)*R<.5 or abs(q.x)*R>4:continue
        s_=r.uniform(.05,.2);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=s_);o=bpy.context.object;o.scale.z=.75;bpy.ops.object.shade_smooth();o.data.materials.append(crm if i%3 else mb[i%2]);o.parent=env;o.location=q*(R+s_*.3)
    encuadre(AZ,6,7.4,84);C0=lugar(AZ0,6,7.4);Rm=mira_a(C0);nf=N('fondo');nf.pbr(lin('#2b2c6b'),1,bump=nf.bump(nf.ruido(1.2,3),.35,.03),Specular_IOR_Level=0);fo=nf.m
    bpy.ops.mesh.primitive_plane_add(size=40);o=bpy.context.object;o.data.materials.append(fo);o.rotation_euler=Rm.to_euler();o.location=C0+Rm@Vector((0,0,-17));o.parent=raiz
    def cielo(x,y,z,r_,mat,anillo=False):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=r_,location=C0+Rm@Vector((x,y,z)));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(mat);o.scale=(1,1,.94);o.parent=raiz
        if anillo:
            bpy.ops.mesh.primitive_torus_add(major_radius=r_*1.6,minor_radius=r_*.13,location=o.location,rotation=(1.1,.5,.3));bpy.context.object.scale.z=.5;bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(roj);bpy.context.object.parent=raiz
    cielo(-.75,2.2,-13,.40,mb[0],True);cielo(1.2,1.5,-14,.24,mb[1])
    for i in range(34):cielo(r.uniform(-1.9,1.9),r.uniform(-.2,3.3),-15.5,r.uniform(.025,.06),roj)
    area((3.5,-5.5,5.5),(0,0,1),2.2,520,(1,.93,.82));area((-5,-1,3),(0,0,1),3,150,(.6,.7,1));area((-1,5,4),(0,0,1.2),1.5,260,(1,.6,.75));mundo((.12,.11,.2,1),1);cycles(40);sc.view_settings.view_transform='Standard'
# ---- dibujar
ESFERA=MODO=='plasti'
def mover(f):
    poner(f)
    if ESFERA:env.rotation_euler.x=-(f/FPS*VEL)/9.0
    elif MODO in('capas','luna'):env.location.y=f/FPS*VEL
os.makedirs(OUT,exist_ok=True)
if MODO!='capas':sc.render.image_settings.file_format='PNG'
# dónde quedó el sujeto en el cuadro, para que rótulos y cotas lo señalen
from bpy_extras.object_utils import world_to_camera_view as wc
mover(0);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();P=[]
for o in ([m] if CAMINA else mallas+[x for x in bpy.data.objects if x.name.startswith('Cylinder')]):
    e=o.evaluated_get(dg);q=e.to_mesh();v=np.empty(len(q.vertices)*3,np.float32);q.vertices.foreach_get('co',v);v=v.reshape(-1,3)[::max(1,len(v)//9000)];w=np.array(e.matrix_world);v=v@w[:3,:3].T+w[:3,3];e.to_mesh_clear();P.append(v)
P=np.concatenate(P);q=np.array([wc(sc,cam,Vector(v))[:2] for v in P[::max(1,len(P)//4000)]]);X=(1-q[:,0] if CAMINA else q[:,0])*720;Y=(1-q[:,1])*1280
pt=lambda a,b:[float(X[i]) for i in[np.argmax(a*X+b*Y)]]+[float(Y[np.argmax(a*X+b*Y)])]
json.dump({'az':AZ,'el':5,'espejo':CAMINA,'propio':not CAMINA,'caja':[float(X.min()),float(Y.min()),float(X.max()),float(Y.max())],'izq':pt(-1,-.8),'der':pt(1,-.8)},open(os.path.join(OUT,'encuadre.json'),'w'))
if A.get('guardar'):bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=A['guardar']);print('ESCENA_GUARDADA');sys.exit(0)
t0=time.time();n=0;ext='exr' if MODO=='capas' else 'png'
for f in LISTA:
    fp=os.path.join(OUT,f'{f:05d}.{ext}');tm=os.path.join(OUT,f'tmp_{f:05d}.{ext}')
    if os.path.exists(fp):continue
    if A.get('segundos') and n and time.time()-t0>A['segundos']:print('SE_ACABO_EL_TIEMPO');break
    esp=time.time()
    while MODO=='capas' and sum(x.endswith('.exr') for x in os.listdir(OUT))>14 and time.time()-esp<180:time.sleep(.2)      # que no se llene el disco
    mover(f);sc.render.filepath=tm;t=time.time();bpy.ops.render.render(write_still=True);os.replace(tm,fp);n+=1;print('CUADRO',MODO,f,round(time.time()-t,2),flush=True)
print('CUADROS',n)
