# Anime de combate: mirada, golpe a cámara y energía. Contraste alto, líneas de velocidad y un cuadro de impacto.
from base import *; from personaje import Personaje
NOMBRE, DURACION = 'Anime de combate', 4.5
FICHA = {'personaje': {'estilo_pelo': 'coleta', 'prenda': 'combate', 'pelo': '#e8f0ff', 'pelo_s': '#7a86c4', 'pelo_b': '#ffffff', 'piel': '#ffd2ac', 'piel_s': '#b4563f', 'corte_piel': .1, 'corte': .12, 'ropa': '#23283f', 'ropa_s': '#0c0e1e',
                       'detalle': '#e0243f', 'detalle_s': '#7a0c2e', 'abajo': '#39405f', 'abajo_s': '#151930', 'borde': '#8ff5ff', 'linea': '#120810', 'iris': '#ffb21a', 'iris_b': '#fff6b0', 'iris_r': .1, 'ceja_g': .062, 'ojo_alto': .19},
         'cielo': [(0, '#2fc7c4'), (.32, '#1f6fae'), (.68, '#2a2470'), (1, '#120b33')], 'aura': '#35e0e8'}
def rayas(cam, m, n, dist, r0, r1, sem):   # líneas de velocidad hacia el centro
    r = random.Random(sem); vs, fs = [], []
    for i in range(n):
        a = r.uniform(0, TAU); w = r.uniform(.003, .02); d0 = r0 * r.uniform(.8, 1.5); b = len(vs)
        vs += [(math.cos(a) * d0 * .7, math.sin(a) * d0 * 1.1, -dist), (math.cos(a - w) * r1, math.sin(a - w) * r1, -dist), (math.cos(a + w) * r1, math.sin(a + w) * r1, -dist)]; fs.append((b, b + 1, b + 2))
    return objeto('Rayas', vs, fs, m, cam, liso=False)
def armar(c):
    poner_luz(-.7, -.35, .55); LUZ['borde'] = Vector((.8, .2, .3)).normalized(); cam = camara(40); telon(cam, c['cielo']); p = Personaje({**c['personaje'], 'trama': (95, .52)}, linea=.0042); r = random.Random(2)
    piso = tinta('#3a4a86', '#1a1c4a'); caja((60, 60, .2), (0, 0, -.1), piso); rocas = []
    for i in range(60):
        a = r.uniform(0, TAU); q = r.uniform(1.0, 7); t = r.uniform(.05, .3) * (1 + q * .15); o = contorno(roca((t * 1.4, t * r.uniform(.8, 1.5), t * r.uniform(.8, 1.3)), tinta('#7a90d0', '#252a66', media='#4a58a0'), i), .006, '#120810'); rocas.append((o, math.cos(a) * q, math.sin(a) * q, r.uniform(0, 2.6), r.uniform(.3, 1), r.uniform(0, 6)))
    for i in range(16):
        a = r.uniform(-1.3, 1.3); q = r.uniform(12, 24); h = r.uniform(3, 11); contorno(torno([(h * .32, 0), (h * .22, h * .4), (h * .25, h * .7), (h * .13, h), (.02, h * 1.04)], tinta('#4c62ac', '#1c1c50', media='#343f82'), None, (math.sin(a) * q, math.cos(a) * q, -.2), 9), .04, '#0c0a26')
    aura = []
    for capa, (col, k) in enumerate([(c['aura'], 1.0), ('#e6fffb', .8)]):
        aura.append((objeto('Aura', [(0, 0, 0)] * 82, [tuple(range(82))], plano(col), None, liso=False), k))
    piso = [objeto('Halo', [(math.cos(TAU * i / 72) * (R_ + .13 * (i % 2)), math.sin(TAU * i / 72) * (R_ + .13 * (i % 2)) * .8 + .1, z) for i in range(72)], [tuple(range(72))], plano(col), None, liso=False) for R_, z, col in ((1.25, .012, c['aura']), (1.02, .02, '#e6fffb'))]
    blancas = [rayas(cam, plano('#fff6e0'), 150, 1, .30, 2, s) for s in range(3)]; negras = [rayas(cam, plano('#120810'), 120, .99, .34, 2, s + 9) for s in range(3)]
    n = Nodos('Destello'); imp = poligono([(-9, -9, -5), (9, -9, -5), (9, 9, -5), (-9, 9, -5)], plano('#fffaf0'), cam)
    chispas = [(bola(.012, m=plano('#c8fff6'), det=8), r.uniform(-1.1, 1.1), r.uniform(-.6, .8), r.random(), r.uniform(.5, 1.3)) for _ in range(50)]
    def cuadro(t, d):
        T = math.floor(t * 12) / 12; f = int(t * 12); ver = lambda o, v: setattr(o, 'hide_render', not v)
        for i in range(3): ver(blancas[i], False); ver(negras[i], False)
        ver(imp, False); p.viento(T * 1.6, .42, (.1, .1, .75)); p.raiz.location = (0, 0, 0); p.raiz.rotation_euler = (0, 0, 0); sube = suave(0, 4.4, t)
        for o, x, y, z, v, k in rocas: o.location = (x, y, .08 + (z * (.25 + sube) * v if v > .45 else 0)); o.rotation_euler = (T * v + k, T * .7 + k, k)
        for o, x, y, q, v in chispas: u = (q + t * v) % 1; o.location = (x, y, u * 2.6); o.scale = (1 - u * .8,) * 3
        for i, o in enumerate(piso): ver(o, t >= 2.75); o.rotation_euler = (0, 0, f * .7 + i); o.scale = (1 + .05 * (f % 2),) * 2 + (1,)
        for o, k in aura:   # llama alrededor del cuerpo, cambia cada 2 cuadros
            rr = random.Random(f * 7 + int(k * 10)); vs = []
            for i in range(82):
                a = math.pi * (i / 81); pico = (i % 2) * rr.uniform(.12, .5) * (.4 + math.sin(a)); w = (.62 + pico * .5) * k; hh = (1.9 + pico * 1.9) * (.94 if k < 1 else 1.04); vs.append((math.cos(a) * w * (1.15 - .35 * math.sin(a)), .35 - (.05 if k < 1 else 0), max(-.2, math.sin(a) ** .8 * hh - .1)))
            cambiar(o, vs); ver(o, t >= 2.75)
        if t < 1.25:   # plano 1: la mirada
            k = t / 1.25; cam.data.lens = 95; mirar(cam, (.1 - .05 * k, -1.35 + .14 * k, 1.44), (0, 0, 1.485), -.06); p.cabeza(10, 0, 0); p.gesto(abre=.62 + .2 * suave(.6, .8, T), furia=1, ceja=1, boca='dientes', mira=(0, .15)); p.alcanzar(1, (.25, 0, -.1)); p.alcanzar(-1, (-.25, 0, -.1)); ver(negras[f % 3], t > .55)
        elif t < 2.75:   # plano 2: carga y golpea a cámara
            carga = suave(1.25, 1.7, T); go = suave(1.8, 2.02, T); cam.data.lens = 24; mirar(cam, (-.14, lerp(-1.25, -.98, go), 1.2), (.03, 0, 1.3), .1 * go)
            p.tronco(8 * go, 0, lerp(-28 * carga, 8, go)); p.cabeza(-4, 0, lerp(24 * carga, -10, go)); p.gesto(abre=1, furia=.9, ceja=1, boca='dientes' if T < 1.8 else 'grito', boca_abre=1)
            p.alcanzar(-1, tuple(Vector((-.24, .2, .12)).lerp(Vector((-.13, -.6, .22)), go)), (1, .5, -.6), 0); p.mano(-1, 'puño'); p.alcanzar(1, tuple(Vector((.1, -.3, .3)).lerp(Vector((.26, .1, .08)), go)), (1, .4, -1)); p.mano(1, 'puño')
            if 2.0 <= t < 2.09: ver(imp, True); ver(negras[0], True)
            elif t >= 1.8: ver(blancas[f % 3], True); ver(negras[(f + 1) % 3], t > 2.05)
        else:   # plano 3: energía, contrapicado
            k = suave(2.75, d, t); cam.data.lens = 26; mirar(cam, (.85 - .25 * k, -2.5 + .25 * k, .42), (0, 0, 1.12), .07)
            p.tronco(-4, 0, 0); p.cabeza(-10, 0, 8); p.gesto(abre=1, furia=1, ceja=1, boca='grito', boca_abre=.8 + .2 * (f % 2)); p.alcanzar(1, (.34, -.1, .06), (1, .5, .2)); p.alcanzar(-1, (-.34, -.1, .06), (1, .5, .2)); p.mano(1, 'puño'); p.mano(-1, 'puño'); p.pierna(1, (0, -20, 0), 6); p.pierna(-1, (-8, 20, 0), 8); p.raiz.location.z = -.05
    return cuadro
