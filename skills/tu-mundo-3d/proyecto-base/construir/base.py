# Piezas comunes: materiales, mallas y exportación. No hace falta tocar este archivo.
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, noise
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MODELOS = os.environ.get("MUNDO_MODELOS") or os.path.join(RAIZ, "modelos", "mi-mundo"); os.makedirs(MODELOS, exist_ok=True)
def limpia(): bpy.ops.wm.read_factory_settings(use_empty=True); _mats.clear()
_mats = {}
def hexa(c):
    if not isinstance(c, str): return tuple(c)
    c = c.lstrip("#"); return tuple(int(c[i:i+2], 16)/255 for i in (0, 2, 4))
def lin(c): return tuple(max(0, k)**2.2 for k in hexa(c))
def tono(c, k): return tuple(min(1, max(0, x*k)) for x in hexa(c))
def mezcla(a, b, t): a, b = hexa(a), hexa(b); return tuple(x+(y-x)*t for x, y in zip(a, b))
def mat(n, c, r=.8, luz=0, vc=False, metal=0):
    if n in _mats: return _mats[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin(c), 1); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = metal
    if luz: b.inputs["Emission Color"].default_value = (*lin(c), 1); b.inputs["Emission Strength"].default_value = luz
    if vc:
        a = m.node_tree.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; m.node_tree.links.new(a.outputs["Color"], b.inputs["Base Color"])
    _mats[n] = m; return m
def vacio(n, loc=(0,0,0), padre=None):
    o = bpy.data.objects.new(n, None); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = padre; return o
def _nuevo(n, crear):   # crea mallas sin operadores: mucho más rápido en lugares con cientos de piezas
    me = bpy.data.meshes.new(n); b = bmesh.new(); crear(b); b.to_mesh(me); b.free(); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); return o
def malla(n, vs, fs, m, cols=None, suave=True, padre=None, loc=(0,0,0)):
    me = bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(m); me.validate()
    if cols:
        ca = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        for i, c in enumerate(cols): ca.data[i].color = (*lin(c), 1)
    for p in me.polygons: p.use_smooth = suave
    o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); o.parent = padre; o.location = loc; return o
def rejilla(n, x0, x1, y0, y1, nx, ny, h, color, m):
    vs, cs = [], []
    for j in range(ny+1):
        for i in range(nx+1):
            x = x0+(x1-x0)*i/nx; y = y0+(y1-y0)*j/ny; z = h(x, y); vs.append((x, y, z)); cs.append(color(x, y, z))
    return malla(n, vs, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], m, cs)
def caja(n, s, loc, m, bis=.02, padre=None, rot=(0,0,0)):
    o = _nuevo(n, lambda b: bmesh.ops.create_cube(b, size=1)); o.data.transform(Matrix.Diagonal((*s, 1)))
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m); o.parent = padre
    bis = min(bis, min(s)*.45)
    if bis > 0:
        b = o.modifiers.new("b", "BEVEL"); b.width = bis; b.segments = 3
        for p in o.data.polygons: p.use_smooth = True
        w = o.modifiers.new("n", "WEIGHTED_NORMAL"); w.keep_sharp = False
    return o
def cil(n, r, h, loc, m, padre=None, r2=None, rot=(0,0,0), v=28, bis=0):
    o = _nuevo(n, lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else r2, depth=h))
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m); o.parent = padre
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4 or v > 8 and len(p.vertices) == 3
    if bis: b = o.modifiers.new("b", "BEVEL"); b.width = bis; b.segments = 3; b.limit_method = "ANGLE"
    else: o.modifiers.new("e", "EDGE_SPLIT").split_angle = .9
    return o
def bola(n, r, loc, m, padre=None, esc=(1,1,1), sub=4, rot=(0,0,0)):
    o = _nuevo(n, lambda b: bmesh.ops.create_icosphere(b, subdivisions=sub, radius=r)); o.data.transform(Matrix.Diagonal((*esc, 1)))
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m); o.parent = padre
    for p in o.data.polygons: p.use_smooth = True
    return o
def tubo(n, pts, r, m, padre=None, r2=None, lados=12, loc=(0,0,0)):
    P = [Vector(p) for p in pts]; vs, fs = [], []; N = len(P)
    ref = Vector((0, 1, 0)) if abs((P[-1]-P[0]).normalized().y) < .9 else Vector((1, 0, 0))
    for i, p in enumerate(P):
        d = (P[min(i+1, N-1)]-P[max(i-1, 0)]).normalized(); a = d.cross(ref).normalized(); b = d.cross(a); rr = r if r2 is None else r+(r2-r)*i/(N-1)
        vs += [p+(a*math.cos(k*math.tau/lados)+b*math.sin(k*math.tau/lados))*rr for k in range(lados)]
    for i in range(N-1): fs += [(i*lados+k, i*lados+(k+1)%lados, (i+1)*lados+(k+1)%lados, (i+1)*lados+k) for k in range(lados)]
    for i, s in ((0, -1), (N-1, 1)):  # puntas redondas
        d = (P[min(i+1, N-1)]-P[max(i-1, 0)]).normalized()*s; rr = r if r2 is None or i == 0 else r2; ant = i*lados
        for q in (.5, .85):
            n0 = len(vs); c = P[i]+d*rr*q; esc = math.sqrt(1-q*q); vs += [c+(vs[i*lados+k]-P[i])*esc for k in range(lados)]
            fs += [(ant+k, ant+(k+1)%lados, n0+(k+1)%lados, n0+k) if s > 0 else (ant+(k+1)%lados, ant+k, n0+k, n0+(k+1)%lados) for k in range(lados)]; ant = n0
        vs.append(P[i]+d*rr); t = len(vs)-1; fs += [(ant+k, ant+(k+1)%lados, t) if s > 0 else (ant+(k+1)%lados, ant+k, t) for k in range(lados)]
    o = malla(n, vs, fs, m, padre=padre, loc=loc); arregla(o); return o
def arregla(o):
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
def texto(n, t, alto, loc, m, padre=None, ancho=None, fondo=.015):
    cu = bpy.data.curves.new(n, "FONT"); cu.body = t; cu.size = alto; cu.extrude = fondo; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    o = bpy.data.objects.new(n, cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    k = min(1, ancho/o.dimensions.x) if ancho and o.dimensions.x > 0 else 1
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); me.materials.clear(); me.materials.append(m)
    o.location = loc; o.rotation_euler = (math.pi/2, 0, 0); o.scale = (k, k, k); o.parent = padre; return o
def fbm(x, y, o=5, s=1.0, z=0.0): return noise.fractal(Vector((x*s, y*s, z)), 0.9, 2.1, o)
def sm(a, b, x): t = max(0, min(1, (x-a)/(b-a))); return t*t*(3-2*t)
def exporta(n): bpy.ops.export_scene.gltf(filepath=os.path.join(MODELOS, n), export_format="GLB", export_apply=True, export_yup=True, export_vertex_color="MATERIAL")
