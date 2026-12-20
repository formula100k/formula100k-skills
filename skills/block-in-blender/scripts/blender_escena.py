"""Corre DENTRO de Blender (modo fondo). Arma una escena de block-in desde escNN_resuelto.json.

Uso: blender -b --factory-startup -P blender_escena.py -- <resuelto.json> <escNN.blend> paneles <carpeta_paneles>
     blender -b --factory-startup -P blender_escena.py -- <resuelto.json> <escNN.blend> previs <carpeta_cuadros>

Personajes = figuras de bloques a escala real, cada uno de su color. Sin ciclo de caminata: solo se deslizan
pegados al piso por su trayectoria, giran la cabeza un poco (vida) y toman 1–3 poses clave.
"""
import json
import math
import random
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
R = json.load(open(args[0], encoding="utf-8"))
BLEND, MODO, SALIDA = args[1], args[2], args[3]
FPS = R["fps"]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS
sc.render.resolution_x, sc.render.resolution_y = R["res"]
sc.render.resolution_percentage = 100
sc.frame_start, sc.frame_end = 1, R["frames"]
sc.view_settings.view_transform = "Standard"
mundo = bpy.data.worlds.new("mundo"); sc.world = mundo
mundo.color = (0.42, 0.46, 0.52)
if R.get("motor") == "eevee":
    for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            sc.render.engine = eng; break
        except Exception:
            pass
    mundo.use_nodes = True
    bg = mundo.node_tree.nodes["Background"]; bg.inputs[0].default_value = (0.42, 0.46, 0.52, 1); bg.inputs[1].default_value = 0.8
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 10)); s = bpy.context.object
    s.data.energy = 3.0; s.rotation_euler = (math.radians(40), 0, math.radians(30))
else:
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light = "STUDIO"; sh.color_type = "MATERIAL"; sh.show_shadows = True; sh.shadow_intensity = 0.35
    try:
        sh.studio_light = "paint.sl"  # colores vivos con volumen (la luz por defecto los ensucia)
    except Exception:
        pass
    try:
        sc.display.render_aa = "5"
    except Exception:
        pass


def lineal(c):
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def a_rgb(c):
    if isinstance(c, str):
        c = c.lstrip("#"); return [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return list(c)


_mats = {}
def mat(rgb):
    rgb = tuple(round(x, 3) for x in a_rgb(rgb))
    if rgb in _mats:
        return _mats[rgb]
    m = bpy.data.materials.new(f"m{len(_mats)}")
    lin = lineal(rgb)
    m.diffuse_color = (*lin, 1)
    m.roughness = 0.9
    try:
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*lin, 1); b.inputs["Roughness"].default_value = 0.9
    except Exception:
        pass
    _mats[rgb] = m
    return m


def vacio(nombre, loc=(0, 0, 0), padre=None):
    e = bpy.data.objects.new(nombre, None); sc.collection.objects.link(e)
    if padre: e.parent = padre
    e.location = loc
    return e


def caja(nombre, tam, loc, color, padre=None, rz=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object; o.name = nombre; o.scale = tam
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat(color))
    if padre: o.parent = padre
    o.location = loc; o.rotation_euler[2] = math.radians(rz)
    return o


def cilindro(nombre, r, alto, loc, color, padre=None, lados=16):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=alto, vertices=lados)
    o = bpy.context.object; o.name = nombre; o.data.materials.append(mat(color))
    if padre: o.parent = padre
    o.location = loc
    return o


def facetado(nombre, tam, loc, color, padre=None, semilla=1, irregular=0.22):
    """Silueta literal para rocas, copas de árbol, arbustos: malla facetada con vértices desplazados (no una esfera lisa)."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.5)
    o = bpy.context.object; o.name = nombre
    rnd = random.Random(semilla)
    for v in o.data.vertices:
        f = 1 + rnd.uniform(-irregular, irregular)
        v.co = v.co * f
    for p in o.data.polygons:
        p.use_smooth = False
    o.scale = tam
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat(color))
    if padre: o.parent = padre
    o.location = loc
    return o


# ------------------------------------------------------------------ set
TAM = {  # mismo que plan.MUEBLES (por si el json no trae tam)
    "mesa": [1.2, 0.8, 0.75], "silla": [0.45, 0.45, 0.9], "asiento": [0.5, 0.5, 0.45], "sofa": [2.0, 0.9, 0.85],
    "cama": [1.6, 2.0, 0.55], "refri": [0.75, 0.7, 1.8], "estufa": [0.75, 0.65, 0.9], "mostrador": [2.0, 0.6, 0.92],
    "estante": [1.0, 0.35, 1.9], "puerta": [0.9, 0.08, 2.05], "ventana": [1.2, 0.06, 1.1], "lampara": [0.35, 0.35, 1.6],
    "tele": [1.2, 0.08, 0.7], "escritorio": [1.4, 0.7, 0.75], "caja": [0.5, 0.5, 0.5], "cilindro": [0.4, 0.4, 0.9],
    "roca": [1.0, 0.9, 0.7], "arbol": [1.6, 1.6, 4.0], "edificio": [6.0, 4.0, 9.0], "auto": [1.8, 4.2, 1.55],
    "butaca": [0.55, 0.55, 0.95], "pantalla": [6.0, 0.1, 3.0], "pared": [6.0, 0.12, 2.7], "planta": [0.5, 0.5, 1.1], "carrito": [0.55, 0.9, 1.0], "banca": [1.6, 0.55, 0.85],
}
COLOR = {
    "mesa": "#8B6B4A", "silla": "#6E5A48", "asiento": "#5A5A60", "sofa": "#7A7F86", "cama": "#C9C3B8", "refri": "#DCDCDC",
    "estufa": "#B9B9B9", "mostrador": "#A08C74", "estante": "#7B5B3E", "puerta": "#5B4636", "ventana": "#A9C7DB",
    "lampara": "#E6D9B8", "tele": "#222226", "escritorio": "#8E7458", "caja": "#A08A6A", "cilindro": "#8A8A8A",
    "roca": "#857F76", "arbol": "#4F6B3A", "edificio": "#9A948C", "auto": "#6F7C88", "butaca": "#7A2E2E",
    "pantalla": "#EDEDED", "pared": "#D8D2C6", "planta": "#4E7A45", "piso": "#B8AE9E", "carrito": "#A7ADB3", "banca": "#7A5A3C",
}
yaw_inicial = {p["nombre"]: p["claves"][0]["yaw"] for p in R["personajes"]}


def mueble(ob, i):
    t = ob["tipo"]
    tam = list(ob.get("tam") or TAM.get(t, [0.5, 0.5, 0.5]))
    w, d, h = (tam + [0.0])[:3]
    col = ob.get("color") or COLOR.get(t, "#999999")
    x, y = ob["pos"][0], ob["pos"][1]
    z = ob.get("z", ob["pos"][2] if len(ob["pos"]) > 2 else 0.0)
    rz = ob.get("rot", 0)
    if ob.get("bajo") in yaw_inicial and "rot" not in ob:
        rz = yaw_inicial[ob["bajo"]] - 90  # el respaldo queda detrás de quien se sienta
    nombre = ob.get("nombre", f"{t}_{i}")
    R0 = vacio(nombre, (x, y, z)); R0.rotation_euler[2] = math.radians(rz)
    if t == "piso":
        bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.name = nombre + "_plano"
        o.scale = (w, d, 1); o.data.materials.append(mat(col)); o.parent = R0
        return
    if t in ("mesa", "escritorio"):
        caja(nombre + "_tapa", (w, d, 0.05), (0, 0, h - 0.025), col, R0)
        for sx in (-1, 1):
            for sy in (-1, 1):
                caja(nombre + "_pata", (0.06, 0.06, h - 0.05), (sx * (w / 2 - 0.06), sy * (d / 2 - 0.06), (h - 0.05) / 2), col, R0)
    elif t == "silla":
        caja(nombre + "_asiento", (w, d, 0.06), (0, 0, 0.45), col, R0)
        caja(nombre + "_respaldo", (w, 0.06, h - 0.45), (0, -d / 2 + 0.03, 0.45 + (h - 0.45) / 2), col, R0)
        for sx in (-1, 1):
            for sy in (-1, 1):
                caja(nombre + "_pata", (0.04, 0.04, 0.42), (sx * (w / 2 - 0.04), sy * (d / 2 - 0.04), 0.21), col, R0)
    elif t == "butaca":
        caja(nombre + "_asiento", (w, d, 0.45), (0, 0, 0.225), col, R0)
        caja(nombre + "_respaldo", (w, 0.12, h), (0, -d / 2 + 0.06, h / 2), col, R0)
        for sx in (-1, 1):
            caja(nombre + "_brazo", (0.07, d, 0.65), (sx * (w / 2 + 0.035), 0, 0.325), col, R0)
    elif t == "banca":
        caja(nombre + "_asiento", (w, d, 0.06), (0, 0.04, 0.45), col, R0)
        caja(nombre + "_respaldo", (w, 0.05, h - 0.5), (0, -d / 2 + 0.03, 0.5 + (h - 0.5) / 2), col, R0)
        for sx in (-1, 1):
            caja(nombre + "_pata", (0.06, d * 0.8, 0.42), (sx * (w / 2 - 0.1), 0.04, 0.21), "#2F2F2F", R0)
    elif t == "sofa":
        caja(nombre + "_base", (w, d, 0.45), (0, 0, 0.225), col, R0)
        caja(nombre + "_respaldo", (w, 0.2, h), (0, -d / 2 + 0.1, h / 2), col, R0)
        for sx in (-1, 1):
            caja(nombre + "_brazo", (0.2, d, 0.62), (sx * (w / 2 - 0.1), 0, 0.31), col, R0)
    elif t == "cama":
        caja(nombre + "_base", (w, d, h), (0, 0, h / 2), col, R0)
        caja(nombre + "_almohada", (w * 0.8, 0.35, 0.12), (0, d / 2 - 0.25, h + 0.06), "#F2F0EA", R0)
        caja(nombre + "_cabecera", (w, 0.08, 1.0), (0, d / 2, 0.5), "#6B5440", R0)
    elif t == "estante":
        caja(nombre + "_mueble", (w, d, h), (0, 0, h / 2), col, R0)
        for k in range(1, 5):
            caja(nombre + "_libros", (w * 0.85, d * 0.7, 0.22), (0, 0.04, k * h / 5 - 0.05), "#8C3B2E" if k % 2 else "#2E4F6B", R0)
    elif t == "ventana":
        caja(nombre + "_vidrio", (w, d, h), (0, 0, 1.0 + h / 2), col, R0)
        caja(nombre + "_marco", (w + 0.1, d + 0.02, 0.06), (0, 0, 1.0), "#EFEFEF", R0)
    elif t == "tele":
        caja(nombre + "_pantalla", (w, d, h), (0, 0, 0.9 + h / 2), col, R0)
    elif t == "pantalla":
        caja(nombre + "_tela", (w, d, h), (0, 0, 0.8 + h / 2), col, R0)
    elif t == "lampara":
        cilindro(nombre + "_pie", 0.02, h - 0.3, (0, 0, (h - 0.3) / 2), "#3A3A3A", R0)
        cilindro(nombre + "_pantalla", w / 2, 0.3, (0, 0, h - 0.15), col, R0)
    elif t == "planta":
        cilindro(nombre + "_maceta", w * 0.35, 0.35, (0, 0, 0.175), "#9A5B3C", R0)
        facetado(nombre + "_hojas", (w, d, h - 0.35), (0, 0, 0.35 + (h - 0.35) / 2), col, R0, semilla=i)
    elif t == "roca":
        o = facetado(nombre + "_roca", (w, d, h), (0, 0, h * 0.4), col, R0, semilla=i + 7, irregular=0.3)
    elif t == "arbol":
        cilindro(nombre + "_tronco", 0.18, h * 0.45, (0, 0, h * 0.225), "#5C4632", R0, 8)
        facetado(nombre + "_copa", (w, d, h * 0.6), (0, 0, h * 0.68), col, R0, semilla=i + 3)
    elif t == "cilindro":
        cilindro(nombre + "_cil", w / 2, h, (0, 0, h / 2), col, R0)
    elif t == "carrito":
        caja(nombre + "_canasta", (w, d * 0.8, 0.45), (0, 0.05 * d, 0.62), col, R0)
        caja(nombre + "_base", (w * 0.9, d * 0.9, 0.04), (0, 0, 0.18), col, R0)
        caja(nombre + "_manija", (w, 0.04, 0.04), (0, -d / 2, 1.0), "#2A2A2A", R0)
        for sx in (-1, 1):
            caja(nombre + "_poste", (0.03, 0.03, 0.9), (sx * w * 0.45, -d * 0.45, 0.5), col, R0)
            for sy in (-1, 1):
                cilindro(nombre + "_rueda", 0.06, 0.04, (sx * w * 0.4, sy * d * 0.4, 0.06), "#1A1A1A", R0).rotation_euler = (0, math.radians(90), 0)
    elif t == "auto":
        auto(nombre, R0, w, d, h, col)
    else:  # pared, puerta, refri, estufa, mostrador, caja, edificio, asiento y cualquier otra caja
        caja(nombre + "_bloque", (w, d, h), (0, 0, h / 2), col, R0)
        if t == "puerta":
            caja(nombre + "_manija", (0.12, d + 0.04, 0.03), (w / 2 - 0.12, 0, 1.0), "#C9B26A", R0)


def auto(nombre, R0, w, d, h, col):
    """Auto de bloques con el frente hacia -Y: carrocería baja, cofre, tablero, volante del lado del conductor (+X: su izquierda, porque mira hacia -Y),
    asientos (2 adelante + 2 atrás), 4 postes y techo. Las ventanas quedan abiertas para ver a los personajes."""
    vid = "#1E2328"
    caja(nombre + "_piso", (w, d, 0.2), (0, 0, 0.22), col, R0)
    caja(nombre + "_cofre", (w, 1.0, 0.45), (0, -d / 2 + 0.5, 0.6), col, R0)
    caja(nombre + "_cajuela", (w, 0.7, 0.45), (0, d / 2 - 0.35, 0.6), col, R0)
    for sx in (-1, 1):
        caja(nombre + "_puertas", (0.08, d - 1.7, 0.5), (sx * (w / 2 - 0.04), 0.15, 0.7), col, R0)
    caja(nombre + "_tablero", (w - 0.2, 0.35, 0.25), (0, -d / 2 + 1.15, 0.8), "#2B2B2E", R0)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.19, minor_radius=0.025)
    v = bpy.context.object; v.name = nombre + "_volante"; v.data.materials.append(mat("#151515")); v.parent = R0
    v.location = (0.38, -d / 2 + 1.42, 0.95); v.rotation_euler = (math.radians(65), 0, 0)
    for fila, yy in ((0, -d / 2 + 1.75), (1, -d / 2 + 2.7)):
        for sx in (-1, 1):
            caja(nombre + "_asiento", (0.5, 0.5, 0.1), (sx * 0.38, yy, 0.37), "#3E3E44", R0)
            caja(nombre + "_respaldo", (0.5, 0.12, 0.75), (sx * 0.38, yy + 0.3, 0.77), "#3E3E44", R0)
    for sx in (-1, 1):
        for yy in (-d / 2 + 1.15, d / 2 - 0.75):
            caja(nombre + "_poste", (0.06, 0.08, h - 0.95), (sx * (w / 2 - 0.06), yy, 0.95 + (h - 0.95) / 2), vid, R0)
    caja(nombre + "_techo", (w - 0.04, d - 1.85, 0.06), (0, 0.2, h), col, R0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cilindro(nombre + "_llanta", 0.33, 0.22, (sx * (w / 2 - 0.05), sy * (d / 2 - 0.75), 0.33), "#1A1A1A", R0).rotation_euler = (0, math.radians(90), 0)


for i, ob in enumerate(R["set"]):
    mueble(ob, i)


# ------------------------------------------------------------------ personajes
def tono(c, k):
    return [min(1, x * (1 - k) + k) if k > 0 else x * (1 + k) for x in c]


def figura(p):
    """Figura de bloques a escala real; el frente local es +Y. Devuelve raíz, cabeza y pivotes de los brazos."""
    n, h, col = p["nombre"], p["altura"], p["color"]
    s = h / 1.7
    R0 = vacio(n)
    if p["sentado"]:
        seat = p["asiento_z"]
        for sx in (-1, 1):
            caja(n + "_muslo", (0.13 * s, 0.45 * s, 0.14 * s), (sx * 0.075 * s, 0.18 * s, seat + 0.07), tono(col, -0.25), R0)
            caja(n + "_canilla", (0.12 * s, 0.13, seat), (sx * 0.075 * s, 0.40 * s, seat / 2), tono(col, -0.25), R0)
        base = seat + 0.05
    else:
        for sx in (-1, 1):
            caja(n + "_pierna", (0.12 * s, 0.14 * s, 0.47 * h), (sx * 0.075 * s, 0, 0.235 * h), tono(col, -0.25), R0)
        base = 0.47 * h
    tz = 0.33 * h
    caja(n + "_torso", (0.40 * s, 0.24 * s, tz), (0, 0, base + tz / 2), col, R0)
    brazos = {}
    for lado, sx in (("der", 1), ("izq", -1)):
        piv = vacio(f"{n}_hombro_{lado}", (sx * 0.255 * s, 0, base + tz - 0.04), R0)
        caja(f"{n}_brazo_{lado}", (0.09 * s, 0.10 * s, 0.31 * h), (0, 0, -0.155 * h), col, piv)
        brazos[lado] = piv
    H = vacio(n + "_cabeza", (0, 0, base + tz), R0)
    caja(n + "_cara", (0.19 * s, 0.21 * s, 0.20 * h), (0, 0, 0.10 * h), tono(col, 0.35), H)
    caja(n + "_pelo", (0.21 * s, 0.12 * s, 0.07 * h), (0, -0.06 * s, 0.185 * h), tono(col, -0.55), H)
    caja(n + "_nariz", (0.04 * s, 0.07 * s, 0.05 * s), (0, 0.125 * s, 0.09 * h), tono(col, -0.1), H)
    for x in (-0.045, 0.045):
        caja(n + "_ojo", (0.035 * s, 0.01, 0.025 * s), (x * s, 0.106 * s, 0.125 * h), (0.03, 0.03, 0.03), H)
    return R0, H, brazos


POSES = {  # (rotación del brazo derecho, del izquierdo) en grados (x, y, z); x>0 = hacia adelante
    "saluda": ((0, -150, 0), (0, 0, 0)),
    "señala": ((88, 0, 0), (0, 0, 0)),
    "senala": ((88, 0, 0), (0, 0, 0)),
    "adelante": ((60, 0, 0), (60, 0, 0)),
    "maneja": ((70, 0, 8), (70, 0, -8)),
    "brazos_arriba": ((0, -165, 0), (0, 165, 0)),
    "celular": ((72, 0, 30), (66, 0, -30)),
    "brazos_cruzados": ((75, 0, 40), (75, 0, -40)),
}

for p in R["personajes"]:
    R0, H, brazos = figura(p)
    for k in p["claves"]:  # se desliza pegado al piso: sin ciclo de caminata
        R0.location = (k["x"], k["y"], p.get("z", 0.0))
        R0.rotation_euler = (0, 0, math.radians(k["yaw"] - 90))
        R0.keyframe_insert("location", frame=k["f"]); R0.keyframe_insert("rotation_euler", frame=k["f"])
    # vida en la cabeza: ruido suave y lento (nunca temblor)
    fase = random.Random(p["nombre"]).uniform(0, 50)
    for f in range(1, R["frames"] + 1, 4):
        t = f / FPS + fase
        H.rotation_euler = (math.radians(2.5 * math.sin(t * 0.9) + 1.2 * math.sin(t * 2.3)),
                            math.radians(1.2 * math.sin(t * 0.7 + 1)),
                            math.radians(4.0 * math.sin(t * 0.55 + 2) + 1.5 * math.sin(t * 1.7)))
        H.keyframe_insert("rotation_euler", frame=f)
    # poses clave (1–3 por escena)
    for lado in ("der", "izq"):
        brazos[lado].rotation_euler = (0, 0, 0); brazos[lado].keyframe_insert("rotation_euler", frame=1)
    for q in p["poses"]:
        par = POSES.get(q["pose"], POSES["adelante"])
        for lado, ang in zip(("der", "izq"), par):
            b = brazos[lado]
            claves = [(max(1, q["f_ini"] - 10), (0, 0, 0)), (q["f_ini"], ang), (q["f_fin"], ang),
                      (min(R["frames"], q["f_fin"] + 10), (0, 0, 0))]
            if q["f_ini"] <= 2:
                claves = claves[1:]
            for f, a in claves:
                b.rotation_euler = tuple(math.radians(x) for x in a); b.keyframe_insert("rotation_euler", frame=f)

# ------------------------------------------------------------------ cámaras (un plano = una cámara, cortes secos)
camaras = {}
for c in R["camaras"]:
    cd = bpy.data.cameras.new(c["nombre"]); cd.lens = c["lente"]; cd.sensor_width = 36; cd.sensor_fit = "AUTO"
    cd.clip_start = 0.02; cd.clip_end = 500
    ob = bpy.data.objects.new("CAM_" + c["nombre"], cd); sc.collection.objects.link(ob)
    mira = vacio("CAM_" + c["nombre"] + "_mira")
    k = ob.constraints.new("TRACK_TO"); k.target = mira; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    for kk in c["claves"]:
        ob.location = kk["loc"]; mira.location = kk["mira"]
        ob.keyframe_insert("location", frame=kk["f"]); mira.keyframe_insert("location", frame=kk["f"])
    m = sc.timeline_markers.new(c["nombre"], frame=c["f_ini"]); m.camera = ob
    camaras[c["nombre"]] = ob
sc.camera = camaras[R["camaras"][0]["nombre"]]
bpy.context.preferences.filepaths.save_version = 0  # sin copias .blend1
bpy.ops.wm.save_as_mainfile(filepath=BLEND)
print("[blockin] guardado", BLEND)

# ------------------------------------------------------------------ render
r = sc.render
for a in dir(r):
    if a.startswith("use_stamp_"):
        try:
            setattr(r, a, False)
        except Exception:
            pass
if MODO == "paneles":
    import os
    os.makedirs(SALIDA, exist_ok=True)
    r.use_stamp = True; r.use_stamp_note = True; r.stamp_font_size = 15
    r.stamp_background = (0, 0, 0, 0.75)
    r.image_settings.file_format = "PNG"
    marcas = [(m, m.camera) for m in sc.timeline_markers]
    for m, _ in marcas:
        m.camera = None
    for i, pnl in enumerate(R["paneles"], 1):
        sc.frame_set(pnl["f"]); sc.camera = camaras[pnl["camara"]]
        r.stamp_note_text = pnl["texto"]
        r.filepath = os.path.join(SALIDA, f"{R['escena']}_{i:03d}.png")
        bpy.ops.render.render(write_still=True)
    for m, c in marcas:
        m.camera = c
    print("[blockin] PANELES", len(R["paneles"]))
else:  # previs: sin ningún texto encima
    r.use_stamp = False
    r.image_settings.file_format = "JPEG"; r.image_settings.quality = 90
    r.filepath = SALIDA.rstrip("/\\") + "/f_####"
    bpy.ops.render.render(animation=True)
    print("[blockin] CUADROS", R["frames"])
