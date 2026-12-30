# Fantasía oscura: un bosque con contraluz, niebla y una figura con capa que camina hacia la luz.
from base import *
NOMBRE, DURACION, VISTA, MUESTRAS, ACABADO, A_DOSES = 'Fantasía oscura', 5, 'AgX', 48, 'cine', False
FICHA = {'luz': '#ffb45a', 'niebla': '#c98a4a', 'hojas': '#8a3a1c'}
def armar(c):
    s = bpy.context.scene; w = s.world.node_tree.nodes['Background']; w.inputs[0].default_value = rgba('#4a3a34'); w.inputs[1].default_value = .12; s.view_settings.look = 'AgX - High Contrast'; s.view_settings.exposure = .25; cam = camara(40); r = random.Random(21); lz = c['luz']
    if hasattr(s.eevee, 'volumetric_end'): s.eevee.volumetric_end = 60; s.eevee.volumetric_tile_size = '4'
    from mathutils import noise
    alt = lambda x, y: .35 * noise.noise(Vector((x * .22, y * .22, 0))) + .1 * noise.noise(Vector((x * .9, y * .9, 3))) + .05 * max(0, abs(x) - 1.2) ** 1.3
    objeto('Suelo', [(-14 + i * .28, -5 + j * .3, alt(-14 + i * .28, -5 + j * .3)) for j in range(110) for i in range(101)], [(j * 101 + i, j * 101 + i + 1, (j + 1) * 101 + i + 1, (j + 1) * 101 + i) for j in range(109) for i in range(100)], real('#2a1a12', .9, relieve=.8, escala=6, variar=.4)); cor = real('#2b1c15', .95, relieve=1, escala=5, variar=.3)
    def arbol(x, y, g, sem):
        q = random.Random(sem); z = alt(x, y) - .2; pts = [Vector((x, y, z))]; [pts.append(pts[-1] + Vector((q.uniform(-.22, .22), q.uniform(-.1, .1), 1.5))) for _ in range(8)]; o = tubo(pts, [g * 1.7, g * 1.05, g * .95, g * .88, g * .8, g * .72, g * .62, g * .5, g * .4], cor, lados=22, sub=5)
        for v in o.data.vertices: a = math.atan2(v.co.y - y, v.co.x - x); v.co += Vector((math.cos(a), math.sin(a), 0)) * g * .16 * (noise.noise(Vector((a * 3, v.co.z * .5, sem))) + .5 * math.sin(a * 9 + v.co.z))
        for _ in range(5):
            a = q.uniform(0, TAU); tubo([(x, y, z + .5), (x + math.cos(a) * g * 1.7, y + math.sin(a) * g * 1.7, alt(x, y) + .1), (x + math.cos(a) * g * 3.4, y + math.sin(a) * g * 3.4, alt(x + math.cos(a) * g * 3.4, y + math.sin(a) * g * 3.4) - .08)], [g * .5, g * .3, .02], cor, lados=10)
        for _ in range(7):
            p_ = pts[q.randint(2, 7)]; l = q.choice((-1, 1)); L = q.uniform(1, 2.6); e = p_ + Vector((l * L, q.uniform(-.6, .6), q.uniform(.2, 1.4))); tubo([p_, p_.lerp(e, .5) + Vector((0, 0, q.uniform(-.2, .3))), e], [g * .3, g * .17, .015], cor, lados=8); [tubo([p_.lerp(e, k), p_.lerp(e, k) + Vector((l * q.uniform(.2, .6), q.uniform(-.3, .3), q.uniform(-.2, .7)))], [.03, .006], cor, lados=6, sub=1) for k in (.5, .7, .9)]
    for x, y, g in ((-1.75, .8, .3), (2.0, 1.8, .36), (-3.1, 4.2, .4), (3.4, 5.2, .42), (-1.9, 8, .34), (1.9, 9.5, .32), (-5, 7, .5), (5.4, 8, .45), (-3.3, 12, .4), (3.2, 13, .4), (-1.1, 15, .3), (1.5, 17, .3), (-6.5, 3, .5), (6.2, 3.4, .5)): arbol(x, y, g, int(x * 10 + y * 7))
    hj = [real(q, .8) for q in (c['hojas'], '#b5602a', '#5a2416')]; b_ = [[], [], []]; f_ = [[], [], []]   # hojas en el piso
    for i in range(5200): k = i % 3; x = r.gauss(0, 3.2); y = r.uniform(-3.6, 12); z = alt(x, y) + r.uniform(.01, .05); a = r.uniform(0, TAU); q = r.uniform(.03, .075); n0 = len(b_[k]); d_ = Vector((math.cos(a), math.sin(a), r.uniform(-.4, .4))) * q; e_ = Vector((-math.sin(a), math.cos(a), r.uniform(-.4, .4))) * q * .5; o_ = Vector((x, y, z)); b_[k] += [o_ - d_, o_ + e_, o_ + d_, o_ - e_]; f_[k].append((n0, n0 + 1, n0 + 2, n0 + 3))
    for k in range(3): objeto('Hojas', b_[k], f_[k], hj[k], liso=False)
    caen = [(poligono([(-.05, 0, 0), (0, .022, .01), (.05, 0, 0), (0, -.022, .01)], hj[i % 3]), Vector((r.uniform(-2, 2), r.uniform(-1.6, 4), r.uniform(0, 4))), r.uniform(0, 6), r.uniform(.35, .7)) for i in range(60)]
    for i in range(40): x = r.uniform(-3.5, 3.5); y = r.uniform(-2.6, 7); (abs(x) > .8) and [tubo([(x, y, alt(x, y)), (x + math.cos(a) * .2, y + math.sin(a) * .2, alt(x, y) + .32), (x + math.cos(a) * .5, y + math.sin(a) * .5, alt(x, y) + .2)], [(.01, .006), (.05, .005), (.004, .003)], real('#3a3a1c', .8), lados=6) for a in [TAU * q / 7 + x for q in range(7)]]
    # figura con capa
    fig = vacio('Figura'); tela = real('#3b2622', .85, relieve=.25, escala=30, variar=.06); N, F = 44, 22
    def capa(t):
        out = []
        for i in range(F + 1):
            u = i / F; z = 1.62 * (1 - u) + .06; ra = interp([(0, .13), (.08, .2), (.16, .34), (.4, .38), (1, .6)], u)
            for j in range(N): a = TAU * j / N; pl = 1 + .13 * u * math.sin(a * 9 + 1.2) + .06 * u * math.sin(a * 5); atras = max(0, math.sin(a)); out.append((math.cos(a) * ra * pl + .05 * u * math.sin(t * 3 + a * 2), math.sin(a) * ra * .78 * pl + atras * u * u * (.34 + .1 * math.sin(t * 3.4 - u * 5 + a * 3)), z + atras * u ** 3 * (.05 + .06 * math.sin(t * 3.4 - u * 5))))
        return out
    cp = normales_afuera(objeto('Capa', capa(0), [(i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j) for i in range(F) for j in range(N)], tela, fig)); cap = torno([(.02, .5), (.1, .47), (.185, .36), (.205, .22), (.185, .08), (.21, -.02), (.26, -.08)], tela, fig, (0, .02, 1.56), 36); [o_.modifiers.new('Liso', 'SUBSURF').__setattr__('render_levels', 2) for o_ in (cp, cap)]; bola(.155, (0, -.05, 1.76), real('#050303', 1), fig, (1, 1, 1.15))
    far = vacio('Farol', (.42, -.28, 1.0), fig); tubo([(.24, 0, 1.36), (.42, -.08, 1.12), (.42, -.26, 1.05)], [.085, .075, .045], tela, fig, 14); hier = real('#3a2a1c', .4, metal=.9); torno([(.09, -.34), (.095, -.32), (.07, -.3)], hier, far, lados=6); torno([(.075, -.08), (.095, -.06), (.02, .02)], hier, far, lados=6); [cilindro(.006, .006, .26, (math.cos(TAU * i / 6) * .075, math.sin(TAU * i / 6) * .075, -.19), hier, far) for i in range(6)]; bola(.042, (0, 0, -.2), plano('#ffb04a', 7), far, (1, 1, 1.4)).visible_shadow = False; lf = luz('POINT', (0, 0, 0), (0, 0, 0), '#ff9a3a', 60, .05); lf.parent = far; lf.location = (0, 0, -.2)
    tubo([(-.36, -.12, 1.95), (-.38, -.14, 1.0), (-.37, -.13, .02)], [.022, .026, .02], real('#4a3020', .8, relieve=.6), fig, 10)
    v = caja((30, 34, 12), (0, 9, 5.5)); n = Nodos('Niebla'); pv = n.n('ShaderNodeVolumePrincipled'); pv.inputs['Color'].default_value = rgba(c['niebla']); pv.inputs['Anisotropy'].default_value = .55; tc = n.n('ShaderNodeTexCoord'); nz = n.n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .35; n.une(tc.outputs['Object'], nz.inputs['Vector']); n.une(n.mate('MULTIPLY', n.mate('POWER', nz.outputs[0], 2.0), .10), pv.inputs['Density']); n.une(pv.outputs[0], n.sal.inputs[1]); v.data.materials.append(n.m)
    luz('SPOT', (1.2, 22, 9), (-.2, 0, .8), lz, 15000, .5, 60); luz('AREA', (-3, -4, 4), (0, 1, 1), '#6a94c8', 420, 3); luz('AREA', (-2.6, -2.2, 2.6), (0, 1.6, 1.2), '#8fb4e8', 130, 1.2); luz('AREA', (3, 1.5, 3.5), (0, 0, 1.2), lz, 260, .8); bola(1.0, (1.0, 26, 6.5), plano('#ffd08a', 2.5))
    brasas = [(bola(r.uniform(.004, .009), m=plano('#ff9a3a', 5), det=6), Vector((r.uniform(-1.6, 1.6), r.uniform(-2, 3), r.uniform(.1, 3))), r.uniform(0, 6)) for _ in range(70)]
    def cuadro(t, d):
        for o, p_, k, vel in caen: z = (p_.z - t * vel) % 4; o.location = (p_.x + .25 * math.sin(t * 1.3 + k), p_.y, z); o.rotation_euler = (t * 2 + k, t * 1.4 + k, k)
        for o, p_, k in brasas: o.location = p_ + Vector((.15 * math.sin(t + k), 0, (t * .16 + k * .1) % .8))
        y = 1.3 + t * .34; paso = t * 5.2; fig.location = (0, y, alt(0, y) + .025 * abs(math.sin(paso))); fig.rotation_euler = (.02, .018 * math.sin(paso), math.pi + .04 * math.sin(paso * .5)); cambiar(cp, capa(t)); far.rotation_euler = (.14 * math.sin(paso * .5 + 1), .1 * math.sin(paso * .5), 0); lf.data.energy = 60 * (1 + .1 * math.sin(t * 17) + .07 * math.sin(t * 29))
        if t < 2.7: k = suave(0, 2.7, t); fig.rotation_euler.z = math.pi; cam.data.lens = 34; mirar(cam, (-.5 + .25 * k, -2.7 + .5 * k, .75 + .1 * k), (.0, 3, 1.75)); enfoque(cam, 4.4, 2.8)
        else: k = suave(2.7, d, t); fig.location.y = 1.6 + (t - 2.7) * .2; fig.rotation_euler.z = -.35; cam.data.lens = 60; mirar(cam, (-.75 + .2 * k, -1.2, 1.25), (.1, 1.6, 1.42)); enfoque(cam, 2.9, 1.8)
    return cuadro
