# Anime de todos los días: un café de tarde, luz tibia por la ventana y un gesto pequeño que lo cambia todo.
from base import *; from personaje import Personaje
NOMBRE, DURACION = 'Anime de todos los días', 5
FICHA = {'personaje': {'estilo_pelo': 'bob', 'prenda': 'chaqueta', 'pelo': '#a8654a', 'pelo_s': '#6e3a3c', 'pelo_b': '#f0b48c', 'piel': '#ffe8d8', 'piel_s': '#f2b8a6', 'ropa': '#f7d9a8', 'ropa_s': '#d9a07e', 'detalle': '#fff6e8', 'detalle_s': '#e2c3b4',
                       'abajo': '#7f93b8', 'abajo_s': '#5a6796', 'linea': '#5a3036', 'iris': '#5a9a6a', 'iris_s': '#24483a', 'iris_b': '#e8ffd8'}}
def armar(c):
    L = '#6a3c40'; poner_luz(.7, -.45, .5); cam = camara(50); p = Personaje(c['personaje'], linea=.0022); r = random.Random(5); telon(cam, [(0, '#f8e4cf'), (1, '#f8e4cf')], 60)
    C = lambda o, g=.0035: contorno(o, g, L); mad = tinta('#dba878', '#b07a5c'); cre = tinta('#fff4e2', '#efcfb4'); ver = tinta('#8fbf86', '#5a8f74')
    caja((8, .1, 4), (0, 2.2, 2), plano('#f9dfc2')); caja((8, .06, 1.0), (0, 2.12, .5), tinta('#c9d7c4', '#9db3a6')); caja((8, .1, .05), (0, 2.08, 1.02), mad); caja((8, 6, .1), (0, 0, -.05), plano('#c98f6a'))
    # ventana con calle y árbol
    v = vacio('Ventana', (.55, 2.06, 1.75)); poligono([(-.85, 0, -.65), (.85, 0, -.65), (.85, 0, .75), (-.85, 0, .75)], plano('#bfe3f2'), v)
    poligono([(-.85, -.005, -.65), (.85, -.005, -.65), (.85, -.005, -.12), (.3, -.005, -.12), (.3, -.005, .12), (-.1, -.005, .12), (-.1, -.005, -.02), (-.5, -.005, -.02), (-.5, -.005, .25), (-.85, -.005, .25)], plano('#dcd3e6'), v)
    for i in range(22): bola(r.uniform(.1, .2), (r.uniform(-.1, .8), .0 - .01, r.uniform(-.3, .3)), plano(r.choice(['#a9d49a', '#c4e3a4', '#8fc48e'])), v, (1, .02, 1), 16)
    for x, z, w, h in [(0, -.68, 1.8, .07), (0, .78, 1.8, .07), (-.88, .05, .07, 1.5), (.88, .05, .07, 1.5), (0, .05, .045, 1.4), (0, .3, 1.7, .035)]: C(caja((w, .08, h), (x, -.03, z), cre, v))
    for l in (-1, 1): C(tubo([(l * .95, -.1, .85), (l * .9, -.12, .2), (l * 1.0, -.1, -.6)], [(.1, .03), (.16, .035), (.12, .03)], tinta('#ffd9c4', '#eeb09c'), v))
    # repisa con libros, plantas y lámparas
    C(caja((1.3, .22, .04), (-1.05, 2.0, 1.75), mad)); x = -1.62
    for i in range(11): w = r.uniform(.03, .06); h = r.uniform(.18, .28); C(caja((w, .15, h), (x + w / 2, 1.98, 1.77 + h / 2), tinta(*r.choice([('#f29a8c', '#c9695f'), ('#8fb8cf', '#5f86a6'), ('#f7d98a', '#d0a154'), ('#a9c79a', '#74977a'), ('#fff0dc', '#dcbfa8')]))), .002); x += w + .004
    def planta(loc, k=1):
        C(torno([(.05 * k, 0), (.07 * k, .1 * k), (.075 * k, .12 * k)], tinta('#f2a98c', '#c97864'), None, loc, 20)); hojas = []
        for i in range(11): a = TAU * i / 11 + r.random(); q = r.uniform(.1, .2) * k; C(tubo([(loc[0], loc[1], loc[2] + .1 * k), (loc[0] + math.cos(a) * q * .6, loc[1] + math.sin(a) * q * .6, loc[2] + .28 * k), (loc[0] + math.cos(a) * q * 1.3, loc[1] + math.sin(a) * q * 1.3, loc[2] + .24 * k)], [(.006, .004), (.035 * k, .006), (.003, .002)], ver, lados=8), .002)
    planta((-.62, 1.98, 1.77), .9); planta((1.62, 1.6, 0), 2.6)
    for xx in (-.75, .25): C(torno([(.02, .16), (.06, .13), (.16, .0), (.15, -.01), (.02, .1)], tinta('#f6b36a', '#d6803f'), None, (xx, 1.1, 2.12), 28)); cilindro(.006, .006, 1.5, (xx, 1.1, 3.0), plano(L)); bola(.045, (xx, 1.1, 2.13), plano('#fffbe0'), det=16)
    # mesa, taza y laptop
    C(cilindro(.05, .05, .74, (0, -.42, .37), mad)); C(cilindro(.26, .3, .04, (0, -.42, .02), mad))
    C(cilindro(.62, .62, .04, (0, -.42, .74), plano('#c08a66'), det=64)); cilindro(.612, .612, .002, (0, -.42, .7615), plano('#e2b184'), det=64); taza = vacio('Taza', (-.2, -.44, .76)); C(torno([(.028, 0), (.043, .02), (.047, .085), (.042, .085), (.038, .03), (.005, .02)], tinta('#ffffff', '#e6cfd0'), taza, lados=28), .002); C(cilindro(.075, .08, .008, (0, 0, .002), tinta('#ffffff', '#e6cfd0'), taza), .002); cilindro(.042, .042, .004, (0, 0, .072), plano('#8a4f36'), taza)
    C(tubo([(-.045, 0, .065), (-.075, 0, .055), (-.07, 0, .025), (-.04, 0, .02)], [.006] * 4, tinta('#ffffff', '#e6cfd0'), taza, 8), .0016)
    lap = vacio('Laptop', (.14, -.44, .762)); lap.rotation_euler = (0, 0, .3); C(caja((.3, .2, .012), (0, 0, .006), tinta('#f2eef4', '#c9bcd0'), lap, .003), .002); tapa = vacio('Tapa', (0, -.1, .012), lap); tapa.rotation_euler = (math.radians(18), 0, 0); C(caja((.3, .008, .2), (0, 0, .1), tinta('#f2eef4', '#c9bcd0'), tapa, .003), .002); bola(.018, (0, -.006, .1), plano('#ffb59c'), tapa, (1, .1, 1), 16)
    C(caja((.5, .06, .55), (0, .34, .75), mad, None, .03)); vapor = [objeto('Vapor', [(0, 0, 0)] * 20, [(i, i + 1, i + 11, i + 10) for i in range(9)], plano('#fffaf0'), None, liso=False) for _ in range(2)]
    # rayo de luz y polvo
    n = Nodos('Rayo'); mx = n.n('ShaderNodeMixShader'); mx.inputs[0].default_value = .16; n.une(n.n('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); n.une(n.emite('#fff3c4'), mx.inputs[2]); mr = n.fin(mx.outputs[0]); mr.surface_render_method = 'BLENDED'
    for q in (0, .42): poligono([(.3 + q, 1.9, 2.4), (.6 + q, 1.9, 2.4), (-.5 + q, .5, .4), (-1.0 + q, .5, .4)], mr)
    polvo = [(bola(.004, m=plano('#fffbe4'), det=6), r.uniform(-.9, .9), r.uniform(-.5, 1.2), r.uniform(.9, 2.1), r.uniform(0, 6)) for _ in range(40)]
    p.raiz.location = (0, .1, -.33)
    for l in (1, -1): p.pierna(l, (-85, 0, 0), 85)
    def cuadro(t, d):
        T = math.floor(t * 12) / 12
        for o, x, y, z, k in polvo: o.location = (x + math.sin(t * .5 + k) * .08, y, z + math.sin(t * .4 + k * 2) * .08)
        for j, o in enumerate(vapor):
            vs = [(-.2 + (j - .5) * .025 + math.sin(i * .8 - T * 3 + j * 2) * .008 * i / 3 + lado * .0035 * math.sin(math.pi * i / 9), -.44, .85 + i * .014) for lado in (-1, 1) for i in range(10)]; cambiar(o, vs)
        p.viento(T, .05, (1, 0, 0)); taza.location = (-.2, -.44, .76)
        if t < 2.1:   # plano 1: la cafetería entera, avanza despacio
            k = suave(0, 2.1, t); cam.data.lens = 34; mirar(cam, (-.75 + .15 * k, -2.55 + .35 * k, 1.5), (.02, .2, 1.18)); p.tronco(6, 0, 0); p.cabeza(16, 0, -10); p.gesto(abre=.85, mira=(-.3, -.4), ceja=-.6, ceja_alto=.6, boca='sonrisa', rubor=.6); [setattr(o, 'hide_render', False) for o in vapor]
            p.alcanzar(1, (.15, -.31, .13 + .006 * math.sin(T * 18)), (1, .3, -1)); p.alcanzar(-1, (-.02, -.31, .13 + .006 * math.cos(T * 18)), (1, .3, -1)); p.mano(1); p.mano(-1)
        else:   # plano 2: lee la buena noticia, levanta la mirada y sonríe
            k = suave(2.1, d, t); [setattr(o, 'hide_render', True) for o in vapor]; cam.data.lens = 70; mirar(cam, (-.42 + .08 * k, -1.62, 1.2), (.0, .1, 1.17)); a = suave(2.9, 3.3, T); fe = T > 3.6; p.tronco(lerp(6, -2, a), 0, 0); p.cabeza(lerp(12, -3, a), lerp(0, 8, suave(3.5, 3.9, T)), -14)
            p.gesto(abre=lerp(.88, 1.12, a), mira=(-.2, lerp(-.5, .05, a)), boca='serena' if T < 2.9 else 'o' if T < 3.55 else 'abierta', boca_abre=.85, ceja=-.5, ceja_alto=.6 + .6 * a, rubor=.6 + .5 * a, feliz=fe)
            m = suave(3.3, 3.8, T); p.alcanzar(1, tuple(Vector((.15, -.31, .13)).lerp(Vector((.07, -.2, .3)), m)), (1, .2, -1)); p.alcanzar(-1, tuple(Vector((-.02, -.31, .13)).lerp(Vector((-.07, -.2, .3)), m)), (1, .2, -1)); p.mano(1, 'puño' if m > .5 else 'relajada'); p.mano(-1, 'puño' if m > .5 else 'relajada')
    return cuadro
