# Anime de pose: colores imposibles, sombra dura con trama y la paleta que cambia de golpe con cada pose.
from base import *; from personaje import Personaje
import personaje
NOMBRE, DURACION = 'Anime de pose dramática', 4.5
FICHA = {'personaje': {'estilo_pelo': 'picos', 'prenda': 'chaqueta_h', 'iris_r': .092, 'ojo_alto': .15, 'ceja_g': .06, 'semilla': 9, 'corte': .3, 'corte_piel': .22},
         'paletas': [dict(fondo='#ffd21f', rayo='#ff8a00', piel='#ffc7a0', piel_s='#8a3a86', pelo='#2a63d8', pelo_s='#141452', pelo_b='#7fe6ff', ropa='#8a2fc0', ropa_s='#35105e', detalle='#ffe14a', detalle_s='#d06a00', abajo='#1d1b52', abajo_s='#0b0a28', iris='#12b886', iris_s='#053b3a'),
                     dict(fondo='#17c3b2', rayo='#0a6f8f', piel='#ffe08a', piel_s='#c2374f', pelo='#ff4f8b', pelo_s='#7a0f52', pelo_b='#ffd0e0', ropa='#ff7a1a', ropa_s='#8f1f3c', detalle='#fff3b0', detalle_s='#e0a020', abajo='#4a1a6a', abajo_s='#200a3a', iris='#7a2fd0', iris_s='#2a0a5a'),
                     dict(fondo='#ff3d6e', rayo='#a30f5a', piel='#c9f0ff', piel_s='#3a55c8', pelo='#fff04a', pelo_s='#d07a00', pelo_b='#ffffff', ropa='#1fae6a', ropa_s='#0a4a4e', detalle='#ffd21f', detalle_s='#c06a00', abajo='#141452', abajo_s='#07072a', iris='#e0245a', iris_s='#5a0a2a')]}
def armar(c):
    poner_luz(-.8, -.25, .5); cam = camara(40); gs = []
    for i, pal in enumerate(c['paletas']):
        p = Personaje({**c['personaje'], **{k: v for k, v in pal.items() if k not in ('fondo', 'rayo')}, 'linea': '#0a0612', 'trama': (120, .5)}, linea=.0046); g = vacio('Fondo', (0, 1.6, 1.55))
        poligono([(-9, .3, -9), (9, .3, -9), (9, .3, 9), (-9, .3, 9)], plano(pal['fondo']), g); vs, fs = [(0, 0, 0)], []
        for j in range(18): a = TAU * j / 18; vs += [(math.cos(a) * 9, 0, math.sin(a) * 9), (math.cos(a + .17) * 9, 0, math.sin(a + .17) * 9)]; fs.append((0, len(vs) - 2, len(vs) - 1))
        sol = objeto('Rayos', vs, fs, plano(pal['rayo']), g, liso=False)
        puntos = [poligono([(math.cos(TAU * k / 14) * q, -.05, math.sin(TAU * k / 14) * q) for k in range(14)], plano(pal['rayo']), g, ((x - 13 + (z % 2) * .5) * .17, 0, -2.6 + z * .15)) for z in range(13) for x in range(27) for q in [max(.004, .07 * (1 - z / 13))]]
        def todo(o): return [o] + [h for k in o.children for h in todo(k)]
        gs.append((p, todo(p.raiz), todo(g), sol))
    def cuadro(t, d):
        T = math.floor(t * 12) / 12; i = 0 if t < 1.5 else 1 if t < 3 else 2; u = (t - i * 1.5) / 1.5; e = suave(0, .16, u)
        for j, (p, a, b, s) in enumerate(gs):
            for o in a + b: o.hide_render = j != i
        p, _, _, sol = gs[i]; sol.rotation_euler = (0, T * .22, 0); p.viento(T, .3, (.9, .3, .25)); ab = 1
        if i == 0:   # señala a cámara
            cam.data.lens = 27; mirar(cam, (-.3 + .06 * u, -1.42 + .1 * u, 1.12), (.02, 0, 1.33), .16); p.raiz.rotation_euler = (0, 0, math.radians(-30)); p.tronco(-6, -8, lerp(-14, 0, e)); p.cabeza(4, 14, 6)
            p.alcanzar(-1, tuple(Vector((-.2, -.1, .1)).lerp(Vector((-.04, -.62, .36)), e)), (1, .2, -.4), 0); p.mano(-1, 'abierta'); p.alcanzar(1, (.16, -.03, -.08), (1, .6, .1)); p.mano(1, 'puño'); p.gesto(abre=.9, furia=.9, ceja=.9, boca='abierta', boca_abre=.7)
        elif i == 1:   # mano frente a la cara
            cam.data.lens = 62; mirar(cam, (-.42 + .05 * u, -1.5 + .1 * u, 1.36), (0, 0, 1.45), -.2); p.raiz.rotation_euler = (0, 0, math.radians(-18)); p.tronco(0, 8, 10); p.cabeza(8, -14, -6)
            p.alcanzar(1, tuple(Vector((.2, -.2, .2)).lerp(Vector((.085, -.215, .40)), e)), (1, -.1, -.9), .5); p.mano(1, 'garra'); p.alcanzar(-1, (-.3, .05, .0), (1, .4, .3)); p.gesto(abre=.85, furia=1, ceja=1, boca='sonrisa', mira=(-.2, .1))
        else:   # cuerpo entero torcido, brazos en ángulo
            cam.data.lens = 30; mirar(cam, (-.5 + .1 * u, -1.95 + .12 * u, .75), (.06, 0, 1.2), -.1); p.raiz.rotation_euler = (0, 0, math.radians(30)); p.tronco(2, -10, -14); p.cabeza(-10, 14, -30)
            p.alcanzar(1, tuple(Vector((.3, 0, .1)).lerp(Vector((.24, -.06, .76)), e)), (1, .1, .2)); p.mano(1, 'señala'); p.alcanzar(-1, (-.12, -.2, .02), (1, .1, -.1)); p.mano(-1, 'garra'); p.pierna(1, (4, -24, 0), 4); p.pierna(-1, (-22, 12, 0), 34); p.raiz.location.z = -.05; p.gesto(abre=.9, furia=.8, ceja=.8, boca='serena')
    return cuadro
