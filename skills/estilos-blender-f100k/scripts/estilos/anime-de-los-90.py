# Anime de los 90: noche de ciudad, neón, película gastada y una mirada que dura un segundo de más.
from base import *; from personaje import Personaje
NOMBRE, DURACION, ACABADO = 'Anime de los 90', 5, 'pelicula'
FICHA = {'personaje': {'estilo_pelo': 'bob', 'prenda': 'chaqueta', 'pelo': '#2f5a72', 'pelo_s': '#132a44', 'pelo_b': '#8fd6d0', 'piel': '#f0c3a8', 'piel_s': '#9a5f7c', 'corte_piel': .15, 'corte': .15, 'ropa': '#8c2f3c', 'ropa_s': '#46152e', 'detalle': '#d8b98a', 'detalle_s': '#7f5a5c',
                       'abajo': '#26283f', 'abajo_s': '#10111f', 'borde': '#ff7fb0', 'linea': '#120a16', 'iris': '#4a86a0', 'iris_s': '#101c30', 'iris_b': '#d8fff6', 'iris_r': .12, 'iris_alto': 1.5}}
def armar(c):
    poner_luz(-.6, -.5, .5); LUZ['borde'] = Vector((.85, .3, .2)).normalized(); cam = camara(40); telon(cam, [(0, '#5a2a5c'), (.25, '#3a2360'), (.6, '#1a1744'), (1, '#0a0c28')]); p = Personaje(c['personaje'], linea=.0036); r = random.Random(8)
    luna = bola(30, (70, 560, 175), plano('#ffe9c0'), det=48); est = [bola(r.uniform(.4, 1.1), (r.uniform(-260, 260), 700, r.uniform(60, 420)), plano('#dfe6ff'), det=6) for _ in range(120)]
    for capa, (y, col, pr) in enumerate([(26, '#17152f', .32), (60, '#221d45', .34), (120, '#33285c', .3)]):
        m = edificio_mat(col, ['#ffc46a', '#ff9f6a', '#e58fa8'][capa], pr, (.7 + capa * .5, 1.0 + capa * .7), capa)
        for i in range(20): w = r.uniform(4, 8) * (1 + capa * .7); h = r.uniform(12, 34) * (1 + capa * .5); caja((w, w, h), ((-34 + i * 3.6) * (1 + capa * .9), y + r.uniform(-4, 4), -22 + h / 2), m)
    def neon(texto_pts, col, loc, rot=0):   # letrero de tubo con su resplandor
        g = vacio('Neon', loc); g.rotation_euler = (0, 0, rot)
        for pts in texto_pts: tubo([(x, 0, z) for x, z in pts], [.07] * len(pts), plano(mezcla(col, '#ffffff', .55)), g, 8, sub=1); tubo([(x, .08, z) for x, z in pts], [.15] * len(pts), plano(col), g, 8, sub=1)
        return g
    flecha = neon([[(0, 0), (2.2, 0), (2.2, 1.4), (3.4, 1.4)], [(2.9, 1.9), (3.5, 1.4), (2.9, .9)]], '#ff3d8b', (-6.4, 17, 5)); copa = neon([[(math.cos(TAU * i / 20) * 1.1, math.sin(TAU * i / 20) * 1.1) for i in range(21)], [(-.5, -.3), (0, .5), (.5, -.3), (-.5, -.3)]], '#26d6d0', (5.6, 19, 7)); barras = neon([[(0, k * .5), (1.6, k * .5)] for k in range(5)], '#ffb03a', (-1.4, 21, 9))
    caja((60, 8, .3), (0, 2.5, -.15), tinta('#33305a', '#1a1838')); caja((60, .3, .7), (0, 2.0, .35), tinta('#4a4076', '#231d46')); contorno(cilindro(.03, .03, 60, (0, 2.0, 1.02), tinta('#8a78a8', '#3a2f60'), rot=(0, math.pi / 2, 0)), .005, '#120a16')
    lluvia = [(poligono([(0, 0, 0), (.0035, 0, 0), (.012, 0, .26), (.0085, 0, .26)], plano('#8c93d6')), r.uniform(-1.6, 1.6), r.uniform(-.9, 1.8), r.random(), r.uniform(1.6, 2.4)) for _ in range(90)]
    def cuadro(t, d):
        T = math.floor(t * 8) / 8; f = int(t * 12); apaga = f % 17 in (3, 5)
        for o in flecha.children: o.hide_render = apaga
        for i, o in enumerate(barras.children): o.hide_render = (int(t * 4) + i // 2) % 5 == 0
        for o, x, y, q, v in lluvia: o.location = (x, y, 3 - ((q + t * v) % 1) * 3.2)
        p.viento(T, .32, (-1, .2, .15))
        if t < 2.0:   # plano 1: de espaldas, mira la ciudad
            k = t / 2; cam.data.lens = 34; mirar(cam, (-.45, -1.35 + .1 * k, 1.12), (.2, 2, lerp(1.85, 1.65, k))); p.raiz.location = (.16, 1.2, 0); p.raiz.rotation_euler = (0, 0, math.radians(196)); p.cabeza(-6, 0, 0); p.gesto(); p.alcanzar(1, (.2, -.24, .1), (1, .3, -1)); p.alcanzar(-1, (-.2, -.24, .1), (1, .3, -1))
        else:   # plano 2: vuelve la cara; el reflejo del neón le cruza los ojos
            k = suave(2.0, d, t); g = suave(2.5, 3.4, T); cam.data.lens = 85; mirar(cam, (.5, -1.75, 1.5), (.02, .1, 1.475)); p.raiz.location = (0, .1, 0); p.raiz.rotation_euler = (0, 0, math.radians(-46)); p.cabeza(2, -3, lerp(-20, 62, g))
            b = 1 - .95 * (suave(3.75, 3.85, T) - suave(4.0, 4.12, T)); p.gesto(abre=.86 * b, mira=(lerp(-.6, .3, g), 0), ceja=-.35, boca='serena' if T < 4.3 else 'sonrisa'); p.alcanzar(1, (.2, .02, -.15)); p.alcanzar(-1, (-.2, .02, -.15))
    return cuadro
