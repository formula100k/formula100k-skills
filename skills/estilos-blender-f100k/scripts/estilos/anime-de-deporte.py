# Anime de deporte: el salto, el segundo que se congela y el golpe. Cámara baja y luz de gimnasio.
from base import *; from personaje import Personaje
NOMBRE, DURACION = 'Anime de deporte', 4.5
FICHA = {'personaje': {'estilo_pelo': 'corto', 'prenda': 'camisa', 'pelo': '#d9622b', 'pelo_s': '#7f2a22', 'pelo_b': '#ffc27a', 'piel': '#ffd9b8', 'piel_s': '#d0806c', 'ropa': '#1f6fd0', 'ropa_s': '#143a86', 'detalle': '#ffffff', 'detalle_s': '#b8c4e8',
                       'abajo': '#1a2a5c', 'abajo_s': '#0d1436', 'borde': '#fff2b8', 'linea': '#1a0e1c', 'iris': '#c9801f', 'iris_b': '#fff0a0', 'ceja_g': .05, 'semilla': 2}}
def armar(c):
    poner_luz(-.5, -.5, .75); LUZ['borde'] = Vector((.6, .5, .6)).normalized(); cam = camara(28); p = Personaje(c['personaje'], linea=.0038); r = random.Random(4); telon(cam, [(0, '#f7d9a0'), (.5, '#f0b878'), (1, '#8a5a5c')])
    caja((18, 26, .1), (0, 5, -.05), plano('#e8a860'))
    for i in range(24): caja((.02, 26, .012), (-9 + i * .78, 5, .0), plano('#c98644'))
    for x, w in ((-4.5, .08), (4.5, .08)): caja((w, 18, .016), (x, 5, .002), plano('#fff8ea'))
    caja((9, .08, .016), (0, 2.4, .002), plano('#fff8ea')); caja((20, .3, 9), (0, 13, 4.5), plano('#d99a68')); caja((20, .1, 1.1), (0, 12.8, .55), plano('#8a4a3c'))
    for x in range(-3, 4): caja((2.0, .1, 2.6), (x * 2.7, 12.8, 5.6), plano('#fffbe2')); [caja((.07, .12, 2.6), (x * 2.7 + q, 12.74, 5.6), plano('#c98f64')) for q in (-.5, 0, .5)]; caja((2.0, .12, .07), (x * 2.7, 12.74, 5.6), plano('#c98f64'))
    for y in (2, 6, 10): caja((20, .3, .3), (0, y, 8.4), plano('#8a5048')); [caja((1.2, .5, .1), (x * 3, y, 8.1), plano('#fffdf0')) for x in (-2, -1, 0, 1, 2)]
    for fila in range(3):   # público en sombra
        for i in range(30): x = -9 + i * .62 + r.uniform(-.1, .1); col = r.choice(['#a8604c', '#94524a', '#b87052']); bola(.17, (x, 12 - fila * .1, 2.05 + fila * .62), plano(col), det=12); bola(.28, (x, 12 - fila * .1, 1.6 + fila * .62), plano(col), None, (1, .5, 1), 12)
    for l in (-1, 1): contorno(cilindro(.05, .05, 2.6, (l * 4.8, 2.4, 1.3), tinta('#e9eef8', '#8f9cc0')), .008, '#1a0e1c')
    red = [caja((9.6, .012, .012), (0, 2.4, 1.5 + i * .1), plano('#fff6e6')) for i in range(10)] + [caja((.012, .012, .95), (-4.8 + i * .12, 2.4, 1.96), plano('#fff6e6')) for i in range(81)]; caja((9.6, .03, .07), (0, 2.4, 2.45), plano('#ffffff'))
    pel = vacio('Pelota'); contorno(bola(.105, (0, 0, 0), tinta('#fff6e0', '#e0a878'), pel, det=40), .005, '#1a0e1c')
    for a in range(3):
        e = [(0, 0, 0), (math.pi / 2, 0, 0), (0, math.pi / 2, 0)][a]
        for q in (-.035, .035): o = torno([(math.sqrt(.1065 ** 2 - q * q) - .001, q - .003), (math.sqrt(.1068 ** 2 - q * q), q), (math.sqrt(.1065 ** 2 - q * q) - .001, q + .003)], plano('#2563c9'), pel); o.rotation_euler = e
    estela = objeto('Estela', [(0, 0, 0)] * 24, [(i, i + 1, i + 13, i + 12) for i in range(11)], plano('#fff3c0'), None, liso=False); rr = random.Random(1); vs, fs = [], []
    lin_ = []
    for s in range(3):
        vs, fs = [], []
        for i in range(70): x = rr.uniform(-1.2, 1.2); z = rr.uniform(-1.6, 1.2); h = rr.uniform(.4, 1.6); w = rr.uniform(.002, .009); b = len(vs); vs += [(x, z, -1.2), (x + w, z, -1.2), (x + w * .5, z + h, -1.2)]; fs.append((b, b + 1, b + 2))
        lin_.append(objeto('Lineas', vs, fs, plano('#fffbe8'), cam, liso=False))
    radial = []
    for s in range(3):
        vs, fs = [], []
        for i in range(110): a = rr.uniform(0, TAU); d0 = rr.uniform(.36, .6); w = rr.uniform(.003, .016); b = len(vs); vs += [(math.cos(a) * d0 * .7, math.sin(a) * d0, -1), (math.cos(a - w) * 2, math.sin(a - w) * 2, -1), (math.cos(a + w) * 2, math.sin(a + w) * 2, -1)]; fs.append((b, b + 1, b + 2))
        radial.append(objeto('Radial', vs, fs, plano('#fffaf0'), cam, liso=False))
    imp = poligono([(-9, -9, -8), (9, -9, -8), (9, 9, -8), (-9, 9, -8)], plano('#ffe14a'), cam)
    def cuadro(t, d):
        T = math.floor(t * 12) / 12; f = int(t * 12)
        for o in lin_ + radial + [imp, estela]: o.hide_render = True
        p.raiz.rotation_euler = (0, 0, 0); p.raiz.location = (0, 0, 0)
        if t < 1.3:   # plano 1: corre hacia ti
            k = t / 1.3; fase = T * 15; cam.data.lens = 30; mirar(cam, (.3, -2.15, .5), (0, 0, 1.08), .05); y = lerp(2.0, -.5, T / 1.3); p.raiz.location = (0, y, abs(math.sin(fase)) * .07 - .02); p.tronco(14, 0, 8 * math.sin(fase)); p.cabeza(-12, 0, -6 * math.sin(fase))
            for l in (1, -1): q = math.sin(fase) * l; p.pierna(l, (-42 * q - 8, 0, 0), 20 + 62 * max(0, -math.cos(fase) * l)); p.brazo(l, (48 * q, -l * 10, 0), (-85, 0, 0)); p.mano(l, 'puño')
            p.viento(T * 1.5, .3, (0, .9, .2)); p.gesto(furia=.7, ceja=.8, boca='dientes', mira=(0, .3)); pel.location = (0, 9, 9)
        elif t < 2.9:   # plano 2: el salto, contrapicado, casi congelado
            k = suave(1.3, 1.75, T); s = suave(1.75, 2.9, t); cam.data.lens = 25; mirar(cam, (-.62 + .18 * s, -1.5, lerp(.7, 1.5, k)), (.0, 0, lerp(1.3, 2.12, k)), -.1); p.raiz.location = (0, 0, lerp(-.1, .78, k) + .05 * s); p.raiz.rotation_euler = (0, 0, math.radians(-12)); arma = suave(1.45, 2.1, T); go = suave(2.62, 2.78, T)
            p.tronco(lerp(0, -18, arma) + 34 * go, 0, lerp(-26 * arma, 22, go)); p.cabeza(lerp(-4, 6, arma) - 18 * go, 0, lerp(10 * arma, -10, go)); p.alcanzar(-1, tuple(Vector((-.2, .02, .4)).lerp(Vector((-.3, .22, .56)), arma).lerp(Vector((-.12, -.24, .74)), go)), (1, .3, .8)); p.mano(-1, 'abierta'); p.alcanzar(1, tuple(Vector((.2, -.1, .5)).lerp(Vector((.2, -.28, .62)), arma).lerp(Vector((.24, -.1, .12)), go)), (1, .2, 0)); p.mano(1, 'abierta')
            p.pierna(1, (lerp(0, 34, arma) - 40 * go, 0, 0), lerp(10, 78, arma) - 50 * go); p.pierna(-1, (lerp(0, 20, arma) - 30 * go, 0, 0), lerp(10, 58, arma) - 30 * go); p.viento(T, .4, (0, .2, .8 if t < 1.8 else .15)); p.gesto(furia=.8, ceja=.9, boca='dientes' if T < 2.6 else 'grito', mira=(-.2, .6)); pel.location = (-.16, -.36, lerp(3.1, 2.62, suave(1.3, 2.7, t)) ); pel.rotation_euler = (t * 2, t, 0)
            if t < 1.75: lin_[f % 3].hide_render = False
            if 2.70 <= t < 2.80: imp.hide_render = False
        else:   # plano 3: la pelota sale hacia cámara
            k = (t - 2.9) / (d - 2.9); cam.data.lens = 26; mirar(cam, (.1, -2.0, 1.35), (0, 0, 1.78), .1); p.raiz.location = (0, .3, .75 - .2 * k); p.tronco(24, 0, 20); p.cabeza(-16, 0, -14); p.alcanzar(-1, (-.05, -.4, .28), (1, .3, .2)); p.mano(-1, 'abierta'); p.alcanzar(1, (.3, .05, .1), (1, .2, .1)); p.pierna(1, (-10, 0, 0), 60); p.pierna(-1, (4, 0, 0), 40); p.gesto(furia=.9, ceja=1, boca='grito', boca_abre=1); p.viento(T * 1.4, .4, (0, .8, .3))
            u = min(1, k * 1.15) ** 1.6; a = Vector((-.1, -.3, 1.72)); b = Vector((.075, -1.62, 1.45)); pel.location = a.lerp(b, u); pel.rotation_euler = (T * 9, T * 5, 0); radial[f % 3].hide_render = False
    return cuadro
