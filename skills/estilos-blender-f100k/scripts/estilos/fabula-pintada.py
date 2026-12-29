# Fábula pintada: azul petróleo y una luz dorada. Un estudio de noche, polvo de luz y una idea que se enciende.
from base import *
NOMBRE, DURACION, VISTA, MUESTRAS, ACABADO, A_DOSES = 'Fábula pintada', 5, 'AgX', 48, 'pintura', False
FICHA = {'noche': '#0f4a55', 'luz': '#ffb347'}
def armar(c):
    s = bpy.context.scene; w = s.world.node_tree.nodes['Background']; w.inputs[0].default_value = rgba(c['noche']); w.inputs[1].default_value = .6; s.view_settings.look = 'AgX - High Contrast'; s.view_settings.exposure = .75; cam = camara(35); r = random.Random(4); lz = c['luz']
    if hasattr(s.eevee, 'volumetric_end'): s.eevee.volumetric_end = 30
    mad = real('#6a3f28', .55, variar=.35, escala=4, relieve=.3); osc = real('#12333a', .85, variar=.3, escala=2); par = real('#1c5560', .95, variar=.3, escala=1.4, relieve=.3); oro = real('#e0a040', .3, metal=.9)
    caja((9, .3, 7), (0, 3.2, 3), par); caja((.3, 9, 7), (-3.6, 0, 3), par); caja((.3, 9, 7), (3.6, 0, 3), par); caja((9, 9, .2), (0, 0, -.1), real('#2c2a2a', .6, variar=.4, escala=3))
    # ventana en arco con luna
    arco = [(-1.0, 1.0), (1.0, 1.0)] + [(math.cos(math.pi * i / 20) * 1.0, 3.4 + math.sin(math.pi * i / 20) * 1.0) for i in range(21)]; poligono([(x, 3.03, z) for x, z in arco], plano('#2f8f96', 1.1)); bola(.36, (.38, 3.0, 3.55), plano('#fff0c8', 3), None, (1, .03, 1)); [bola(r.uniform(.2, .36), (r.uniform(-.35, .35), 3.01, r.uniform(1.4, 2.8)), plano('#3fa3a4', 1), None, (1.6, .01, .35), 20) for _ in range(7)]
    tubo([(-1.0, 3.0, 1.0)] + [(-math.cos(math.pi * i / 20), 3.0, 3.4 + math.sin(math.pi * i / 20)) for i in range(21)] + [(1.0, 3.0, 1.0), (-1.0, 3.0, 1.0)], [.07] * 24, mad, lados=8, sub=1); caja((.06, .06, 3.4), (0, 2.98, 2.7), mad); [caja((2, .06, .06), (0, 2.98, z), mad) for z in (1.9, 2.8, 3.6)]
    # libreros a los lados
    for l in (-1, 1):
        for z in range(6): caja((1.5, .5, .06), (l * 2.3, 2.8, .4 + z * .75), mad, None, .01); x = l * 2.3 - .7
        for z in range(5):
            x = l * 2.3 - .7
            while x < l * 2.3 + .6: q = r.uniform(.05, .13); h = r.uniform(.4, .62); caja((q, .34, h), (x + q / 2, 2.75, .43 + z * .75 + h / 2), real(r.choice(['#7a2f2a', '#1f5a5c', '#b5793a', '#3a2f3f', '#8a5a34', '#24464a']), .8), None, .008, (0, r.uniform(-.05, .05), 0)); x += q + .006
    # escritorio, libros, lámpara, tintero y esfera
    caja((2.9, 1.15, .1), (0, .1, 1.0), mad, None, .03); [caja((.12, .12, 1), (x, y, .5), mad, None, .02) for x in (-1.3, 1.3) for y in (-.35, .55)]
    for i, (q, a) in enumerate(((.5, .1), (.46, -.12), (.42, .2), (.36, 0))): caja((q, .34, .075), (-1.0, .1, 1.09 + i * .078), real(['#7a2f2a', '#1f5a5c', '#b5793a', '#3a2f3f'][i], .8), None, .015, (0, 0, a))
    lam = vacio('Lampara', (-1.0, .1, 1.36)); torno([(.13, 0), (.14, .02), (.03, .05), (.022, .3), (.03, .34)], oro, lam, lados=28); bola(.065, (0, 0, .4), plano('#ffe9b0', 6), lam).visible_shadow = False; torno([(.09, .56), (.24, .34), (.235, .335), (.08, .55)], real(lz, .6, emite=1.1), lam, lados=32).visible_shadow = False; luz('POINT', (-1.0, .1, 1.72), (0, 0, 0), lz, 95, .08)
    lib = vacio('Libro', (.1, -.12, 1.06)); pag = real('#fff0d0', .9)
    for l in (-1, 1): objeto('Pagina', [(l * .36 * i / 8, y, .015 + .05 * math.sin(math.pi * min(1, i / 8 * 1.25)) ** .7) for y in (-.24, .24) for i in range(9)], [(i, i + 1, i + 10, i + 9)[::l] for i in range(8)], pag, lib); [poligono([(l * .07, -.17 + k * .05, .078), (l * r.uniform(.2, .31), -.17 + k * .05, .062), (l * .3, -.163 + k * .05, .062), (l * .07, -.163 + k * .05, .078)], plano('#8a5a3a'), lib) for k in range(7)]
    esf = vacio('Esfera', (.98, .15, 1.05)); torno([(.16, 0), (.17, .03), (.05, .08), (.03, .3), (.05, .34)], oro, esf, lados=28); aros = []
    for i, (R_, rot) in enumerate(((.42, (1.2, 0, 0)), (.38, (.3, 1.1, 0)), (.34, (1.6, .5, .3)), (.46, (0, .4, 0)))): a = vacio('Aro', (0, 0, .8), esf); tubo([(math.cos(TAU * k / 48) * R_, math.sin(TAU * k / 48) * R_, 0) for k in range(49)], [(.014, .026)] * 49, oro, a, 8, sub=1); a.rotation_euler = rot; aros.append((a, rot))
    idea = bola(.13, (0, 0, .8), plano('#ffd27a', 4), esf); idea.visible_shadow = False; luz_i = luz('POINT', (.98, .15, 1.85), (0, 0, 0), lz, 0, .1)
    # quien escribe: silueta con capucha
    fig = vacio('Figura', (.1, .95, 0)); torno([(.52, .3), (.5, .8), (.42, 1.25), (.24, 1.5), (.13, 1.56)], real('#1a4650', .95, variar=.3, escala=5), fig, lados=40); cab = vacio('Cabeza', (0, -.05, 1.55), fig); bola(.2, (0, 0, .2), real('#c98a5e', .8, variar=.1), cab, (.92, .95, 1.12)); bola(.25, (0, .055, .22), real('#7a2c2a', .95, variar=.3, escala=8), cab, (1, .95, 1.12)); [bola(.022, (l * .075, -.186, .2), plano('#1a0e0a'), cab) for l in (-1, 1)]; bola(.03, (0, -.2, .15), real('#c98a5e', .8), cab); brazo = tubo([(-.36, 0, 1.25), (-.42, -.4, 1.1), (-.1, -.8, 1.12)], [.13, .11, .07], real('#1a4650', .95, variar=.3, escala=5), fig, 16); tubo([(.36, 0, 1.25), (.44, -.4, 1.1), (.22, -.85, 1.12)], [.13, .11, .07], real('#1a4650', .95, variar=.3, escala=5), fig, 16); [bola(.065, p_, real('#c98a5e', .8), fig, (1, 1.2, .7)) for p_ in ((-.06, -.86, 1.12), (.2, -.9, 1.12))]
    plu = tubo([(-.06, -.88, 1.13), (-.0, -.84, 1.3), (.1, -.78, 1.48)], [(.004, .003), (.035, .005), (.004, .003)], real('#fff0d8', .8), fig, 8)
    # aire: volumen y polvo
    v = caja((7, 6.2, 6), (0, 0, 3), None); n = Nodos('Aire'); pv = n.n('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = .035; pv.inputs['Color'].default_value = rgba('#9fd8d8'); n.une(pv.outputs[0], n.sal.inputs[1]); v.data.materials.append(n.m)
    luz('SPOT', (.5, 2.7, 3.7), (-.2, -.8, .6), '#7fe0e0', 420, .4, 50); luz('AREA', (0, -3, 3.5), (0, .5, 1.3), '#3fa0a8', 130, 3); polvo = [(bola(r.uniform(.004, .011), m=plano('#ffd98a', 5), det=6), Vector((r.uniform(-1.6, 1.6), r.uniform(-1.4, 1.2), r.uniform(1.0, 2.9))), r.uniform(0, 6)) for _ in range(110)]
    def cuadro(t, d):
        for o, p_, k in polvo: o.location = p_ + Vector((.1 * math.sin(t * .7 + k), .08 * math.cos(t * .5 + k), .12 * math.sin(t * .45 + k * 2) + t * .03))
        T = math.floor(t * 12) / 12; plu.rotation_euler = (.02 * math.sin(T * 14), .03 * math.sin(T * 11), 0); e = suave(2.6, 3.3, t); idea.scale = (max(.001, e),) * 3; luz_i.data.energy = 110 * e * (1 + .05 * math.sin(t * 9)); [setattr(a, 'rotation_euler', (x + t * (.25 + 1.1 * e) * (1 if i % 2 else -1), y + t * .3, z + t * .4)) for i, (a, (x, y, z)) in enumerate(aros)]
        cab.rotation_euler = (.42 - .42 * suave(2.9, 3.6, t), 0, .45 * suave(2.9, 3.7, t))
        if t < 2.4: k = suave(0, 2.4, t); cam.data.lens = 33; mirar(cam, (-.55 + .3 * k, -4.4 + .75 * k, 1.75), (.0, .6, 1.85)); enfoque(cam, 4.8, 2.4)
        else: k = suave(2.4, d, t); cam.data.lens = 46; mirar(cam, (-.5 + .3 * k, -2.55, 1.75), (.5, .4, 1.72)); enfoque(cam, 2.95, 1.6)
    return cuadro
