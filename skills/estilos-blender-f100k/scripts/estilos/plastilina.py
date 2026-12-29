# Sketch de plastilina: dos personajes conversan, con huellas en el material, bocas que cambian y movimiento a saltos.
from base import *
NOMBRE, DURACION, VISTA, MUESTRAS = 'Sketch de plastilina', 5, 'AgX', 32
FICHA = {'a': dict(piel='#d98f63', pelo='#3a2320', ropa='#f2b53a', tipo='mono'), 'b': dict(piel='#7fbf9a', pelo='#d8402f', ropa='#2f5fa8', tipo='gorro'), 'pared': '#b5533c'}
def armar(c):
    s = bpy.context.scene; w = s.world.node_tree.nodes['Background']; w.inputs[0].default_value = rgba('#6a4a50'); w.inputs[1].default_value = .5; s.view_settings.look = 'AgX - Medium High Contrast'; cam = camara(60); r = random.Random(6)
    bar = lambda col, e=9, f=.38: real(col, .5, relieve=f, escala=e, sub=.1, variar=.06)
    def masa(o, k=.05, e=3.0, sem=0):   # abolla la pieza como hecha a mano
        from mathutils import noise
        for v in o.data.vertices: v.co += v.co.normalized() * noise.noise(v.co * e + Vector((sem, 0, 0))) * k * v.co.length if v.co.length > 0 else v.co
        return o
    caja((9, .2, 6), (0, 1.9, 1.4), bar(c['pared'], 3)); [caja((.12, .1, 6), (-3 + i * .42, 1.78, 1.4), bar('#8f3d30', 4), None, .04) for i in range(16)]; caja((9, 5, .2), (0, 0, -1.0), bar('#5a3a34', 3))
    masa(caja((3.4, 1.0, .14), (0, -.72, .12), bar('#e8c79a', 5), None, .06), .01)
    for x in (-1.0, 1.0): masa(caja((1.15, .35, 1.5), (x, .75, .55), bar('#3f7a6a', 4), None, .16), .02)
    for x in (-.95, .95): torno([(.02, .34), (.1, .3), (.24, .02), (.22, 0), (.03, .22)], bar('#f4e3c0', 6), None, (x, .3, 2.55), 28); cilindro(.012, .012, 2, (x, .3, 3.8), real('#222222')); bola(.07, (x, .3, 2.6), real('#ffe2a0', .5, emite=9)); luz('POINT', (x, .1, 2.45), (x, 0, 0), '#ffce8a', 26, .15)
    def persona(f, x, lado):
        g = vacio('Persona', (x, 0, .1)); P, H, R = bar(f['piel']), bar(f['pelo'], 7, .5), bar(f['ropa'], 12, .5); masa(torno([(.05, -.2), (.42, -.18), (.47, .1), (.4, .45), (.24, .68), (.1, .74)], R, g, (0, .1, 0), 40), .03, 3, x); masa(torno([(.13, -.05), (.17, 0), (.17, .06), (.12, .1)], R, g, (0, .08, .74), 28), .03)
        cab = vacio('Cabeza', (0, .05, .84), g); masa(bola(.36, (0, 0, .34), P, cab, (1, .95, 1.12), 48), .06, 3, x * 3); masa(bola(.085, (0, -.38, .3), P, cab, (1, 1.1, 1.2), 24), .08, 6); [masa(bola(.08, (l * .365, .02, .34), P, cab, (.6, .8, 1.2), 20), .08, 5) for l in (-1, 1)]
        ojos = []
        for l in (-1, 1): bola(.1, (l * .135, -.285, .46), real('#fffaf0', .25), cab, (1, .7, 1.1), 28); pu = bola(.043, (l * .135, -.352, .46), real('#1c1218', .15), cab, (1, .5, 1), 20); pa = bola(.108, (l * .135, -.28, .47), P, cab, (1, .74, 1.12), 28); ce = masa(tubo([(l * .06, -.35, .63), (l * .14, -.37, .66), (l * .22, -.32, .62)], [.018, .026, .014], H, cab, 10), .03); ojos.append((pu, pa, ce, l))
        if f['tipo'] == 'mono':
            masa(bola(.385, (0, .07, .42), H, cab, (1, .95, 1.1), 40), .05, 4); masa(bola(.16, (0, .12, .93), H, cab, (1.1, 1, .9), 28), .12, 6); [masa(tubo([(q * .28, -.12, .8), (q * .33, -.3, .7), (q * .4 + .04, -.31, .62)], [.05, .055, .012], H, cab, 12), .05, 8) for q in (-.72, -.36, 0, .36, .72)]; [bola(.035, (l * .38, -.02, .2), real('#f4d060', .3, metal=.6), cab) for l in (-1, 1)]
            cara_corte = 0
        else: masa(torno([(.4, 0), (.42, .06), (.4, .13), (.37, .14), (.33, .3), (.2, .42), (.02, .46)], H, cab, (0, .02, .56), 40), .04, 4); masa(bola(.09, (0, .02, 1.06), bar('#fff0d8'), cab, det=24), .12, 7); masa(tubo([(-.13, -.37, .21), (-.05, -.42, .23), (0, -.415, .215), (.05, -.42, .23), (.13, -.37, .21)], [.012, .035, .03, .035, .012], bar('#5a3a2c', 14, .7), cab, 12), .04)
        bocas = {}; ros = real('#7a1f28', .5)
        for k, (a, b) in {'m': (.09, .012), 'a': (.085, .075), 'o': (.045, .055), 'e': (.11, .035)}.items():
            q = [bola(1, (0, -.318, .135), ros, cab, (a, .035, b), 24), masa(tubo([(math.cos(TAU * i / 16) * (a + .012), -.335 + .02 * abs(math.cos(TAU * i / 16)), .135 + math.sin(TAU * i / 16) * (b + .012)) for i in range(17)], [.017] * 17, P, cab, 8, sub=1), 0)]
            if k in 'ae': q.append(caja((a * 1.1, .02, .022), (0, -.35, .135 + b * .62), real('#fffaf0', .3), cab, .006))
            bocas[k] = q
        man = []
        for l in (-1, 1):
            h = vacio('Mano', (l * .36, -.5, .16), g); masa(bola(.1, (0, 0, 0), P, h, (1, 1.05, .8), 24), .08, 6); [masa(bola(.04, ((i - 1) * .06, -.095, .0), P, h, (.9, 1.2, .9), 14), .05) for i in range(3)]; br = tubo([(l * .36, .05, .52), (l * .5, -.12, .3), (l * .36, -.42, .17)], [.11, .1, .075], R, g, 16); man.append((h, br, l))
        return dict(g=g, cab=cab, ojos=ojos, bocas=bocas, man=man)
    A = persona(c['a'], -.72, 1); B = persona(c['b'], .72, -1)
    for x, col in ((-.35, '#fff0dc'), (.4, '#d8e8f4')): masa(torno([(.05, 0), (.09, .02), (.1, .15), (.085, .15), (.07, .05), (.01, .04)], bar(col, 9), None, (x, -.86, .19), 28), .02)
    masa(torno([(.02, 0), (.2, .01), (.21, .03), (.02, .03)], bar('#fff0dc'), None, (0, -.7, .19), 32), .02); [masa(bola(.055, (math.cos(i * 2.1) * .07, -.7 + math.sin(i * 2.1) * .06, .25), bar('#c9803f', 14), None, (1, 1, .7), 18), .1, 9) for i in range(3)]
    luz('AREA', (-2.4, -3.0, 3.2), (0, 0, 1), '#ffe0b8', 210, 1.6); luz('AREA', (3, -.6, 2.4), (0, 0, 1.1), '#7fb0ff', 80, 1.6); luz('AREA', (0, 1.6, 3.4), (0, 0, 1), '#ffb07a', 110, 1.4)
    habla = 'maeoaemoaeamoeaaemoe'
    def cuadro(t, d):
        T = math.floor(t * 12) / 12; f = int(t * 12); j = random.Random(f); v = 0 if t < 1.7 else 1 if t < 3.4 else 2
        for q, (X, turno) in enumerate(((A, v == 0 or v == 2 and t < 4.1), (B, v == 1 or v == 2 and t >= 4.1))):
            b = habla[(f + q * 5) % len(habla)] if turno else 'm'
            for k, l in X['bocas'].items(): [setattr(o, 'hide_render', k != b) for o in l]
            l = 1 if q == 0 else -1; hab = math.sin(T * 7 + q) if turno else 0; X['g'].rotation_euler = (.02 * hab, 0, l * .42 + j.uniform(-.008, .008)); X['cab'].rotation_euler = (.05 * hab + j.uniform(-.012, .012), .07 * math.sin(T * 3 + q) * (1 if turno else .3), l * .1 + .07 * hab)
            par = (f + q * 9) % 26 in (0, 1); sor = (q == 1 and v == 0 and t > 1.1) or (q == 0 and v == 1 and t > 2.7)
            for pu, pa, ce, s_ in X['ojos']: pa.hide_render = not par; pu.location.x = s_ * .135 + l * .032; ce.location.z = (.05 if sor else .02 * hab) + (.0)
            for h, br, s_ in X['man']: up = max(0, math.sin(T * 5 + s_)) * .2 if turno else 0; h.location.z = .16 + up; h.rotation_euler = (-up * 2, 0, 0); br.rotation_euler = (up * .35, 0, 0)
        k = [suave(0, 1.7, t), suave(1.7, 3.4, t), suave(3.4, d, t)][v]
        if v == 0: cam.data.lens = 62; mirar(cam, (.62, -2.75 + .12 * k, 1.32), (-.62, 0, 1.12)); enfoque(cam, 3.0, 1.4)
        elif v == 1: cam.data.lens = 62; mirar(cam, (-.62, -2.75 + .12 * k, 1.32), (.62, 0, 1.16)); enfoque(cam, 3.0, 1.4)
        else: cam.data.lens = 47; mirar(cam, (.0, -4.6 + .2 * k, 1.35), (0, 0, 1.02)); enfoque(cam, 4.5, 2.2)
    return cuadro
