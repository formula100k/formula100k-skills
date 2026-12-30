# Anime de cielo abierto: nubes enormes, hora dorada, viento en el pelo y la ciudad que se prende.
from base import *; from personaje import Personaje
NOMBRE, DURACION = 'Anime de cielo abierto', 5
FICHA = {'personaje': {'estilo_pelo': 'largo', 'prenda': 'uniforme', 'pelo': '#3a2c4a', 'pelo_s': '#1f1836', 'pelo_b': '#e08a72', 'piel': '#ffdcc0', 'piel_s': '#d98a86', 'ropa': '#fff0dc', 'ropa_s': '#a996c8',
                       'abajo': '#3b3f78', 'abajo_s': '#232452', 'detalle': '#ef5a4c', 'detalle_s': '#a82f55', 'borde': '#ffd08a', 'linea': '#2a1838', 'iris': '#c4683a'},
         'cielo': [(0, '#ffd9a0'), (.30, '#ffb58c'), (.48, '#e88fae'), (.68, '#8a7fd0'), (1, '#3b57b0')]}
def armar(c):
    poner_luz(.75, -.35, .45); LUZ['borde'] = Vector((.8, .5, .3)).normalized(); cam = camara(35); telon(cam, c['cielo'])
    p = Personaje(c['personaje']); r = random.Random(3)
    n1 = tinta('#fff3e2', '#c99ad0', media='#ffc9b4', corte=.12, redondo=.55); n2 = tinta('#ffdcc4', '#b98acb', media='#f5b3b4', corte=.14, redondo=.55)
    nubes = [nube((-120, 520, 30), 150, n1, 2, 60, 1.25), nube((170, 640, 20), 150, n2, 5, 50, .8), nube((40, 700, -10), 260, n2, 8, 60, .35), nube((-260, 700, 90), 110, n2, 11, 30, .4)]
    sol = bola(26, (110, 600, 62), plano('#fffbe6', 1.0), det=48); halo = bola(1, (110, 610, 62), None)
    n = Nodos('Halo'); lw = n.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; mx = n.n('ShaderNodeMixShader'); tr = n.n('ShaderNodeBsdfTransparent')
    n.une(n.mate('MULTIPLY', n.mate('POWER', n.mate('SUBTRACT', 1, lw.outputs['Facing']), 2.4), .38), mx.inputs[0]); n.une(tr.outputs[0], mx.inputs[1]); n.une(n.emite('#ffe2a0'), mx.inputs[2]); mh = n.fin(mx.outputs[0]); mh.surface_render_method = 'BLENDED'
    halo.data.materials.append(mh); halo.scale = (90, 90, 90)
    # ciudad en 3 capas, con ventanas que se prenden
    edi = []
    for capa, (y, col, pr) in enumerate([(150, '#5a4a8c', .5), (230, '#8a6cab', .3), (330, '#c08bb4', .16)]):
        m = edificio_mat(col, '#ffe9a6', 0, (1.5 + capa, 2.1 + capa), capa); edi.append((m.node_tree.nodes['Prendidas'], pr))
        for i in range(46):
            w = r.uniform(5, 12) * (1 + capa * .4); h = r.uniform(12, 34) * (1 + capa * .35) * (1.9 if r.random() < .12 else 1); caja((w, w, h), (-150 - capa * 60 + i * (300 + capa * 120) / 46 + r.uniform(-2, 2), y + r.uniform(-14, 14), -46 + h / 2), m)
            if r.random() < .3: caja((.3, .3, 7), (-150 - capa * 60 + i * (300 + capa * 120) / 46, y - 8, -46 + h + 3), plano(col))
    # azotea y baranda
    caja((40, 6, .3), (0, 1.2, -.15), tinta('#c59aa0', '#6c4f86')); caja((40, .25, .16), (0, 1.55, .08), tinta('#e6b2a4', '#77578c'))
    met = tinta('#ffcf9e', '#6b4c86')
    for z in (.5, .95): contorno(cilindro(.022, .022, 40, (0, 1.55, z + .1), met, rot=(0, math.pi / 2, 0), det=12), .004, '#2a1838')
    for x in range(-12, 13): contorno(cilindro(.018, .018, 1.0, (x * .75, 1.55, .55), met, det=12), .004, '#2a1838')
    petalos = [(poligono([(0, 0, 0), (.022, .008, .015), (.045, 0, 0), (.02, -.006, -.014)], plano(r.choice(['#ffd3dc', '#ffb3c2', '#fff0e6']))), r.random(), r.uniform(-1.6, 1.6), r.uniform(-1.2, 1.4), r.uniform(.2, 2.3), r.uniform(0, 6)) for _ in range(46)]
    aves = []
    for i in range(6): aves.append((objeto('Ave', [(0, 0, 0), (-1.6, 0, .7), (-3, 0, .1), (1.6, 0, .7), (3, 0, .1), (0, .2, -.35)], [(0, 1, 2, 5), (0, 5, 4, 3)], plano('#4a3a72')), i))
    def cuadro(t, d):
        T = math.floor(t * 12) / 12; u = t / d
        for q, (nn) in enumerate(nubes): nn.location.x += 0; nn.scale = (1 + .02 * u,) * 3
        for nodo, pr in edi: nodo.outputs[0].default_value = pr * suave(.5, 3.2, t)
        for o, f, x, y, z, k in petalos:
            v = (f + t * .28) % 1; o.location = (x - 2.2 + v * 4.6, y, z + math.sin(t * 2 + k) * .14 - v * .5); o.rotation_euler = (T * 2 + k, T * 1.3 + k, T + k)
        for o, i in aves:
            o.location = (-60 + i * 9 + t * 7, 190, 28 + (i % 3) * 5 + i); al = math.sin(T * 9 + i); me = o.data.vertices; me[1].co.z = me[3].co.z = .7 * al; me[2].co.z = me[4].co.z = 1.0 * al - .2
        p.viento(T, .5 + .12 * math.sin(T * 1.7), (1, .3, .22))
        if t < 2.5:   # plano 1: chica frente a la ciudad, la cámara sube
            k = suave(0, 2.5, t); cam.data.lens = 27; mirar(cam, (lerp(-.7, -.4, k), lerp(-1.75, -1.35, k), lerp(.5, 1.0, k)), (.1, 2, lerp(1.75, 1.7, k)))
            p.raiz.location = (.12, .9, 0); p.raiz.rotation_euler = (0, 0, math.radians(172)); p.gesto(); p.alcanzar(1, (.2, -.24, .12), (1, .3, -.6)); p.alcanzar(-1, (-.2, -.24, .12), (1, .3, -.6)); p.mano(1, 'puño'); p.mano(-1, 'puño'); p.cabeza(-6, 0, 8 * suave(1.2, 2.3, T))
        else:   # plano 2: gira hacia ti con el pelo al viento
            k = suave(2.5, d, t); g = suave(2.6, 3.7, T); cam.data.lens = 58; mirar(cam, (-.42 + .1 * k, -1.32, 1.47), (.05 + .02 * k, .5, 1.5))
            p.raiz.location = (.04, .1, 0); p.raiz.rotation_euler = (0, 0, math.radians(lerp(48, 12, g))); p.cabeza(-3, 3, lerp(18, -22, suave(2.6, 3.9, T)))
            pest = 1 - .95 * (suave(3.0, 3.08, T) - suave(3.16, 3.25, T)); p.gesto(abre=pest, mira=(lerp(.5, -.35, g), 0), boca='serena' if T < 3.75 else 'sonrisa', ceja=-.12, rubor=.8)
            p.alcanzar(1, (.2, .02, -.14), (1, .5, -1)); p.alcanzar(-1, (-.13, -.16, .36) if T > 3.2 else (-.2, .02, -.14), (1, .2, -1)); p.mano(-1, 'relajada'); p.mano(1, 'relajada')
    return cuadro
