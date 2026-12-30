# Anime en tinta: negro, blanco y un solo color. Siluetas, luna gigante y un corte que parte la pantalla.
from base import *; from personaje import Personaje
NOMBRE, DURACION = 'Anime en tinta', 4.5
FICHA = {'color': '#e01e2f', 'papel': '#f4efe4', 'personaje': {'estilo_pelo': 'coleta', 'prenda': 'chaqueta', 'semilla': 6, 'iris_r': .1, 'ojo_alto': .17, 'ceja_g': .05}}
def armar(c):
    R, B, N = c['color'], c['papel'], '#0b0a0c'; poner_luz(.8, -.25, .35); LUZ['borde'] = Vector((.85, .1, .4)).normalized(); cam = camara(35); telon(cam, [(0, B), (1, B)]) if False else None; fondo = {k: poligono([(-1800, -1800, -900), (1800, -1800, -900), (1800, 1800, -900), (-1800, 1800, -900)], plano(v), cam) for k, v in (('r', R), ('b', B), ('n', N))}
    p = Personaje({**c['personaje'], 'piel': B, 'piel_s': N, 'corte_piel': .28, 'pelo': N, 'pelo_s': N, 'pelo_b': B, 'corte_brillo': .95, 'ropa': N, 'ropa_s': N, 'detalle': R, 'detalle_s': '#7a0c18', 'abajo': N, 'abajo_s': N, 'borde': B, 'linea': N, 'iris': R, 'iris_s': N, 'iris_b': '#ff8a80', 'ojo': B, 'boca': R, 'lengua': '#7a0c18'}, linea=.004); r = random.Random(3)
    luna = bola(74, (0, 330, 96), plano(B), det=72); luna2 = bola(70, (-20, 330, 90), plano(R), det=72)
    suelo = objeto('Loma', [(-60 + i * 1.5, 0 + y, -.06 + (.5 * math.sin(i * .23) + .3 * math.sin(i * .71)) * abs((i - 40) / 40) - y * .05) for y in (-6, 2.5) for i in range(81)], [(i, i + 1, i + 82, i + 81) for i in range(80)], plano(N)); pasto = []
    vs, fs = [], []
    for i in range(1500): x = r.uniform(-7, 7); y = r.uniform(-.6, 2.4); h = r.uniform(.1, .42); q = r.uniform(-.02, .22); b = len(vs); vs += [(x, y, -.2), (x + .016, y, -.2), (x + q, y, h)]; fs.append((b, b + 1, b + 2))
    pasto = objeto('Pasto', vs, fs, plano(N), liso=False); base_v = [Vector(v) for v in vs]
    kat = vacio('Hoja', (0, -.0, -.06), p.brazos[-1]['m']); caja((.012, .03, .95), (0, 0, -.5), plano(B), kat); caja((.02, .034, .2), (0, 0, .06), plano(R), kat); kat.rotation_euler = (math.radians(-80), 0, 0)
    # capa que vuela
    def tela(t, v, ab=1):
        out = []
        for i in range(17):
            u = i / 16
            for j in range(13): w = j / 12 - .5; out.append((w * (.26 + .5 * u) + v * u * 1.0 + .06 * math.sin(t * 6 - u * 7 + j * .4) * u, .11 + .16 * u + .1 * math.sin(t * 5 - u * 6 + j * .9) * u, .36 - u * .72 + v * u * u * .42 + .07 * math.sin(t * 7 - u * 8) * u))
        return out
    capa = objeto('Capa', tela(0, .5), [(i * 13 + j, i * 13 + j + 1, (i + 1) * 13 + j + 1, (i + 1) * 13 + j) for i in range(16) for j in range(12)], plano(N), p.torso, liso=True)
    aves = [(objeto('Ave', [(0, 0, 0), (-.5, 0, .22), (-1, 0, 0), (.5, 0, .22), (1, 0, 0), (0, .05, -.1)], [(0, 1, 2, 5), (0, 5, 4, 3)], plano(N)), r.uniform(-30, 30), r.uniform(30, 90), r.uniform(0, 6), r.uniform(.8, 2)) for _ in range(26)]
    gotas = [(bola(1, m=plano(R), det=10), r.uniform(-1, 1), r.uniform(-.2, 1), r.uniform(.3, 1), r.uniform(.006, .03)) for _ in range(46)]; tajo = [objeto('Tajo', [(0, 0, 0)] * 26, [tuple(range(26))], plano(k), cam, liso=False) for k in (R, B)]
    def cuadro(t, d):
        T = math.floor(t * 12) / 12; f = int(t * 12)
        for o in [*tajo, *[g[0] for g in gotas], luna, luna2]: o.hide_render = True
        ver = lambda k: [setattr(o, 'hide_render', q != k) for q, o in fondo.items()]
        cambiar(capa, tela(T, .55 if t < 1.7 else .2 if t < 2.9 else .75)); p.viento(T, .6, (1, .2, .3)); cambiar(pasto, [v if i % 3 != 2 else v + Vector((.07 * math.sin(T * 5 + v.x * 1.6), 0, 0)) for i, v in enumerate(base_v)])
        for o, x, z, k, e in aves: o.location = (x + t * 7, 230, z + 10 * math.sin(t * .6 + k)); o.scale = (e * 2,) * 3; al = math.sin(T * 11 + k); m = o.data.vertices; m[1].co.z = m[3].co.z = .3 * al; m[2].co.z = m[4].co.z = -.25 * al; o.hide_render = t > 1.7
        kat.hide_render = False
        for h in kat.children: h.hide_render = False
        suelo.hide_render = pasto.hide_render = 1.7 <= t < 2.9
        if t < 1.7:   # plano 1: silueta contra la luna
            k = t / 1.7; ver('r'); luna.hide_render = False; cam.data.lens = 30; mirar(cam, (-.12, -2.75 + .3 * k, .5), (.1, 0, 1.2)); p.raiz.rotation_euler = (0, 0, math.radians(35)); p.raiz.location = (0, 0, 0); p.tronco(0, 0, 0); p.cabeza(8, 0, 10); p.gesto(abre=.7); p.alcanzar(-1, (-.27, -.06, -.1)); p.mano(-1, 'puño'); p.alcanzar(1, (.22, 0, -.14)); p.pierna(1, (0, -10, 0), 0); p.pierna(-1, (0, 10, 0), 0)
        elif t < 2.9:   # plano 2: los ojos en rojo
            k = (t - 1.7) / 1.2; ver('b' if t < 2.62 else 'r'); cam.data.lens = 100; mirar(cam, (.18 - .05 * k, -1.5 + .1 * k, 1.44), (.0, 0, 1.49), .08); p.raiz.rotation_euler = (0, 0, math.radians(-10)); p.cabeza(10, 0, 0); a = suave(2.05, 2.3, T); p.gesto(abre=lerp(.05, .85, a), furia=.9, ceja=.9, boca='serena', mira=(0, .1))
        else:   # plano 3: el corte
            k = (t - 2.9) / (d - 2.9); go = suave(2.95, 3.2, T); ver('n' if 3.12 <= t < 3.22 else 'b'); luna2.hide_render = False; cam.data.lens = 26; mirar(cam, (.45, -2.0 + .15 * k, .6), (.05, 0, 1.02), .12); p.raiz.rotation_euler = (0, 0, math.radians(-15)); p.raiz.location = (0, 0, -.18); p.tronco(16, 0, lerp(-40, 38, go)); p.cabeza(-10, 0, lerp(30, -26, go)); p.gesto(abre=.9, furia=1, ceja=1, boca='grito', mira=(0, .1))
            p.alcanzar(-1, tuple(Vector((-.3, .12, .5)).lerp(Vector((.12, -.42, .12)), go)), (1, .3, .2)); p.mano(-1, 'puño'); p.alcanzar(1, (.3, .1, .1), (1, .3, .1)); p.pierna(1, (-38, -22, 0), 52); p.pierna(-1, (24, 24, 0), 16)
            if t > 3.08:
                g = suave(3.08, 3.2, t); ap = 1 - suave(3.25, 3.9, t)
                for j, o in enumerate(tajo):
                    an = .055 * ap * (1 if j == 0 else .4) + .0005; pts = [(-.62 + 1.24 * i / 12 * g, .02 + .34 * (i / 12) ** 1.5 * g - .3 + an * math.sin(math.pi * i / 12), -1 + j * .01) for i in range(13)]; ab = [(x, y - 2 * an * math.sin(math.pi * i / 12), z) for i, (x, y, z) in enumerate(pts)]; cambiar(o, pts + ab[::-1]); o.hide_render = ap < .02
                for o, x, z, v, e in gotas: q = (t - 3.08); o.location = (.1 + x * v * (1 - math.exp(-q * 3)) * 1.4, -.5, .95 + z * v * (1 - math.exp(-q * 3)) * 1.1 - q * q * .5); o.scale = (e, e, e); o.hide_render = False
    return cuadro
