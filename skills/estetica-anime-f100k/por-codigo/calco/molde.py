# Plano de la mano, v3: cuerpo proporcionado, pelo con volumen, camiseta con tela simulada, cara proyectada sobre la cabeza y pase de luz.
import bpy,bmesh,sys,math,json,os
from mathutils import Vector,Matrix,Quaternion,noise
from mathutils.bvhtree import BVHTree
a=sys.argv[sys.argv.index('--')+1:];OUT=os.path.abspath(a[0]);SOLO=[int(v) for v in a[1].split(',')] if len(a)>1 else None;os.makedirs(OUT,exist_ok=True)
sc=bpy.context.scene;D=bpy.data;rig=D.objects['HG_Rig'];body=D.objects['HG_Body'];up=bpy.context.view_layer.update
for o in list(D.objects):
    if o.name not in('HG_Rig','HG_Body'):D.objects.remove(o)
for m in list(body.modifiers):
    if m.type=='PARTICLE_SYSTEM':body.modifiers.remove(m)
P=rig.pose.bones
for pb in P:
    for c in list(pb.constraints):pb.constraints.remove(c)
    pb.rotation_mode='QUATERNION'
if rig.animation_data:rig.animation_data_clear()
base=[Vector(p.co) for p in body.data.shape_keys.key_blocks['Basis'].data]
body.shape_key_clear()
sg=lambda e0,e1,v:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-e0)/(e1-e0))))
def talla(c): # hombros un poco más angostos, cintura marcada
    x,y,z=c;s=1-.09*sg(1.22,1.36,z)*(1-sg(1.47,1.52,z))-.13*sg(.98,1.1,z)*(1-sg(1.16,1.3,z));L=.15;ax=abs(x)
    nx=ax*s if ax<L else ax-L*(1-s);return Vector((math.copysign(nx,x),y*(1-.08*sg(.98,1.1,z)*(1-sg(1.2,1.32,z))),z))
for v,c in zip(body.data.vertices,base):v.co=talla(c)
Z={'piel':(1,0,0),'camisa':(0,1,0),'pantalon':(0,0,1),'pelo':(0,1,1)}
def mat(n):
    m=D.materials.new('Z_'+n);m.diffuse_color=(*Z[n],1);return m
M={n:mat(n) for n in Z}
def peso(g):
    i=body.vertex_groups[g].index;return {v.index for v in body.data.vertices if any(q.group==i and q.weight>.5 for q in v.groups)}
G={g:peso(g) for g in('mask_torso','mask_arms_short','mask_lower_long')}
cad={v.index for v in body.data.vertices if abs(v.co.x)<.22 and .86<v.co.z<1.2}
G['mask_lower_long']|={i for i in cad if body.data.vertices[i].co.z<1.09}
G['mask_torso']={i for i in G['mask_torso']|cad if body.data.vertices[i].co.z>1.0}
def prenda(nombre,vs,inflar,suave):
    o=body.copy();o.data=body.data.copy();o.name=nombre;sc.collection.objects.link(o);b=bmesh.new();b.from_mesh(o.data)
    b.verts.ensure_lookup_table();bmesh.ops.delete(b,geom=[v for v in b.verts if v.index not in vs],context='VERTS')
    for _ in range(suave):bmesh.ops.smooth_vert(b,verts=[v for v in b.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    if nombre=='camisa':   # dobladillo parejo
        for v in b.verts:
            if v.is_boundary and v.co.z<1.08 and abs(v.co.x)<.24:v.co.z=1.0
    b.normal_update();n=[v.normal.copy() for v in b.verts]
    for v,q in zip(b.verts,n):v.co+=q*inflar
    b.to_mesh(o.data);b.free();o.data.materials.clear();o.data.materials.append(M[nombre])
    for p in o.data.polygons:p.material_index=0;p.use_smooth=True
    return o
cam_=prenda('camisa',G['mask_torso']|G['mask_arms_short'],.021,7);pan=prenda('pantalon',G['mask_lower_long'],.008,6)
# piel tapada
tap=G['mask_torso']|G['mask_arms_short']|G['mask_lower_long'];ad={}
for e in body.data.edges:p,q=e.vertices;ad.setdefault(p,[]).append(q);ad.setdefault(q,[]).append(p)
for _ in range(2):tap={v for v in tap if all(w in tap for w in ad.get(v,[]))}
g=body.vertex_groups.new(name='tapado');g.add(list(tap),1,'REPLACE')
body.data.materials.clear();body.data.materials.append(M['piel'])
for p in body.data.polygons:p.material_index=0;p.use_smooth=True
# ---- cara: cuadrícula de la hoja → superficie de la cabeza (en reposo, de frente)
eL=rig.data.bones['eyeball.L'].head_local;eR=rig.data.bones['eyeball.R'].head_local;cz=(eL.z+eR.z)/2;dx=abs(eL.x);ey=eL.y
vs=[v.co.copy() for v in body.data.vertices]
frente=[c for c in vs if abs(c.x)<.008 and cz-.16<c.z<cz-.06 and c.y<ey+.03]
ym=min(c.y for c in frente);zm=min(c.z for c in frente if c.y<ym+.022)
sx=2*dx/335;sy=(cz-zm)/(1275-692);print('CARA cz',cz,'dx',dx,'menton',zm,'sx',sx,'sy',sy)
GX=list(range(170,980,18));GY=list(range(230,1330,18))
tr=BVHTree.FromPolygons(vs,[tuple(p.vertices) for p in body.data.polygons]);LAT=[]
def bari(q,t):
    from mathutils.interpolate import poly_3d_calc
    return poly_3d_calc([vs[i] for i in t],q)
for Y in GY:
    for X in GX:
        x=(X-570)*sx;z=cz-(Y-692)*sy;h=None;k=1.0
        while h is None and k>.3:
            r=tr.ray_cast(Vector((x*k,ym-.3,max(z,zm+.004) if Y>1275 else z)),Vector((0,1,0)),.6);h=r if r[0] and r[0].y<ey+.12 else None;k-=.03
        if h is None:LAT.append(None);continue
        t=tuple(body.data.polygons[h[2]].vertices);LAT.append([t,bari(h[0],t),x-h[0].x,h[0].y,0.0])
# la cuenca del ojo hunde la rejilla: se alisa la profundidad para que el iris no se deforme
nx=len(GX);ys=[q and q[3] for q in LAT]
for _ in range(5):
    y2=list(ys)
    for i,v in enumerate(ys):
        if v is None:continue
        w=[ys[j] for j in(i-1,i+1,i-nx,i+nx) if 0<=j<len(ys) and ys[j] is not None and abs(j%nx-i%nx)<2];y2[i]=(v+sum(w)/len(w))/2 if w else v
    ys=y2
for q,v in zip(LAT,ys):
    if q:
        Y=GY[LAT.index(q)//nx];q[4]=(v-q[3])*(1 if Y<790 else .25)
# boca abierta: baja labio, mentón y mandíbula; los costados casi nada
body.shape_key_add(name='Basis');ka=body.shape_key_add(name='abre',from_mix=False)
for i,c in enumerate(vs):
    Y=692+(cz-c.z)/sy
    if 1040<Y<1420 and abs(c.x)<.09 and c.y<ey+.10:
        w=min(1,max(0,(Y-1048)/104))*(1-sg(ey+.0,ey+.10,c.y))*(1-sg(1290,1420,Y));ka.data[i].co=c+Vector((0,.012*w,-150*sy*.8*w))
# ---- pelo: casco con raya al medio y cortina larga, con espesor
yc=ey+.085;ztop=max(c.z for c in vs)
def radio(th,z):
    d=Vector((math.sin(th),-math.cos(th),0));o=Vector((0,yc,z))+d*.4;r=tr.ray_cast(o,-d,.4);return .4-r[3] if r[0] else None
NT,NH=56,40;b=bmesh.new();rej=[]
LARGO=.33
for h in range(NH+1):
    u=h/NH;fila=[]
    if u<.4:
        f=u/.4;ph=f*math.pi/2;z=cz+(ztop-cz)*math.cos(ph)*.985
    else:z=cz-(u-.4)/.6*LARGO
    ab=math.radians(.5+42*sg(.08,.36,u)-6*sg(.5,.95,u))
    for t in range(NT+1):
        th=ab+(2*math.pi-2*ab)*t/NT
        if u<.4:r=radio(th,z);r=(r or .02)+.017*sg(0,.12,u)+.004
        else:
            r0=(radio(th,cz) or .08)+.024;fr=math.cos(th);r=r0*(1+.10*sg(.4,1,u))+(.03*sg(.55,.9,u) if fr>0 else .012*sg(.6,1,u))
        d=Vector((math.sin(th),-math.cos(th),0));onda=.0045*math.sin(th*9+u*3)*sg(.35,.8,u);punta=(.05*abs(math.sin(th*6.5))+.03*noise.noise(Vector((th*3,0,0)))) if h==NH else 0
        fila.append(b.verts.new(Vector((0,yc,z-punta))+d*(r+onda)+Vector((0,0,.012 if u<.3 else .012*(1-sg(.3,.5,u))))))
    rej.append(fila)
for h in range(NH):
    for t in range(NT):b.faces.new((rej[h][t],rej[h+1][t],rej[h+1][t+1],rej[h][t+1]))
me=D.meshes.new('pelo');b.to_mesh(me);b.free();pelo=D.objects.new('pelo',me);sc.collection.objects.link(pelo);me.materials.append(M['pelo'])
for p in me.polygons:p.use_smooth=True
pelo0=[v.co.copy() for v in me.vertices];HB=rig.data.bones['head'].matrix_local.copy()
so=pelo.modifiers.new('g','SOLIDIFY');so.thickness=.006;so.offset=-1
# ---- pose
def apunta(h,d,giro=None):
    up();b=P[h];y=(b.matrix.to_3x3()@Vector((0,1,0))).normalized();m=b.matrix.copy();t=m.translation.copy();r=y.rotation_difference(Vector(d).normalized()).to_matrix()@m.to_3x3()
    if giro:r=r@Matrix.Rotation(giro,3,'Y')
    n=r.to_4x4();n.translation=t;b.matrix=n;up()
def dobla(h,g,eje='X'):P[h].rotation_quaternion=P[h].rotation_quaternion@Quaternion({'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[eje],math.radians(g));up()
def dedos(l,g,pul,abre=0):
    for i,f in enumerate(('index','middle','ring','pinky')):
        for j in(1,2,3):dobla(f'f_{f}.0{j}.{l}',g[i]*(1 if j<3 else .7))
        dobla(f'f_{f}.01.{l}',abre*(1.5-i),'Z')
    for j in(1,2,3):dobla(f'thumb.0{j}.{l}',pul*(.4 if j==1 else 1))
mez=lambda u,v,k:[p+(q-p)*k for p,q in zip(u,v)]
def pose(k):
    for b in P:b.matrix_basis=Matrix()
    up();q=max(0,k);c=min(1,q)
    dobla('spine',-3*c,'Z');dobla('spine.001',-4+16*k);dobla('spine.002',-3+9*k);dobla('spine.003',10-4*q,'Y');dobla('spine.003',4*c)
    dobla('neck',4+2*q);dobla('head',-2-10*q);dobla('head',-14+20*q,'Y');dobla('head',5-12*q,'Z')
    P['head'].scale=(1.13,)*3;P['head'].location=(0,-.012,0)
    dobla('shoulder.R',-4*q,'Z')
    apunta('upper_arm.R',mez((-.42,.12,-.9),(-.24,-.95,-.10),k));apunta('forearm.R',mez((-.05,-.55,.83),(.08,-1,-.14),k));apunta('hand.R',mez((.12,-.35,.95),(-.05,-.14,1),k))
    dedos('R',mez((62,66,68,70),(6,4,8,14),c),mez([34],[-6],c)[0],mez([0],[-11],c)[0])
    apunta('upper_arm.L',mez((.30,.18,-.93),(.72,.55,-.52),k));apunta('forearm.L',mez((-.12,-.72,.42),(.62,-.10,.70),k));dedos('L',(58,62,64,66),32)
    apunta('thigh.L',(.16,-.1,-.98));apunta('thigh.R',(-.2,.1,-.97))
K=[0,.0,-.05,-.1,-.13,.22,.78,1.1,1.05,1.0,1.0,1.015,1.0,.99,1.0,1.01,1.0]
FR=lambda n:66+n*5
def clava(f):
    for b in P:
        b.keyframe_insert('rotation_quaternion',frame=f);b.keyframe_insert('location',frame=f);b.keyframe_insert('scale',frame=f)
for b in P:b.matrix_basis=Matrix()
clava(1);pose(0);clava(34)
for n,k in enumerate(K):pose(k);clava(FR(n))
ka.value=0;ka.keyframe_insert('value',frame=FR(4))
ka.value=1;ka.keyframe_insert('value',frame=FR(5))
# ---- tela: camiseta algo más grande que el cuerpo → pliegues de verdad
col=body.modifiers.new('choque','COLLISION');body.collision.thickness_outer=.004;body.collision.cloth_friction=12
mm=body.modifiers.new('tapa','MASK');mm.vertex_group='tapado';mm.invert_vertex_group=True;mm.show_viewport=mm.show_render=True
pan.modifiers.new('c','COLLISION');pan.collision.thickness_outer=.003
w=cam_.vertex_groups.new(name='fijo')
for v in cam_.data.vertices:
    z,x=v.co.z,abs(v.co.x);w.add([v.index],max(sg(1.405,1.44,z)*(1-sg(.13,.17,x)),0),'REPLACE')
su=cam_.modifiers.new('s','SUBSURF');su.levels=su.render_levels=1
cl=cam_.modifiers.new('tela','CLOTH');s=cl.settings;s.quality=7;s.mass=.22;s.tension_stiffness=s.compression_stiffness=18;s.shear_stiffness=8;s.bending_stiffness=.35;s.vertex_group_mass='fijo';s.shrink_min=-.13;s.air_damping=2
cl.collision_settings.collision_quality=3;cl.collision_settings.distance_min=.004;cl.collision_settings.use_self_collision=False
cl.point_cache.frame_start=1;cl.point_cache.frame_end=FR(len(K));sc.frame_start=1;sc.frame_end=FR(len(K))
s2=cam_.modifiers.new('s2','SMOOTH');s2.iterations=3
# ---- cámara: lente normal en reposo, se abre y se acerca con el golpe
cam=D.objects.new('cam',D.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.clip_start=.01;cam.rotation_mode='QUATERNION'
def camara(k):
    c=max(0,min(1.05,k));pos=Vector(mez((-.10,-1.62,1.30),(-.08,-.98,1.27),c));obj=Vector(mez((-.02,0,1.40),(-.07,-.1,1.49),c))
    cam.location=pos;cam.rotation_quaternion=(obj-pos).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(-8*c));cam.data.lens=34-14.5*c
sol=D.objects.new('sol',D.lights.new('sol','SUN'));sc.collection.objects.link(sol);sol.data.energy=math.pi;sol.data.angle=0;sol.rotation_mode='QUATERNION'
if not sc.world:sc.world=D.worlds.new('w')
sc.world.use_nodes=True
for n in sc.world.node_tree.nodes:
    if n.type=='BACKGROUND':n.inputs[1].default_value=0
bl=D.materials.new('blanco');bl.use_nodes=True;nt=bl.node_tree;nt.nodes.clear();o_=nt.nodes.new('ShaderNodeOutputMaterial');d_=nt.nodes.new('ShaderNodeBsdfDiffuse');d_.inputs[0].default_value=(1,1,1,1);nt.links.new(d_.outputs[0],o_.inputs[0])
r=sc.render;r.resolution_x,r.resolution_y,r.resolution_percentage=1920,1080,100;r.film_transparent=True;sc.view_settings.view_transform='Raw'
f=r.image_settings
if hasattr(f,'media_type'):f.media_type='MULTI_LAYER_IMAGE'
f.file_format='OPEN_EXR_MULTILAYER';f.color_depth='32';VL=bpy.context.view_layer;VL.use_pass_z=True
sh=sc.display.shading;sh.light='FLAT';sh.color_type='MATERIAL';sh.show_cavity=sh.show_object_outline=sh.show_shadows=False;sc.display.render_aa='OFF'
from bpy_extras.object_utils import world_to_camera_view as wc
info={};ult=max(SOLO) if SOLO else len(K)-1
def pt(c):q=wc(sc,cam,c);return[round(q.x*1920,1),round((1-q.y)*1080,1)]
for fr in range(1,FR(ult)+1):
    sc.frame_set(fr);n=(fr-66)//5
    if fr<66 or (fr-66)%5 or (SOLO and n not in SOLO):continue
    k=K[n];camara(k);H=P['head'].matrix@HB.inverted();c=max(0,min(1.1,k))
    # el pelo sigue a la cabeza; las puntas se quedan atrás en el golpe y no atraviesan el pecho
    for v,q in zip(pelo.data.vertices,pelo0):
        w_=sg(cz-.04,cz-LARGO,q.z);p=H@q;rec=p+Vector((.10*c*w_*(1+.2*math.sin(n*1.3)),(.02+.06*c)*w_*(1 if q.y>yc else -.35),(.05*c)*w_*w_))
        v.co=rec
    pelo.data.update();cq=cam.matrix_world.to_quaternion();up();cq=cam.matrix_world.to_quaternion()
    sol.rotation_quaternion=(cq@Vector((-.60,-.58,-.56))).to_track_quat('-Z','Y');up()
    ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get())
    # la máscara cambia los índices: se apaga para leer la cara
    mm.show_viewport=False;up();dm=body.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;vv=dm.vertices
    lat=[None if q is None else pt(sum((vv[i].co*u for i,u in zip(q[0],q[1])),Vector())+(P['head'].matrix.to_3x3()@HB.to_3x3().inverted()@Vector((q[2],q[4],0)))) for q in LAT]
    pts={h+e:pt(getattr(P[h],a_)) for h in('head','neck','hand.R','hand.L','spine.003','spine.001','upper_arm.R','upper_arm.L','forearm.R','forearm.L')+tuple(f'{x}.0{j}.R' for x in('f_index','f_middle','f_ring','f_pinky','thumb') for j in(1,2,3)) for e,a_ in(('_a','head'),('_b','tail'))}
    mm.show_viewport=True;up()
    info[n]={**pts,'lat':lat,'gx':[GX[0],18,len(GX)],'gy':[GY[0],18,len(GY)]}
    r.engine='BLENDER_WORKBENCH';VL.material_override=None;r.filepath=f'{OUT}/{n:03d}.exr';bpy.ops.render.render(write_still=True)
    r.engine='BLENDER_EEVEE';sc.eevee.taa_render_samples=8;VL.material_override=bl;r.filepath=f'{OUT}/luz_{n:03d}.exr';bpy.ops.render.render(write_still=True);VL.material_override=None
json.dump(info,open(OUT+'/puntos.json','w'))
