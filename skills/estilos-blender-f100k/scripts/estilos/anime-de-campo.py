# Anime de campo: verano, pasto que se mueve en olas, nubes de algodón y una casita al fondo.
from base import *; from personaje import Personaje
NOMBRE, DURACION = 'Anime de campo', 5
FICHA = {'personaje': {'estilo_pelo': 'bob', 'prenda': 'uniforme', 'pelo': '#5a3a2c', 'pelo_s': '#38221f', 'pelo_b': '#a8744f', 'piel': '#ffdfc2', 'piel_s': '#e6a184', 'ropa': '#fff7e4', 'ropa_s': '#d3cdb8', 'abajo': '#d8583f', 'abajo_s': '#a2382f', 'detalle': '#ffd35a', 'detalle_s': '#d09a2f', 'linea': '#3a2622', 'iris': '#6a4428', 'semilla': 11}}
def armar(c):
    poner_luz(-.5, -.5, .75); cam = camara(32); telon(cam, [(0, '#dff2ee'), (.38, '#a9dcec'), (.7, '#58aee0'), (1, '#2b7cc6')]); p = Personaje(c['personaje'], linea=.0028); r = random.Random(12)
    nb = tinta('#ffffff', '#a9cbe6', media='#dfeef6', corte=.02, redondo=.5); ns = [(nube((x, y, z), w, nb, i, 60, a), x, v) for i, (x, y, z, w, a, v) in enumerate([(-90, 480, 45, 105, 1.1, 1.6), (110, 520, 20, 120, .85, 1.2), (20, 560, 10, 210, .3, .6), (190, 420, 130, 50, .4, 3), (-150, 400, 165, 42, .35, 3.4)])]
    def loma(y, alto, largo, m, fase, z0): return objeto('Loma', [(x, y + q, z0 + alto * (math.sin(x * largo + fase) + .5 * math.sin(x * largo * 2.3 + fase * 2)) * (1 - abs(q) / 60) - abs(q) * .12) for q in range(-40, 41, 10) for x in range(-300, 301, 10)], [(a * 61 + b, a * 61 + b + 1, (a + 1) * 61 + b + 1, (a + 1) * 61 + b) for a in range(8) for b in range(60)], m)
    loma(330, 13, .021, plano('#8fc4cf'), 1, 0); loma(240, 10, .026, plano('#7dbb9c'), 2.2, -8); loma(150, 7, .034, tinta('#86c667', '#5da35d'), 4, -12)
    def suelo(x, y): return -.06 * y + .22 * math.sin(x * .35 + 1) * suave(1, 8, y) + .3 * math.sin(y * .22) * suave(2, 9, y) + .06 * abs(y) * 0
    n = Nodos('Pradera'); tc = n.n('ShaderNodeTexCoord'); mp = n.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.35, .9, 1); n.une(tc.outputs['Object'], mp.inputs[0]); nz = n.n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .55; nz.inputs['Detail'].default_value = 1; n.une(mp.outputs[0], nz.inputs['Vector']); mpr = n.fin(n.emite(n.rampa(nz.outputs[0], [(0, '#4f9a4a'), (.44, '#6cb854'), (.56, '#8fd060')])))
    objeto('Pradera', [(-40 + i * 1.0, -4 + j * 1.0, suelo(-40 + i, -4 + j)) for j in range(100) for i in range(81)], [(j * 81 + i, j * 81 + i + 1, (j + 1) * 81 + i + 1, (j + 1) * 81 + i) for j in range(99) for i in range(80)], mpr)
    # pasto en olas
    capas = []
    for col, n_, sem in (('#4c9a48', 5200, 1), ('#79c45a', 5200, 2), ('#b4e26e', 2600, 3)):
        q = random.Random(sem); vs, fs, inf = [], [], []
        for i in range(n_):
            y = -2.4 + q.random() ** 1.7 * 17; x = q.uniform(-1, 1) * (1.6 + (y + 2.4) * .75); h = q.uniform(.12, .34) * (1.0 if y > -.4 else .75); w = q.uniform(.008, .016) * (1 + max(0, y) * .12)
            if abs(x - .18) < .16 and -.2 < y < .4: h *= .5
            z = suelo(x, y); b = len(vs); vs += [(x, y, z), (x + w, y, z), (x + w * .5, y, z + h)]; fs.append((b, b + 1, b + 2)); inf.append((x, y, h))
        capas.append((objeto('Pasto', vs, fs, plano(col), liso=False), [Vector(v) for v in vs], inf))
    flores = [];
    for i in range(170):
        y = -1.8 + r.random() ** 1.5 * 11; x = r.uniform(-1, 1) * (1.4 + (y + 2) * .6); g = vacio('Flor', (x, y, suelo(x, y) + r.uniform(.2, .34))); col = r.choice(['#ffffff', '#ffe25a', '#ff8f8f', '#fff2c4']); q = r.uniform(.016, .03) * (1 + max(0, y) * .08); objeto('Petalos', [(math.cos(TAU * k / 20) * q * (1.25 if k % 4 < 2 else .6), -.004, math.sin(TAU * k / 20) * q * (1.25 if k % 4 < 2 else .6)) for k in range(20)], [tuple(range(20))], plano(col), g, liso=False); poligono([(math.cos(TAU * k / 10) * q * .35, -.007, math.sin(TAU * k / 10) * q * .35) for k in range(10)], plano('#f2a62c'), g); flores.append((g, g.location.copy(), r.uniform(0, 6)))
    # casita, árbol y camino
    L = '#3a2622'; ca = vacio('Casa', (-3.2, 17, suelo(-3.2, 17) + .0)); C = lambda o, g=.012: contorno(o, g, L); C(caja((2.6, 2.2, 1.7), (0, 0, .8), tinta('#fff3dc', '#d9bfa8'), ca)); te = [(-1.6, -1.35, 1.6), (1.6, -1.35, 1.6), (1.6, 1.35, 1.6), (-1.6, 1.35, 1.6), (-1.3, 0, 2.8), (1.3, 0, 2.8)]; C(objeto('Techo', te, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0)], tinta('#e06a4a', '#a8413c'), ca, liso=False)); C(caja((.5, .06, 1.0), (.55, -1.12, .5), tinta('#6f9fb5', '#4b7490'), ca), .008); [C(caja((.5, .06, .5), (x, -1.12, .95), plano('#ffe9a8'), ca), .008) for x in (-.75, -.1)]; C(caja((.35, .35, .9), (.8, .3, 2.6), tinta('#c98a6a', '#8f5648'), ca)); humo = [bola(.2, (.8, .3, 3.2), plano('#ffffff'), ca, det=16) for _ in range(6)]
    ar = vacio('Arbol', (3.1, 11, suelo(3.1, 11))); C(tubo([(0, 0, 0), (.1, 0, 1.2), (0, 0, 2.4)], [.24, .17, .12], tinta('#8a5f45', '#5a3a35'), ar)); copa = nube((0, 0, 2.2), 1.5, tinta('#7cc455', '#3f8a4c', media='#5aa950', redondo=.4), 4, 60, 1.3, ar)
    som = objeto('Sombrero', *(lambda P, N=36: ([(x_ * math.cos(TAU * j / N), .05 + x_ * math.sin(TAU * j / N) * 1.05, z_) for x_, z_ in P for j in range(N)], [(i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j) for i in range(len(P) - 1) for j in range(N)]))([(1.75, 1.5), (1.3, 1.62), (.93, 1.66), (.9, 1.95), (.8, 2.3), (.5, 2.42), (.02, 2.45)]), tinta('#ffe3a0', '#d9a85c'), p.cab); som.scale = (p.h,) * 3; normales_afuera(som); contorno(som, .022, L); cin = torno([(.94, 1.66), (.955, 1.7), (.945, 1.82), (.92, 1.84)], tinta('#d8583f', '#a2382f'), p.cab); cin.scale = (p.h, p.h * 1.05, p.h); cin.location.y = .05 * p.h
    mar = [(objeto('Mariposa', [(0, 0, 0), (-.05, .01, .05), (-.05, .01, -.03), (.05, .01, .05), (.05, .01, -.03)], [(0, 1, 2), (0, 4, 3)], plano(r.choice(['#ffffff', '#ffe27a']))), i) for i in range(4)]
    def cuadro(t, d):
        T = math.floor(t * 12) / 12
        for o, x, v in ns: o.location.x = x + t * v * 1.6
        for o, base_v, inf in capas:
            vs = [v for v in base_v]
            for i, (x, y, h) in enumerate(inf): ola = math.sin(x * 1.1 + y * .5 - t * 3.6) * .5 + .5; vs[i * 3 + 2] = base_v[i * 3 + 2] + Vector((h * (.15 + .75 * ola ** 2), 0, -h * .3 * ola ** 2))
            cambiar(o, vs)
        for g, l, k in flores: g.location = l + Vector((.05 * math.sin(t * 3 + l.x + k * .2), 0, 0))
        for i, h in enumerate(humo): q = (i / 6 + t * .16) % 1; h.location = (.8 + q * 1.3, .3, 3.15 + q * 1.6); h.scale = (.5 + q * 1.5,) * 3
        for o, i in mar: o.location = (.75 * math.sin(t * .9 + i * 2) + .1, 1.0 + .3 * i, .95 + .25 * math.sin(t * 1.7 + i)); al = math.sin(T * 16 + i); [setattr(o.data.vertices[k].co, 'y', .05 * al) for k in (1, 2, 3, 4)]
        p.viento(T, .3, (1, .2, .15)); p.raiz.location = (.18, .1, suelo(.18, .1))
        if t < 2.6:   # plano 1: de espaldas, sujeta el sombrero
            k = suave(0, 2.6, t); cam.data.lens = 30; mirar(cam, (-.35 + .1 * k, -2.5 + .25 * k, .72 + .35 * k), (.0, 3, 1.5)); p.raiz.rotation_euler = (0, 0, math.radians(188)); p.cabeza(-6, 0, 6); p.gesto(); p.alcanzar(-1, (-.16, -.04, .60), (1, .1, .1)); p.mano(-1, 'abierta'); p.alcanzar(1, (.24, .03, -.1)); p.mano(1)
        else:   # plano 2: se ríe con el viento
            k = suave(2.6, d, t); cam.data.lens = 52; mirar(cam, (-.5 + .12 * k, -1.65, 1.12), (.17, .1, 1.47)); p.raiz.rotation_euler = (0, 0, math.radians(-14)); a = suave(3.2, 3.6, T); p.cabeza(-4 - 5 * a, 8 * a, -8); p.gesto(boca='sonrisa' if T < 3.3 else 'abierta', boca_abre=1, feliz=T > 3.35, rubor=1, mira=(-.3, .2), ceja=-.3, ceja_alto=.6); p.alcanzar(-1, (-.17, -.08, .60), (1, .1, .1)); p.mano(-1, 'abierta'); p.alcanzar(1, (.2, .02, -.14)); p.mano(1)
    return cuadro
