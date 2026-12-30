# Piezas comunes de los estilos: tinta, tonos planos, mallas, cielo y cámara. No hace falta tocar este archivo.
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Euler

TAU = math.tau
_mats = {}

def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True); _mats.clear()

def hexa(c):
    if not isinstance(c, str): return tuple(c)[:3]
    c = c.lstrip('#'); return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
def lin(c):   # del color que ves en pantalla al que usa Blender
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in hexa(c))
def mezcla(a, b, t): a, b = hexa(a), hexa(b); return tuple(x + (y - x) * t for x, y in zip(a, b))
def rgba(c, a=1): return (*lin(c), a)
def suave(a, b, x):
    x = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= b); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def interp(tabla, x):   # tabla [(x, y), …] con curva suave
    if x <= tabla[0][0]: return tabla[0][1]
    for (x0, y0), (x1, y1) in zip(tabla, tabla[1:]):
        if x <= x1:
            i = tabla.index((x0, y0)); n = len(tabla); pen = lambda k: (tabla[min(n - 1, k + 1)][1] - tabla[max(0, k - 1)][1]) / (tabla[min(n - 1, k + 1)][0] - tabla[max(0, k - 1)][0])
            h = x1 - x0; t = (x - x0) / h; m0, m1 = pen(i) * h, pen(i + 1) * h; d = y1 - y0
            m0 = max(min(m0, 3 * abs(d)), -3 * abs(d)); m1 = max(min(m1, 3 * abs(d)), -3 * abs(d))
            return (2*t**3 - 3*t*t + 1) * y0 + (t**3 - 2*t*t + t) * m0 + (3*t*t - 2*t**3) * y1 + (t**3 - t*t) * m1
    return tabla[-1][1]
def curva_suave(pts, radios, sub=4):   # redondea un tubo de pocos puntos
    P = [Vector(p) for p in pts]; R = [Vector(r if isinstance(r, (tuple, list)) else (r, r)) for r in radios]; n = len(P); op, orr = [], []
    cr = lambda a, b, c, d, t: ((2*b) + (c - a)*t + (2*a - 5*b + 4*c - d)*t*t + (3*b - a - 3*c + d)*t**3) * .5
    for i in range(n - 1):
        for k in range(sub):
            t = k / sub; q = [max(0, i - 1), i, i + 1, min(n - 1, i + 2)]; op.append(cr(*[P[j] for j in q], t)); v = cr(*[R[j] for j in q], t); orr.append((max(.0008, v.x), max(.0008, v.y)))
    return op + [P[-1]], orr + [tuple(R[-1])]

# ── Escena ──────────────────────────────────────────────
def escena(ancho=1080, alto=1920, muestras=16, fondo='#000000', vista='Standard'):
    s = bpy.context.scene
    ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
    s.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE_NEXT' not in ids else 'BLENDER_EEVEE_NEXT'
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = ancho, alto, 100
    s.eevee.taa_render_samples = muestras
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGB'
    s.view_settings.view_transform = vista; s.view_settings.look = 'None'
    s.render.film_transparent = False; s.render.use_persistent_data = True
    w = bpy.data.worlds.new('Mundo'); s.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = rgba(fondo)
    return s

def camara(lente=50):
    c = bpy.data.cameras.new('Camara'); o = bpy.data.objects.new('Camara', c)
    bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; c.lens = lente; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36
    c.clip_end = 5000; c.clip_start = .01; return o
def mirar(o, desde, a, giro=0):
    d = Vector(desde); o.location = d; q = (Vector(a) - d).to_track_quat('-Z', 'Y')
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q @ Euler((0, 0, giro)).to_quaternion()
def enfoque(cam, dist, f=2.8):
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = dist; cam.data.dof.aperture_fstop = f
def luz(tipo, loc, a, color, fuerza, tam=1.0, angulo=60):
    l = bpy.data.lights.new('Luz', tipo); o = bpy.data.objects.new('Luz', l); bpy.context.scene.collection.objects.link(o)
    l.color = lin(color); l.energy = fuerza
    if tipo == 'AREA': l.size = tam
    elif tipo == 'SPOT': l.spot_size = math.radians(angulo); l.spot_blend = .8; l.shadow_soft_size = tam
    elif tipo == 'SUN': l.angle = tam * .1
    else: l.shadow_soft_size = tam
    mirar(o, loc, a); return o

# ── Materiales ──────────────────────────────────────────
class Nodos:
    def __init__(s, nombre):
        s.m = bpy.data.materials.new(nombre); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
        s.sal = s.n('ShaderNodeOutputMaterial')
    def n(s, tipo, **kw):
        x = s.t.nodes.new(tipo)
        for k, v in kw.items(): setattr(x, k, v)
        return x
    def une(s, a, b): s.t.links.new(a, b)
    def mate(s, op, a, b=None, c=None, limitar=False):
        x = s.n('ShaderNodeMath', operation=op, use_clamp=limitar)
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: s.une(v, x.inputs[i])
        return x.outputs[0]
    def mix(s, f, a, b, modo='MIX'):
        x = s.n('ShaderNodeMix', data_type='RGBA', blend_type=modo)
        ent = [i for i in x.inputs if i.enabled]
        for i, v in zip(ent, (f, a, b)):
            if isinstance(v, (int, float)): i.default_value = v
            elif isinstance(v, (str, tuple)): i.default_value = rgba(v)
            else: s.une(v, i)
        return next(o for o in x.outputs if o.enabled)
    def rampa(s, f, puntos, modo='CONSTANT'):
        r = s.n('ShaderNodeValToRGB'); r.color_ramp.interpolation = modo; e = r.color_ramp.elements
        while len(e) > 1: e.remove(e[-1])
        e[0].position = puntos[0][0]; e[0].color = rgba(puntos[0][1])
        for p, c in puntos[1:]: e.new(p).color = rgba(c)
        s.une(f, r.inputs[0]); return r.outputs[0]
    def emite(s, color, fuerza=1.0):
        e = s.n('ShaderNodeEmission'); e.inputs[1].default_value = fuerza
        if isinstance(color, (str, tuple)): e.inputs[0].default_value = rgba(color)
        else: s.une(color, e.inputs[0])
        return e.outputs[0]
    def fin(s, sh): s.une(sh, s.sal.inputs[0]); return s.m

LUZ = {'dir': Vector((-.5, -.7, .6)).normalized(), 'borde': None}
def poner_luz(x, y, z): LUZ['dir'] = Vector((x, y, z)).normalized()

def plano(color, fuerza=1.0, nombre=None):   # un color parejo, sin sombra
    k = ('p', hexa(color), fuerza)
    if k not in _mats: n = Nodos(nombre or 'Plano'); _mats[k] = n.fin(n.emite(color, fuerza))
    return _mats[k]

def tinta(luzc, sombra, borde=None, corte=.02, ancho_borde=.62, brillo=None, corte_brillo=.93, media=None, trama=None, redondo=0):
    """Dos tonos de anime: la luz se calcula en el material, así sale igual en cualquier compu y dibuja rápido.
    borde = color del contraluz · brillo = golpe de luz (pelo, cuero) · media = tono intermedio · trama = líneas de tinta en la sombra."""
    k = ('t', hexa(luzc), hexa(sombra), borde and hexa(borde), corte, ancho_borde, brillo and hexa(brillo), corte_brillo, media and hexa(media), trama, redondo, tuple(LUZ['dir']))
    if k in _mats: return _mats[k]
    n = Nodos('Tinta'); g = n.n('ShaderNodeNewGeometry')
    d = n.n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); nor = g.outputs['Normal']; d.inputs[1].default_value = LUZ['dir']
    if redondo:   # mezcla la normal con la forma general: nubes y copas sin burbujas
        tc0 = n.n('ShaderNodeTexCoord'); nz = n.n('ShaderNodeVectorMath', operation='NORMALIZE'); n.une(tc0.outputs['Object'], nz.inputs[0]); mz = n.n('ShaderNodeMix', data_type='VECTOR'); en = [i for i in mz.inputs if i.enabled]; en[0].default_value = redondo; n.une(nor, en[1]); n.une(nz.outputs[0], en[2])
        n2 = n.n('ShaderNodeVectorMath', operation='NORMALIZE'); n.une(next(o for o in mz.outputs if o.enabled), n2.inputs[0]); nor = n2.outputs[0]
    n.une(nor, d.inputs[0])
    dot = d.outputs['Value']; f = n.mate('MULTIPLY_ADD', dot, .5, .5)
    pts = [(0, sombra)]
    if media: pts.append((max(.01, (corte + 1) / 2 - .13), media))
    pts.append(((corte + 1) / 2, luzc))
    if brillo: pts.append(((corte_brillo + 1) / 2, brillo))
    col = n.rampa(f, pts)
    if trama:
        tc = n.n('ShaderNodeTexCoord'); sp = n.n('ShaderNodeSeparateXYZ'); n.une(tc.outputs['Window'], sp.inputs[0])
        q = n.mate('ADD', n.mate('MULTIPLY', sp.outputs[0], trama[0]), n.mate('MULTIPLY', sp.outputs[1], trama[0] * 1.5))
        raya = n.mate('GREATER_THAN', n.mate('FRACT', q), trama[1])
        zona = n.mate('MULTIPLY', n.mate('LESS_THAN', dot, corte + .28), n.mate('GREATER_THAN', dot, corte - .02))
        col = n.mix(n.mate('MULTIPLY', zona, raya), col, sombra)
    if borde:
        lw = n.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5
        lado = n.n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); n.une(g.outputs['Normal'], lado.inputs[0]); lado.inputs[1].default_value = LUZ['borde'] or Vector((.7, .5, .4)).normalized()
        z = n.mate('MULTIPLY', n.mate('GREATER_THAN', lw.outputs['Facing'], ancho_borde), n.mate('GREATER_THAN', lado.outputs['Value'], .15))
        col = n.mix(z, col, borde)
    _mats[k] = n.fin(n.emite(col)); return _mats[k]

def contorno_mat(color):
    k = ('c', hexa(color))
    if k not in _mats:
        n = Nodos('Contorno'); g = n.n('ShaderNodeNewGeometry'); mx = n.n('ShaderNodeMixShader'); tr = n.n('ShaderNodeBsdfTransparent')
        n.une(g.outputs['Backfacing'], mx.inputs[0]); n.une(n.emite(color), mx.inputs[1]); n.une(tr.outputs[0], mx.inputs[2]); m = n.fin(mx.outputs[0])
        m.use_backface_culling = True; _mats[k] = m
    return _mats[k]
def contorno(o, grosor=.004, color='#1a1016'):   # línea de tinta alrededor de la pieza
    if not grosor: return o
    o.data.materials.append(contorno_mat(color)); s = o.modifiers.new('Tinta', 'SOLIDIFY')
    s.thickness = -grosor; s.offset = -1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = len(o.data.materials) - 1; return o

def real(color, rugoso=.7, metal=0, relieve=0, escala=20, emite=0, sub=0, variar=0, nombre='Real'):
    """Material con luz de verdad. relieve = huellas o grano · variar = manchas de tono."""
    k = ('r', hexa(color), rugoso, metal, relieve, escala, emite, sub, variar)
    if k in _mats: return _mats[k]
    n = Nodos(nombre); b = n.n('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value = rugoso; b.inputs['Metallic'].default_value = metal
    b.inputs['Base Color'].default_value = rgba(color)
    if sub: b.inputs['Subsurface Weight'].default_value = sub; b.inputs['Subsurface Radius'].default_value = (.08, .04, .03)
    if emite: b.inputs['Emission Color'].default_value = rgba(color); b.inputs['Emission Strength'].default_value = emite
    if relieve or variar:
        tc = n.n('ShaderNodeTexCoord'); r = n.n('ShaderNodeTexNoise'); r.inputs['Scale'].default_value = escala; r.inputs['Detail'].default_value = 5; n.une(tc.outputs['Object'], r.inputs['Vector'])
        if relieve: bu = n.n('ShaderNodeBump'); bu.inputs['Strength'].default_value = relieve; bu.inputs['Distance'].default_value = .02; n.une(r.outputs[0], bu.inputs['Height']); n.une(bu.outputs[0], b.inputs['Normal'])
        if variar: n.une(n.rampa(r.outputs[0], [(.3, mezcla(color, '#000000', variar)), (.7, mezcla(color, '#ffffff', variar * .6))], 'LINEAR'), b.inputs['Base Color'])
    _mats[k] = n.fin(b.outputs[0]); return _mats[k]

# ── Mallas ──────────────────────────────────────────────
def objeto(nombre, vs, fs, m=None, padre=None, loc=(0, 0, 0), liso=True):
    me = bpy.data.meshes.new(nombre); me.from_pydata([tuple(v) for v in vs], [], fs); me.update()
    o = bpy.data.objects.new(nombre, me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = padre
    if m: me.materials.append(m)
    if liso: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o
def cambiar(o, vs):   # mueve los puntos de una malla sin volver a crearla
    o.data.vertices.foreach_set('co', [c for v in vs for c in v]); o.data.update()
def vacio(nombre, loc=(0, 0, 0), padre=None):
    o = bpy.data.objects.new(nombre, None); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = padre; return o
def _bm(nombre, crear, m, padre, loc, liso):
    b = bmesh.new(); crear(b); me = bpy.data.meshes.new(nombre); b.to_mesh(me); b.free(); o = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = padre
    if m: me.materials.append(m)
    if liso: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o
def caja(tam, loc=(0, 0, 0), m=None, padre=None, bisel=0, rot=(0, 0, 0)):
    def f(b): bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, vec=tam, verts=b.verts)
    o = _bm('Caja', f, m, padre, loc, bool(bisel)); o.rotation_euler = rot
    if bisel: x = o.modifiers.new('Bisel', 'BEVEL'); x.width = bisel; x.segments = 4; x.limit_method = 'ANGLE'
    return o
def bola(r, loc=(0, 0, 0), m=None, padre=None, escala=(1, 1, 1), det=32):
    o = _bm('Bola', lambda b: bmesh.ops.create_uvsphere(b, u_segments=det, v_segments=det // 2, radius=r), m, padre, loc, True); o.scale = escala; return o
def cilindro(r1, r2, h, loc=(0, 0, 0), m=None, padre=None, rot=(0, 0, 0), det=32, liso=True):
    o = _bm('Cilindro', lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=det, radius1=r1, radius2=r2, depth=h), m, padre, loc, False); o.rotation_euler = rot
    if liso:
        for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o
def poligono(pts, m, padre=None, loc=(0, 0, 0)): return objeto('Forma', pts, [list(range(len(pts)))], m, padre, loc, False)

def tubo_pts(pts, radios, lados=12, achatado=1.0, frente=None, cerrar=True):
    """Puntos y caras de un tubo que sigue pts. radios = grosor en cada punto (o par ancho, fondo)."""
    pts = [Vector(p) for p in pts]; vs, fs = [], []; N = len(pts); ref = Vector(frente or (0, -1, 0))
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, N - 1)] - pts[max(i - 1, 0)]).normalized(); a = t.cross(ref)
        if a.length < 1e-4: a = t.cross(Vector((1, 0, .01)))
        a.normalize(); b = t.cross(a).normalized(); r = radios[i]; ra, rb = r if isinstance(r, (tuple, list)) else (r, r * achatado)
        for j in range(lados): q = TAU * j / lados; vs.append(p + a * math.cos(q) * ra + b * math.sin(q) * rb)
    for i in range(N - 1):
        for j in range(lados): k = (j + 1) % lados; fs.append((i * lados + j, i * lados + k, (i + 1) * lados + k, (i + 1) * lados + j))
    if cerrar: fs += [tuple(reversed(range(lados))), tuple(range((N - 1) * lados, N * lados))]
    return vs, fs
def normales_afuera(o):
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def tubo(pts, radios, m, padre=None, lados=12, achatado=1.0, frente=None, loc=(0, 0, 0), sub=4):
    if sub > 1 and len(pts) > 2: pts, radios = curva_suave(pts, [r if isinstance(r, (tuple, list)) else (r, r * achatado) for r in radios], sub)
    return normales_afuera(objeto('Tubo', *tubo_pts(pts, radios, lados, achatado, frente), m, padre, loc))
def torno(perfil, m, padre=None, loc=(0, 0, 0), lados=40):   # gira un perfil [(radio, altura), …]
    vs = [(r * math.cos(TAU * j / lados), r * math.sin(TAU * j / lados), z) for r, z in perfil for j in range(lados)]
    fs = [(i * lados + j, i * lados + (j + 1) % lados, (i + 1) * lados + (j + 1) % lados, (i + 1) * lados + j) for i in range(len(perfil) - 1) for j in range(lados)]
    fs += [tuple(reversed(range(lados))), tuple(range((len(perfil) - 1) * lados, len(perfil) * lados))]
    return normales_afuera(objeto('Torno', vs, fs, m, padre, loc))

# ── Fondos ──────────────────────────────────────────────
def telon(cam, puntos, dist=900, angulo=0):
    """Cielo pintado que siempre llena el cuadro: puntos [(altura 0–1, color), …]."""
    n = Nodos('Telon'); tc = n.n('ShaderNodeTexCoord'); sp = n.n('ShaderNodeSeparateXYZ'); n.une(tc.outputs['Window'], sp.inputs[0])
    m = n.fin(n.emite(n.rampa(sp.outputs[1], puntos, 'EASE'))); t = dist * 2
    return poligono([(-t, -t, -dist), (t, -t, -dist), (t, t, -dist), (-t, t, -dist)], m, cam)
def nube(loc, ancho, m, semilla=0, piezas=26, alto=.55, padre=None):   # cúmulo de bolas con tonos planos
    r = random.Random(semilla); g = vacio('Nube', loc, padre)
    b = bmesh.new()
    for i in range(piezas):
        x = r.uniform(-1, 1); cima = (1 - abs(x) ** 1.6) * alto; z = r.uniform(0, 1) ** .8 * cima; rad = lerp(.2, .1, z / max(alto, .01)) * r.uniform(.75, 1.35) * (1.15 - abs(x) * .6)
        bmesh.ops.create_icosphere(b, subdivisions=4, radius=rad * ancho, matrix=Matrix.Translation((x * ancho, r.uniform(-.15, .15) * ancho, z * ancho)))
    me = bpy.data.meshes.new('Nube'); b.to_mesh(me); b.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new('Nube', me); bpy.context.scene.collection.objects.link(o); o.parent = g; return g
def roca(tam, m, semilla=0, padre=None, loc=(0, 0, 0)):
    r = random.Random(semilla); b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=2, radius=.5)
    ejes = [(Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))).normalized(), r.uniform(.26, .42)) for _ in range(9)]
    for v in b.verts:
        for e, q in ejes:
            k = v.co.dot(e)
            if k > q: v.co -= e * (k - q)
    me = bpy.data.meshes.new('Roca'); b.to_mesh(me); b.free(); me.transform(Matrix.Diagonal((*tam, 1))); me.materials.append(m); o = bpy.data.objects.new('Roca', me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = padre; return o
def edificio_mat(pared, ventana, prob=.5, escala=(1, 1), semilla=0, brillo=1.0):
    n = Nodos('Edificio'); tc = n.n('ShaderNodeTexCoord'); sp = n.n('ShaderNodeSeparateXYZ'); n.une(tc.outputs['Object'], sp.inputs[0])
    u = n.mate('DIVIDE', n.mate('ADD', sp.outputs[0], n.mate('ADD', sp.outputs[1], 500)), escala[0]); v = n.mate('DIVIDE', n.mate('ADD', sp.outputs[2], 500), escala[1])
    hueco = n.mate('MULTIPLY', n.mate('MULTIPLY', n.mate('GREATER_THAN', n.mate('FRACT', u), .3), n.mate('GREATER_THAN', n.mate('FRACT', v), .45)), 1)
    cv = n.n('ShaderNodeCombineXYZ'); n.une(n.mate('FLOOR', u), cv.inputs[0]); n.une(n.mate('FLOOR', v), cv.inputs[1]); cv.inputs[2].default_value = semilla
    oi = n.n('ShaderNodeObjectInfo'); n.une(n.mate('MULTIPLY', oi.outputs['Random'], 97), cv.inputs[2])
    wn = n.n('ShaderNodeTexWhiteNoise', noise_dimensions='3D'); n.une(cv.outputs[0], wn.inputs[0])
    pr = n.n('ShaderNodeValue'); pr.name = 'Prendidas'; pr.outputs[0].default_value = prob
    g = n.n('ShaderNodeNewGeometry'); ns = n.n('ShaderNodeSeparateXYZ'); n.une(g.outputs['Normal'], ns.inputs[0])
    f = n.mate('MULTIPLY', n.mate('MULTIPLY', hueco, n.mate('LESS_THAN', wn.outputs[0], pr.outputs[0])), n.mate('LESS_THAN', ns.outputs[2], .5))
    lado = n.mix(n.mate('GREATER_THAN', ns.outputs[0], .3), pared, tuple(mezcla(pared, '#000000', .18)))
    return n.fin(n.emite(n.mix(f, lado, ventana), brillo))
