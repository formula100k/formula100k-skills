# Personaje de bloques: muñeco de cubos con luz de verdad que cambia de cara con corte seco. Ideal para «antes y ahora».
from base import *
NOMBRE, DURACION, VISTA, MUESTRAS, A_DOSES = 'Personaje de bloques', 5, 'AgX', 32, False
FICHA = {'piel': '#f2c9a4', 'pelo': '#5a3424', 'ropa': '#6b4fd8', 'pared': '#f0a35e', 'mesa': '#a8683c', 'acento': '#2fb8a0'}
def armar(c):
    s = bpy.context.scene; s.world.node_tree.nodes['Background'].inputs[0].default_value = rgba('#5a4a5a'); s.world.node_tree.nodes['Background'].inputs[1].default_value = .55; s.view_settings.look = 'AgX - Medium High Contrast'; cam = camara(50)
    P = real(c['piel'], .55, sub=.08); H = real(c['pelo'], .6); R = real(c['ropa'], .6, relieve=.15, escala=90); W = real(c['pared'], .9, relieve=.1, escala=40); M = real(c['mesa'], .42, variar=.18, escala=3); K = plano('#1d1420'); r = random.Random(3)
    caja((9, .2, 6), (0, 2.6, 2), W); caja((9, 6, .2), (0, 0, -1.2), M); caja((3.6, 1.5, .12), (0, -1.0, .55), M, None, .03)
    # pared: repisa, libros, planta, cuadro y ventana con persiana
    caja((1.9, .4, .07), (-1.35, 2.35, 2.05), M, None, .015); x = -2.2
    for i in range(12): w = r.uniform(.07, .13); h = r.uniform(.3, .5); caja((w, .28, h), (x + w / 2, 2.33, 2.09 + h / 2), real(r.choice(['#e85d4a', '#2f7fb8', '#f4d06a', '#3a9a7a', '#f6eee0']), .7), None, .012); x += w + .008
    caja((.95, .06, 1.15), (1.55, 2.47, 2.35), real('#fff4e0', .8), None, .02); caja((.8, .07, 1.0), (1.55, 2.45, 2.35), real(c['acento'], .8), None, .01); caja((.38, .09, .38), (1.55, 2.42, 2.3), real('#ffd35a', .7), None, .03)
    mac = (1.35, -.75, .61); caja((.3, .3, .3), (mac[0], mac[1], mac[2] + .15), real('#f6eee0', .6), None, .03)
    for i in range(9): caja((.1, .1, r.uniform(.2, .42)), (mac[0] + r.uniform(-.1, .1), mac[1] + r.uniform(-.1, .1), mac[2] + .42), real(r.choice(['#3fa35c', '#2f8a4e', '#63bf6a']), .7), None, .02, (r.uniform(-.5, .5), r.uniform(-.5, .5), 0))
    # muñeco
    g = vacio('Muneco', (0, 0, .0)); caja((1.0, .62, 1.15), (0, 0, .62), R, g, .1); caja((.34, .3, .12), (0, 0, 1.24), P, g, .03); cab = vacio('Cabeza', (0, 0, 1.28), g); caja((.98, .92, .9), (0, 0, .47), P, cab, .14)
    caja((1.08, 1.0, .3), (0, .03, .9), H, cab, .1); caja((1.08, .4, .62), (0, .34, .62), H, cab, .08); [caja((.3, .14, .2), (q, -.47, .82 + z), H, cab, .05, (0, a, 0)) for q, z, a in ((-.34, 0, .1), (-.02, .02, -.08), (.32, -.01, .12))]; [caja((.12, .2, .24), (l * .53, 0, .42), P, cab, .05) for l in (-1, 1)]
    caja((.18, .06, .16), (.24, -.335, .86), real('#ffd35a', .5), g, .03); brz = {}
    for l in (-1, 1): h = vacio('Hombro', (l * .62, 0, 1.0), g); caja((.27, .3, .6), (0, 0, -.22), R, h, .07); k = vacio('Codo', (0, 0, -.5), h); caja((.25, .28, .42), (0, 0, -.14), R, k, .07); caja((.24, .26, .22), (0, 0, -.42), P, k, .07); brz[l] = (h, k)
    # caras: dibujos planos que se cambian con corte seco
    def arco(x, z, w, a, g_=.035, n=14): return objeto('Trazo', [(x + (-1 + 2 * i / n) * w, -.472, z + a * (1 - (-1 + 2 * i / n) ** 2) + q * g_ / 2) for q in (-1, 1) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], K, cab, liso=False)
    def ov(x, z, a, b, m=K, y=-.473): return poligono([(x + math.cos(TAU * i / 28) * a, y, z + math.sin(TAU * i / 28) * b) for i in range(28)], m, cab)
    rub = plano('#f0907e'); caras = {
        'cansado': [arco(-.21, .46, .11, -.035), arco(.21, .46, .11, -.035), arco(0, .2, .1, .035), arco(-.21, .62, .1, .02, .03), arco(.21, .62, .1, .02, .03)],
        'sorpresa': [ov(-.21, .48, .075, .1), ov(.21, .48, .075, .1), ov(-.185, .52, .026, .032, plano('#ffffff'), -.476), ov(.235, .52, .026, .032, plano('#ffffff'), -.476), ov(0, .2, .06, .08), arco(-.21, .68, .1, .035, .035), arco(.21, .68, .1, .035, .035)],
        'feliz': [arco(-.21, .45, .11, .09, .045), arco(.21, .45, .11, .09, .045), poligono([(-.17, -.473, .27)] + [(-.17 + .34 * i / 14, -.473, .27 - .16 * math.sin(math.pi * i / 14) ** .7) for i in range(1, 14)] + [(.17, -.473, .27)], plano('#7a1f2c'), cab), poligono([(-.14, -.476, .265), (.14, -.476, .265), (.125, -.476, .225), (-.125, -.476, .225)], plano('#ffffff'), cab), ov(-.36, .3, .075, .045, rub), ov(.36, .3, .075, .045, rub)]}
    # objetos de la historia
    pap = [caja((.5, .36, .03), (r.uniform(-.06, .06), -1.05 + r.uniform(-.05, .05), .63 + i * .032), real(r.choice(['#fbf6ea', '#f1e8d6', '#ffffff']), .85), None, .004, (0, 0, r.uniform(-.25, .25))) for i in range(13)]; [setattr(o.location, 'x', o.location.x - .82) for o in pap]
    tel = vacio('Celular', (0, -1.0, .62)); caja((.34, .05, .6), (0, 0, .3), real('#20202c', .25), tel, .035); pant = caja((.29, .01, .52), (0, .028, .3), real('#8fe8ff', .4, emite=2.0), tel, .01); lz = luz('AREA', (0, -.75, 1.15), (0, 0, 1.7), '#8fe8ff', 0, .5)
    cajas = [caja((.42, .4, .36), p_, real('#d9a066', .8, relieve=.1, escala=30), None, .015, (0, 0, a)) for p_, a in (((-.72, -1.05, .8), .1), ((-.74, -1.03, 1.17), -.12), ((.74, -1.1, .8), -.15), ((-.7, -1.05, 1.54), .2), ((.72, -1.08, 1.17), .08))]; cinta = [caja((.44, .1, .03), (0, 0, .172), real(c['acento'], .6), o, .004) for o in cajas]
    luz('AREA', (-2.6, -2.8, 4.2), (0, 0, 1.2), '#ffe2bd', 330, 1.8); luz('AREA', (3.0, -1.0, 2.4), (0, 0, 1.4), '#8fa8ff', 90, 2); luz('SPOT', (1.8, 2.0, 4.4), (0, 0, 1.6), '#ffb27a', 420, .3, 70)
    n = 0; barras = [caja((2.2, .05, .13), (-3.0, -.6, 1.6 + i * .24), real('#222222'), None, 0) for i in range(8)]; [setattr(o, 'visible_camera', False) for o in barras]; luz('SPOT', (-6, -2.4, 3.6), (.2, 2.5, 1.9), '#ffcf8a', 1500, .05, 40)
    enfoque(cam, 4.4, 1.6)
    def cuadro(t, d):
        i = 0 if t < 1.6 else 1 if t < 2.7 else 2; ver = lambda l, v: [setattr(o, 'hide_render', not v) for o in l]
        for k, l in caras.items(): ver(l, k == ('cansado', 'sorpresa', 'feliz')[i])
        ver(pap, i == 0); ver(tel.children, i > 0); T = math.floor(t * 12) / 12; [h.__setattr__('hide_render', not (i == 2 and t > 2.9 + .28 * k)) or cinta[k].__setattr__('hide_render', h.hide_render) for k, h in enumerate(cajas)]
        for k, h in enumerate(cajas): q = suave(2.9 + .28 * k, 3.12 + .28 * k, t); h.location.z = [.8, 1.17, .8, 1.54, 1.17][k] + (1 - q) * .8
        lz.data.energy = 0 if i == 0 else 3.5; a = [(-.15, -4.6, 1.75), (.3, -4.0, 1.72), (0, -5.2, 1.85)][i]; e = [(0, 1.6), (1.6, 2.7), (2.7, d)][i]; u = suave(*e, t); mirar(cam, (a[0] + .12 * u, a[1] + .25 * u, a[2]), (0, 0, 1.42)); res = math.sin(t * 2.4) * .008; g.location.z = res
        if i == 0: cab.rotation_euler = (.17 + .02 * math.sin(t * 2), 0, .16); g.rotation_euler = (.05, 0, 0); brz[1][0].rotation_euler = (-.75, -.15, 0); brz[1][1].rotation_euler = (-1.0, .5, 0); brz[-1][0].rotation_euler = (-.75, .1, 0); brz[-1][1].rotation_euler = (-.75, 0, 0)
        elif i == 1: k = suave(1.6, 1.78, t); cab.rotation_euler = (.1 - .12 * k, 0, 0); g.rotation_euler = (0, 0, 0); [(brz[l][0].__setattr__('rotation_euler', (-.8, l * -.05, 0)), brz[l][1].__setattr__('rotation_euler', (-1.2, l * .75, 0))) for l in (-1, 1)]; tel.location = (0, -.92, .84); tel.rotation_euler = (-.25, 0, 0)
        else:
            k = suave(2.7, 3.05, t); sal = abs(math.sin((t - 2.7) * 5.2)) * .055; g.location.z = sal; cab.rotation_euler = (-.08, .06 * math.sin(t * 5.2), 0); tel.location = (.3, -1.05, .62); tel.rotation_euler = (-.3, 0, .3); [(brz[l][0].__setattr__('rotation_euler', (-.35 - .5 * k, l * -1.75 * k, 0)), brz[l][1].__setattr__('rotation_euler', (-.2, l * -1.0 * k, 0))) for l in (-1, 1)]
    return cuadro
