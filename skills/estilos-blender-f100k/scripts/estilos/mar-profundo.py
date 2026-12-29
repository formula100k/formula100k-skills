# Ilustración plana explicada: «Imagina esto…» bajo el mar. Una criatura enorme y tú, muy pequeña, delante de ella.
from base import *
NOMBRE, DURACION = 'Ilustración plana explicada', 5
FICHA = {'claro': '#1f8fa3', 'medio': '#0c4a63', 'fondo': '#04182b', 'acento': '#ff5a4a', 'traje': '#ffb52e'}
def armar(c):
    poner_luz(-.25, -.3, .9); cam = camara(40); telon(cam, [(0, c['fondo']), (.35, mezcla(c['fondo'], c['medio'], .7)), (.72, c['medio']), (1, c['claro'])], 300); r = random.Random(5)
    def rayo_mat(col, k): n = Nodos('Rayo'); mx = n.n('ShaderNodeMixShader'); tc = n.n('ShaderNodeTexCoord'); sp = n.n('ShaderNodeSeparateXYZ'); n.une(tc.outputs['Window'], sp.inputs[0]); n.une(n.mate('MULTIPLY', n.mate('POWER', sp.outputs[1], 2.2), k), mx.inputs[0]); n.une(n.n('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); n.une(n.emite(col), mx.inputs[2]); m = n.fin(mx.outputs[0]); m.surface_render_method = 'BLENDED'; return m
    rm = rayo_mat('#8fe6e0', .3); rayos = [(poligono([(-.5 - i % 3 * .3, 0, 0), (.5 + i % 2 * .4, 0, 0), (3.4 + i % 3, 0, -34), (-2.6 - i % 2, 0, -34)], rm, None, (-5 + i * 2.8, 26 + i % 3, 27)), i) for i in range(8)]
    ros = [tinta(mezcla('#0f3d52', c['medio'], k), mezcla('#071f33', c['medio'], k)) for k in (0, .35, .65)]
    for k, (y, n_) in enumerate(((3, 7), (12, 9), (22, 9))): [roca((r.uniform(1.6, 4), 2, r.uniform(1.5, 5) * (1 + k * .4)), ros[k], i + k * 20, None, ((-1) ** i * r.uniform(2.2 + k * 1.6, 6 + k * 3), y, -3.4)) for i in range(n_)]
    algas = []
    for i in range(16): x = (-1) ** i * r.uniform(1.2, 3.0); y = r.uniform(.5, 4); h = r.uniform(1, 2.6); algas.append((tubo([(0, 0, h * k / 8) for k in range(9)], [(.05 + .05 * math.sin(math.pi * k / 8), .01) for k in range(9)], tinta('#1f7a6a', '#0c4a50'), None, 6, loc=(x, y, -3.1), sub=1), h, r.uniform(0, 6)))
    # ballena: cuerpo por secciones, panza clara con pliegues
    bal = vacio('Ballena', (0, 9, 0)); arr = tinta('#3f7f96', '#1c4a66', media='#2f6880', corte=.25); pan = tinta('#d8efe6', '#7fb4ba'); L, N = 40, 36
    def cuerpo(t):
        out = []
        for i in range(L + 1):
            u = i / L; x = 5.2 - u * 10.4; ra = interp([(0, .12), (.06, .95), (.2, 1.6), (.4, 1.75), (.62, 1.2), (.84, .42), (.97, .16), (1, .1)], u); o = .42 * math.sin(t * 1.5 - u * 3.2) * u ** 1.6 * 1.6
            for j in range(N): a = TAU * j / N; ab = 1.12 if math.sin(a) < 0 and u < .55 else 1; out.append((x, math.cos(a) * ra * .95, math.sin(a) * ra * .82 * ab + o - .1))
        return out
    cu = objeto('Cuerpo', cuerpo(0), [(i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j) for i in range(L) for j in range(N)], arr, bal); normales_afuera(cu); cu.data.materials.append(pan)
    for p_ in cu.data.polygons: q = sum((cu.data.vertices[v].co for v in p_.vertices), Vector()) / len(p_.vertices); p_.material_index = int(q.x > -1.6 and q.z < -.28 - .1 * math.sin(q.x * 1.2) + .12 * (5 - q.x) * -.3)
    pl = [tubo([(x, -math.sqrt(max(.01, 1 - z * z)) * interp([(-1.5, 1.35), (0, 1.6), (2, 1.6), (4, 1.1), (5, .3)], x) * 1.0, -.1 + z * 1.45 * interp([(-1.5, .75), (1, 1), (3.5, .95), (5, .2)], x)) for x in [-1.3 + k * .7 for k in range(9)]], [.018] * 9, plano('#8fbcc0'), bal, 6) for z in (-.42, -.56, -.69, -.8, -.9)]
    ojo = vacio('Ojo', (3.35, -1.44, .12), bal); bola(.2, (0, .06, 0), plano('#1c4a66'), ojo, (1.2, .4, .9)); bola(.13, (0, 0, 0), plano('#0a1420'), ojo, (1, .5, 1)); bola(.04, (.04, -.07, .05), plano('#ffffff'), ojo); tubo([(4.95, -.42, -.28), (4.2, -1.16, -.42), (3.4, -1.45, -.5), (2.7, -1.64, -.32)], [.02, .03, .03, .012], plano('#143a52'), bal, 6)
    alt = []
    for l in (-1, 1): h = vacio('Aleta', (1.6, l * 1.35, -.75), bal); normales_afuera(objeto('Aleta', [(.5, 0, 0), (-.5, 0, 0), (-1.5, l * .9, -.75), (-2.1, l * 1.5, -1.3), (-1.3, l * 1.2, -1.2), (.0, l * .5, -.6), (0, 0, .12)], [(0, 6, 5), (6, 2, 5), (6, 1, 2), (5, 2, 4), (2, 3, 4)], arr, h, liso=False)); alt.append((h, l))
    cola = vacio('Cola', (-5.1, 0, 0), bal); [objeto('Lobulo', [(.35, 0, 0), (-.4, l * 1.0, .1), (-1.25, l * 2.0, .05), (-.95, l * .9, 0), (-.6, 0, 0)], [(0, 1, 3, 4), (1, 2, 3)], tinta('#3f7f96', '#2a5f78'), cola, liso=False) for l in (-1, 1)]
    # buza: frente a ella, con linterna
    bz = vacio('Buza', (0, 0, 0)); tj = tinta(c['traje'], '#c06a1e'); neg = tinta('#23364a', '#101c2c'); tubo([(0, 0, .16), (0, 0, 0), (-.0, 0, -.2)], [.075, .095, .07], neg, bz, 18); bola(.095, (0, 0, .28), tinta('#ffd2b0', '#d9916f'), bz, (1, 1, 1.08)); bola(.102, (0, .02, .3), tinta('#5a2f3a', '#3a1c2c'), bz, (1, 1, 1.05)); caja((.14, .07, .07), (0, -.085, .29), tinta('#8fe8f0', '#4ab0c4'), bz, .02); cola_p = tubo([(0, .08, .34), (.02, .18, .44), (.08, .24, .56)], [.035, .045, .006], tinta('#5a2f3a', '#3a1c2c'), bz, 12); [tubo([(l * .045, .1, .15), (l * .045, .1, 0), (l * .045, .1, -.16)], [.02, .045, .045], tj, bz, 16) for l in (-1, 1)]; pat = []
    for l in (-1, 1):
        h = vacio('Pierna', (l * .045, 0, -.2), bz); tubo([(0, 0, .02), (0, 0, -.16), (0, .01, -.34)], [.05, .042, .028], neg, h, 14); a = vacio('Aleta', (0, .01, -.34), h); normales_afuera(caja((.11, .02, .26), (0, 0, -.13), tj, a, .008)); pat.append((h, a, l)); tubo([(l * .08, 0, .12), (l * .17, -.03, .0), (l * (.14 if l < 0 else .2), -.12, .02 if l < 0 else .1)], [.032, .028, .022], neg, bz, 12)
    ha = objeto('Haz', [(.2, -.12, .1), (3.4, 5.2, 1.6), (3.4, 5.2, .1)], [(0, 1, 2)], None, bz, liso=False); n = Nodos('Haz'); mx = n.n('ShaderNodeMixShader'); mx.inputs[0].default_value = .22; n.une(n.n('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); n.une(n.emite('#fff2b8'), mx.inputs[2]); hm = n.fin(mx.outputs[0]); hm.surface_render_method = 'BLENDED'; ha.data.materials.append(hm); ha.hide_render = True
    burb = [(contorno(bola(1, m=plano('#5fb8c4'), det=14), .0) , r.uniform(-.1, .1), r.random(), r.uniform(.008, .024)) for _ in range(26)]; nieve = [(bola(r.uniform(.006, .02), m=plano('#9fd8d8'), det=6), Vector((r.uniform(-3, 3), r.uniform(-1.5, 6), r.uniform(-3, 4))), r.uniform(0, 6)) for _ in range(120)]
    peces = [(objeto('Pez', [(.16, 0, 0), (.05, 0, .06), (-.1, 0, 0), (-.2, 0, .07), (-.2, 0, -.07), (.05, 0, -.06)], [(0, 1, 2, 5), (2, 3, 4)], plano(c['acento'] if i % 9 == 0 else '#5fb0b8')), r.uniform(-.8, .8), r.uniform(-.5, .5), r.uniform(-.8, .8), r.uniform(0, 6)) for i in range(34)]
    anillos = []
    for i in range(4): o = objeto('Onda', [(0, 0, 0)] * 48, [(k, k + 1, k + 25, k + 24) for k in range(23)], plano(c['acento']), liso=False); anillos.append(o)
    def cuadro(t, d):
        T = math.floor(t * 12) / 12
        for o, i in rayos: o.rotation_euler = (0, .28 + .05 * math.sin(t * .6 + i), 0)
        for o, h, k in algas: o.rotation_euler = (0, .16 * math.sin(t * 1.1 + k), 0)
        cambiar(cu, cuerpo(t)); cola.location.z = .42 * math.sin(t * 1.5 - 3.2) * 1.6 - .1; cola.rotation_euler = (0, -.5 * math.cos(t * 1.5 - 3.2), 0); [setattr(h, 'rotation_euler', (l * (.2 + .25 * math.sin(t * 1.4)), 0, 0)) for h, l in alt]
        for o, p_, k in nieve: o.location = p_ + Vector((.15 * math.sin(t * .5 + k), 0, -t * .06))
        for i, (o, x, y, z, k) in enumerate(peces): o.location = (-2.6 + t * .75 + x, 4 + y, 2.55 + z * .5 + .06 * math.sin(t * 3 + k)); o.rotation_euler = (0, 0, .35 * math.sin(T * 12 + k))
        for o in anillos: o.hide_render = True
        if t < 2.6:   # plano 1: baja y todavía no la ve
            k = suave(0, 2.6, t); bal.location = (lerp(-9.5, -2.0, k), 10, -.3); cam.data.lens = 34; mirar(cam, (0, -4.4 + .4 * k, .3), (0, 2, .15)); bz.location = (.35 - .1 * k, 0, 1.15 - .55 * k); bz.rotation_euler = (.35, 0, .5 + .2 * math.sin(t)); bz.scale = (1.5,) * 3
        else:   # plano 2: frente al ojo
            k = suave(2.6, d, t); bal.location = (lerp(-3.6, -2.6, k), 3.6, .35); cam.data.lens = 36; mirar(cam, (lerp(.15, .3, k), -3.6, .15), (.3, 2, .3)); bz.location = (-.35 + .05 * math.sin(t), 0, -.75 + .05 * math.sin(t * 1.4)); bz.rotation_euler = (.1, 0, math.pi + .35); bz.scale = (1.5,) * 3
            for i, o in enumerate(anillos):
                q = (t - 3.1) * 1.1 - i * .3
                if 0 < q < 1.4: R_ = .25 + q * 1.0; g = .035 * (1 - q / 1.4); cambiar(o, [(.72 + math.cos(-2.6 + 1.0 * j / 23) * (R_ + e), 1.6, .3 + math.sin(-2.6 + 1.0 * j / 23) * (R_ + e)) for e in (0, g) for j in range(24)]); o.hide_render = False
        for h, a, l in pat: q = math.sin(t * 5 + (0 if l > 0 else math.pi)); h.rotation_euler = (.35 * q, 0, 0); a.rotation_euler = (.4 * math.sin(t * 5 + (0 if l > 0 else math.pi) - .9), 0, 0)
        for o, x, q, e in burb: v = (q + t * .35) % 1; o.location = (bz.location.x + x + .05 * math.sin(v * 14 + q * 9), -.1, bz.location.z + .45 + v * 2.4); o.scale = (e * (1 + v),) * 3
    return cuadro
