# Personaje de anime genérico, armado por código. Cambia pelo, ropa y colores desde la ficha del estilo.
import math, random
from mathutils import Vector, Matrix, Euler
from base import *

ANCHO = [(-1, .02), (-.97, .13), (-.86, .29), (-.66, .5), (-.4, .655), (-.1, .73), (.2, .765), (.5, .73), (.78, .52), (.94, .27), (1, .02)]
FRENTE = [(-1, .60), (-.93, .69), (-.75, .715), (-.5, .72), (-.3, .735), (0, .745), (.3, .76), (.6, .66), (.85, .4), (1, .03)]
ATRAS = [(-1, -.52), (-.9, -.28), (-.72, .08), (-.5, .42), (-.3, .64), (0, .76), (.3, .84), (.6, .74), (.85, .45), (1, .03)]

def superficie(x, z):   # dónde está la piel de la cara en ese punto (para apoyar ojos, cejas y boca)
    w = max(.05, interp(ANCHO, z)); f, b = interp(FRENTE, z), interp(ATRAS, z); c = (f - b) / 2; d = (f + b) / 2
    k = max(0, 1 - abs(x / w) ** 2.25) ** (1 / 2.25); return -(c + d * k)

class Personaje:
    """ficha: piel, piel_s, pelo, pelo_s, pelo_b, iris, iris_s, ropa, ropa_s, detalle, detalle_s, abajo, abajo_s, linea, estilo_pelo, prenda, borde."""
    def __init__(s, ficha, alto_cabeza=.128, linea=.0032):
        s.f = {'piel': '#ffe3cf', 'piel_s': '#e9ab98', 'pelo': '#2b2540', 'pelo_s': '#15112a', 'pelo_b': '#6c62a8', 'iris': '#a8552a', 'iris_s': '#2b150e',
               'ropa': '#f4f1ea', 'ropa_s': '#b9b4cf', 'detalle': '#d8433b', 'detalle_s': '#96223a', 'abajo': '#2b3358', 'abajo_s': '#171b38',
               'linea': '#1d1018', 'estilo_pelo': 'largo', 'prenda': 'uniforme', 'borde': None, 'media': None, 'trama': None, 'corte': .02, **ficha}
        s.h = alto_cabeza; s.lin = linea; F = s.f
        k = dict(borde=F['borde'], trama=F['trama'], corte=F['corte'])
        s.mp = tinta(F['piel'], F['piel_s'], **{**k, 'corte': F.get('corte_piel', -.12)}); s.mh = tinta(F['pelo'], F['pelo_s'], brillo=F['pelo_b'], corte_brillo=F.get('corte_brillo', .86), **k)
        s.mr = tinta(F['ropa'], F['ropa_s'], **k); s.md = tinta(F['detalle'], F['detalle_s'], **k); s.ma = tinta(F['abajo'], F['abajo_s'], **k)
        s.raiz = vacio('Personaje'); s.torso = vacio('Torso', (0, 0, .98), s.raiz); s.cuello = vacio('Cuello', (0, .012, 1.335 - .98), s.torso); s.cab = vacio('Cabeza', (0, -.012, .085), s.cuello)
        s.ojos = {}; s.mechones = []; s.telas = []; s.brazos = {}
        s._cabeza(); s._pelo(); s._cuerpo()
        s.gesto()
    def _c(s, o, g=1.0): return contorno(o, s.lin * g, s.f['linea'])
    # ── cabeza ──
    def _cabeza(s):
        h = s.h; L, N = 44, 48; vs, fs = [], []
        for i in range(L + 1):
            z = -math.cos(math.pi * i / L); w, f, b = interp(ANCHO, z), interp(FRENTE, z), interp(ATRAS, z); c = (f - b) / 2; d = max(.01, (f + b) / 2)
            for j in range(N):
                q = TAU * j / N; cx, sy = math.cos(q), math.sin(q); e = 2 / 2.25
                x = math.copysign(abs(cx) ** e, cx) * w; y = -(c + math.copysign(abs(sy) ** e, sy) * d)
                nariz = .085 * math.exp(-(x / .06) ** 2) * (math.exp(-((z + .36) / .055) ** 2) + .35 * math.exp(-((z + .24) / .12) ** 2)) if sy > 0 else 0
                vs.append(Vector((x, y - nariz, z + 1)) * h)
        for i in range(L):
            for j in range(N): k = (j + 1) % N; fs.append((i * N + j, i * N + k, (i + 1) * N + k, (i + 1) * N + j))
        o = normales_afuera(objeto('Cara', vs, fs, s.mp, s.cab)); s.cara = s._c(o)
        for l in (-1, 1):   # orejas
            s._c(normales_afuera(bola(.17 * h, (l * .735 * h, .06 * h, .83 * h), s.mp, s.cab, (.42, .75, 1.15), 16)), .7)
    def _forma(s, clave, pts, m, capa=0):   # dibujo apoyado en la cara: pts en unidades de cabeza
        h = s.h; vs = []
        for x, z in pts: vs.append(Vector((x, superficie(x, z) - .012 - capa * .006, z + 1)) * h)
        c = Vector((sum(v.x for v in vs), sum(v.y for v in vs), sum(v.z for v in vs))) / len(vs); mx = sum(p[0] for p in pts) / len(pts); mz = sum(p[1] for p in pts) / len(pts)
        c = Vector((mx, superficie(mx, mz) - .012 - capa * .006, mz + 1)) * h
        vs.append(c); n = len(pts); o = s.ojos.get(clave)
        if o and len(o.data.vertices) == n + 1: cambiar(o, vs); o.data.materials[0] = m; o.hide_render = False
        else:
            o = objeto('Dibujo', vs, [(i, (i + 1) % n, n) for i in range(n)], m, s.cab, liso=False); s.ojos[clave] = o
    def _trazo(s, clave, pts, anchos, m, capa=3):   # línea de tinta con grosor que cambia
        ar, ab = [], []
        for i, (x, z) in enumerate(pts):
            a = pts[max(0, i - 1)]; b = pts[min(len(pts) - 1, i + 1)]; dx, dz = b[0] - a[0], b[1] - a[1]; k = math.hypot(dx, dz) or 1; w = anchos[i] / 2
            ar.append((x - dz / k * w, z + dx / k * w)); ab.append((x + dz / k * w, z - dx / k * w))
        h = s.h; vs = [Vector((x, superficie(x, z) - .012 - capa * .006, z + 1)) * h for x, z in ar + ab]; n = len(pts); o = s.ojos.get(clave)
        if o and len(o.data.vertices) == 2 * n: cambiar(o, vs); o.hide_render = False
        else: s.ojos[clave] = objeto('Trazo', vs, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, s.cab, liso=False)
    def gesto(s, abre=1.0, mira=(0, 0), ceja=0.0, ceja_alto=0.0, boca='serena', boca_abre=.5, rubor=0.0, furia=0.0, feliz=False):
        """abre 0–1.2 · mira (-1..1, -1..1) · ceja -1 triste … 1 furiosa · boca serena|sonrisa|abierta|grito|dientes|o"""
        F = s.f; tin = plano(F['linea']); bl = plano(F.get('ojo', '#fffaf6')); som = plano(mezcla(F.get('ojo', '#fffaf6'), F['piel_s'], .55)); N = 24
        for k, o in s.ojos.items(): o.hide_render = True
        cz = -.2; an, al = .2, F.get('ojo_alto', .225) * abre
        for l in (-1, 1):
            cx = l * .325; P = lambda x, z: (cx + l * x, cz + z)   # x>0 = hacia afuera
            sup = [(-an + 2 * an * i / N, 0) for i in range(N + 1)]
            arriba = lambda u: al * (1 - abs(u + .12) ** 2.6 * .9) * (1 - furia * .45 * max(0, .5 - u)) - .01
            abajo = lambda u: -al * .78 * (1 - abs(u) ** 2.2) * (1 - furia * .25)
            us = [-1 + 2 * i / N for i in range(N + 1)]
            if feliz or abre < .12:
                c = .07 if feliz else -.045
                s._trazo(f'l{l}', [P(u * an * 1.05, c * (1 - u * u) - .03) for u in us], [.022 + .03 * (1 - abs(u - .3)) for u in us], tin)
            else:
                contor = [P(u * an, max(arriba(u), abajo(u))) for u in us] + [P(u * an, abajo(u)) for u in reversed(us[1:-1])]
                s._forma(f'b{l}', contor, bl, 0)
                s._forma(f's{l}', [P(u * an, max(arriba(u), abajo(u))) for u in us] + [P(u * an, max(arriba(u) - .05, abajo(u))) for u in reversed(us)], som, .5)
                ix, iz = l * mira[0] * .05 - .012, mira[1] * .05 + .0; rx, rz = F.get('iris_r', .128), F.get('iris_r', .128) * F.get('iris_alto', 1.4)
                def rec(rxx, rzz, dx=0, dz=0, n=28):   # elipse recortada por los párpados
                    out = []
                    for i in range(n):
                        q = TAU * i / n; x = ix + dx + math.cos(q) * rxx; z = iz + dz + math.sin(q) * rzz; u = max(-1, min(1, x / an)); x = u * an
                        out.append(P(x, max(abajo(u) + .002, min(max(arriba(u), abajo(u)), z))))
                    return out
                s._forma(f'i0{l}', rec(rx * 1.1, rz * 1.06), plano(F['iris_s']), 1)
                s._forma(f'i1{l}', rec(rx * .92, rz * .9), plano(F['iris']), 1.5)
                s._forma(f'i2{l}', rec(rx * .8, rz * .42, 0, -rz * .42), plano(mezcla(F['iris'], F.get('iris_b', '#ffe9c0'), .55)), 1.8)
                s._forma(f'i3{l}', rec(rx * .9, rz * .5, 0, rz * .5), plano(mezcla(F['iris_s'], F['iris'], .25)), 2)
                s._forma(f'p{l}', rec(rx * .4, rz * .42), plano(F['iris_s']), 2.4)
                g = 1.0
                q0 = rec(rx * .34, rz * .27, -.035 * l * g, rz * .42, 16); s._forma(f'g{l}', q0, plano('#ffffff'), 3)
                s._forma(f'h{l}', rec(rx * .16, rz * .13, .04 * l, -rz * .5, 12), plano('#ffffff'), 3)
                s._trazo(f'l{l}', [P(u * an * 1.06, max(arriba(u), abajo(u)) + .008) for u in us] + [P(an * 1.2, max(arriba(1), abajo(1)) + .03)], [.02 + .045 * suave(-1, .6, u) * (1 + furia * .3) for u in us] + [.004], tin)
                s._trazo(f'a{l}', [P(u * an * .8, abajo(u) - .004) for u in us[8:]], [.004 + .012 * suave(-.3, .8, u) for u in us[8:]], tin)
                s._trazo(f'd{l}', [P(u * an * .85, max(arriba(u), abajo(u)) + .055) for u in us[4:-3]], [.002 + .009 * (1 - u * u) for u in us[4:-3]], plano(mezcla(F['piel_s'], F['linea'], .45)))
            cy = .19 + ceja_alto * .08; n = 12
            s._trazo(f'c{l}', [P(-.15 + .33 * i / n, cy + .035 * math.sin(math.pi * i / n) * (1 - abs(ceja) * .6) + ceja * .11 * (i / n - .55)) for i in range(n + 1)], [F.get('ceja_g', .034) * (1 - .75 * (i / n) ** 1.5) + .004 for i in range(n + 1)], plano(mezcla(F['pelo_s'], F['linea'], .5)))
            if furia > .3: s._trazo(f'f{l}', [P(-.17, .13 - .02 * i) for i in range(4)], [.004, .014, .012, .003], tin)
            if rubor:
                s._forma(f'r{l}', [P(.05 + math.cos(TAU * i / 20) * .12, -.25 + math.sin(TAU * i / 20) * .05) for i in range(20)], plano(mezcla(F['piel'], '#ff7f7f', .32 * rubor)), .3)
        bz = -.655; us = [-1 + i / 8 for i in range(17)]; rojo = plano(F.get('boca', '#8f2c36')); leng = plano(F.get('lengua', '#e0736f'))
        if boca in ('serena', 'sonrisa', 'triste'):
            c = {'serena': .004, 'sonrisa': .034, 'triste': -.026}[boca]; w = .1 if boca == 'serena' else .15
            s._trazo('boca', [(u * w, bz - c * (1 - u * u) + c * .5) for u in us], [.006 + .012 * (1 - abs(u)) for u in us], tin)
        else:
            w, ha, hb = {'abierta': (.13, .02, .17), 'grito': (.2, .09, .25), 'dientes': (.2, .055, .075), 'o': (.055, .05, .07)}[boca]; k = .25 + .75 * boca_abre; ha *= k; hb *= k
            up = lambda u: bz + ha * (1 - u * u * .85) * (1 if boca != 'abierta' else .4); dn = lambda u: bz - hb * (1 - abs(u) ** 2.4)
            con = lambda e: [(u * w * e, bz + (up(u) - bz) * e) for u in us] + [(u * w * e, bz + (dn(u) - bz) * e) for u in reversed(us[1:-1])]
            borde = [(x * 1.0 + (.011 if x > 0 else -.011), z + (.011 if z > bz else -.013)) for x, z in con(1)]
            s._forma('boca_l' + boca, borde, tin, 1); s._forma('boca_i' + boca, con(1), rojo if boca != 'dientes' else plano('#fffdf8'), 1.6)
            if boca in ('abierta', 'grito'):
                s._forma('boca_d' + boca, [(u * w * .86, up(u * .86) - .004) for u in us] + [(u * w * .8, up(u * .86) - .004 - .05 * k) for u in reversed(us)], plano('#fffdf8'), 2)
                s._forma('boca_t' + boca, [(math.cos(TAU * i / 20) * w * .5, bz - hb * .72 + math.sin(TAU * i / 20) * hb * .2) for i in range(20)], leng, 2)
            if boca == 'dientes':
                s._trazo('boca_r', [(u * w * .95, bz) for u in us], [.008] * 17, tin, 3)
                for i in range(-3, 4): s._trazo(f'boca_v{i}', [(i * .05, bz + ha * .8 * (1 - (i / 4) ** 2)), (i * .05, bz - hb * .8 * (1 - (i / 4) ** 2))], [.005, .005], tin, 3)
    # ── pelo ──
    def _mechon(s, raiz, punta, ancho, curva=(0, 0, 0), suelto=1.0, fondo=.42, fase=0, m=None, padre=None, seg=12):
        """Un mechón: nace en raiz, se abre y termina en punta. suelto = cuánto lo mueve el viento."""
        raiz, punta, curva = Vector(raiz), Vector(punta), Vector(curva); M = dict(r=raiz, p=punta, c=curva, a=ancho, s=suelto, f=fondo, fase=fase, seg=seg)
        vs, fs = s._malla_mechon(M, 0, 0); o = normales_afuera(objeto('Mechon', [v * s.h for v in vs], fs, m or s.mh, padre or s.cab)); s._c(o, .8); M['o'] = o; s.mechones.append(M)
    def _malla_mechon(s, M, t, viento, dirv=Vector((1, .35, .18))):
        pts, rs = [], []; L = (M['p'] - M['r']).length
        for i in range(M['seg'] + 1):
            u = i / M['seg']; p = M['r'].lerp(M['p'], u) + M['c'] * math.sin(math.pi * u); k = M['s'] * u ** 1.6 * L
            p = p + dirv * viento * k * (.55 + .45 * math.sin(t * 5.2 - u * 3.4 + M['fase'])) + Vector((0, 0, 1)) * viento * k * .22 * math.sin(t * 6.1 - u * 4 + M['fase'] * 1.7)
            pts.append(p); g = (math.sin(math.pi * min(1, u * .62 + .19)) ** .8) * (1 - u ** 3.2) + .015; rs.append((M['a'] * g, M['a'] * M['f'] * g))
        c = (M['r'] + M['p']) / 2 - Vector((0, 0, 1)); return tubo_pts(pts, rs, 10, frente=(c.x, c.y, .0) if abs(c.x) + abs(c.y) > .05 else (0, -1, 0))
    def viento(s, t, fuerza=.35, dir=(1, .35, .18)):
        for M in s.mechones: cambiar(M['o'], [v * s.h for v in s._malla_mechon(M, t, fuerza, Vector(dir))[0]])
        for f in s.telas: f(t, fuerza, Vector(dir))
    def _pelo(s):
        e = s.f['estilo_pelo']; h = s.h; r = random.Random(s.f.get('semilla', 4)); k = 1.1; vs, fs = [], []; L, N = 26, 40   # casco: tapa el cráneo
        for i in range(L + 1):
            q = math.pi * i / L * .74
            for j in range(N):
                a = TAU * j / N; x, y, z = math.sin(q) * math.cos(a), math.sin(q) * math.sin(a), math.cos(q); cara = suave(-.1, -.75, y); lim = lerp(-.36, .5, cara); z2 = max(z, lim) if y < .1 else z
                vs.append(Vector((x * .835, .055 + y * (.86 if y < 0 else .93), 1.17 + (z2 if y < .1 else z) * .93)) * h)
        for i in range(L):
            for j in range(N): b = (j + 1) % N; fs.append((i * N + j, i * N + b, (i + 1) * N + b, (i + 1) * N + j))
        s._c(normales_afuera(objeto('Casco', vs, fs, s.mh, s.cab)))
        def flequillo(puntas, z0=1.88, y0=-.22, ancho=.2):
            for i, (x, z, a) in enumerate(puntas): s._mechon((x * .45, y0 - .12 * (1 - abs(x)), z0), (x, superficie(max(-.7, min(.7, x)), max(-.9, z - 1)) - .1, z), a, (x * .22, -.27, .16), .16, .35, i)
        if e in ('largo', 'coleta', 'bob'):
            flequillo([(-.62, .8, .16), (-.44, .93, .17), (-.25, .99, .17), (-.04, .9, .16), (.17, 1.0, .17), (.38, .95, .17), (.6, .82, .16)])
            for l in (-1, 1):
                s._mechon((l * .48, -.3, 1.72), (l * .74, -.5, .12 if e != 'bob' else .2), .15, (l * .2, -.1, 0), .5, .5, l)
                s._mechon((l * .55, -.15, 1.72), (l * .84, -.22, -.1 if e == 'largo' else .18), .19, (l * .2, -.02, 0), .5, .5, l + 2)
        if e == 'largo':
            for i in range(15):
                a = math.pi * (i / 14); x = math.cos(a); y = math.sin(a); s._mechon((x * .6, .1 + y * .5, 1.75), (x * .95 + r.uniform(-.1, .1), .25 + y * .75, -1.5 + r.uniform(-.45, .35)), .3, (x * .22, y * .25, 0), 1, .45, i * .9, seg=16)
        elif e == 'bob':
            for i in range(13):
                a = math.pi * (i / 12); x = math.cos(a); y = math.sin(a); s._mechon((x * .6, .1 + y * .5, 1.75), (x * .8, .1 + y * .72, .12 + r.uniform(-.08, .08)), .27, (x * .3, y * .35, 0), .5, .5, i * .9)
        elif e == 'coleta':
            s._c(bola(.12 * h, Vector((0, .98, 1.62)) * h, s.md, s.cab, (1.2, .8, 1.2), 16))
            for i in range(9):
                a = TAU * i / 9; s._mechon((math.cos(a) * .1, 1.0, 1.62 + math.sin(a) * .1), (math.cos(a) * .3, 1.55 + r.uniform(-.1, .2), -.35 + r.uniform(-.3, .3)), .25, (math.cos(a) * .2, .5, .35), 1.2, .6, i * .5, seg=16)
        elif e in ('picos', 'corto'):
            g = 1.0 if e == 'picos' else .55
            flequillo([(-.64, .86, .19), (-.42, .82 if e == 'picos' else 1.0, .2), (-.16, 1.02, .2), (.1, .84 if e == 'picos' else .98, .2), (.36, 1.02, .2), (.62, .84, .19)], ancho=.22)
            for l in (-1, 1): s._mechon((l * .6, -.3, 1.7), (l * .84, -.38, .62), .17, (l * .16, -.05, 0), .3, .5, l)
            for i in range(9):   # nuca
                a = math.pi * (.08 + .84 * i / 8); x, y = math.cos(a), math.sin(a); s._mechon((x * .66, .12 + y * .62, .95), (x * .74, .12 + y * .74, .2 + .1 * (i % 2)), .2, (x * .14, y * .16, 0), .3, .5, i, seg=8)
            for i in range(34):
                q = r.uniform(.08, 1.75); a = r.uniform(-.25, math.pi + .25) if q > .75 else r.uniform(0, TAU); d = Vector((math.sin(q) * math.cos(a), math.sin(q) * math.sin(a), max(-.05, math.cos(q)) + .12))
                o = Vector((0, .08, 1.18)) + Vector((d.x * .62, d.y * .68, d.z * .7)); la = r.uniform(.55, .95) * g; s._mechon(o, o + d * (la + .28) + Vector((0, .16, .22 if e == 'picos' else -.12)) * g, .25, (d.x * .06, .05, -.05), .3, .55, i, seg=8)
    # ── cuerpo ──
    def _cuerpo(s):
        F = s.f; T = s.torso; z0 = .98; musc = 1.22 if F['prenda'] in ('combate', 'chaqueta_h') else 1.0; s.hombro = .15 * musc
        s._c(tubo([(0, .012, .3), (0, .016, .36), (0, .012, .47)], [(.05 * musc, .05 * musc), (.037 * musc, .04 * musc), (.036 * musc, .041 * musc)], s.mp, T, 20))
        s._c(tubo([(0, .010, .392), (0, .008, .47)], [(.0376 * musc, .0415 * musc), (.0372 * musc, .0425 * musc)], plano(F['piel_s']), T, 20), 0)   # sombra de la barbilla
        perf = [(-.09, .125, .088), (.0, .118, .08), (.09, .105, .073), (.18, .125, .086), (.24, .142, .092), (.295, .148, .08), (.33, .118, .066), (.352, .078, .056), (.375, .046, .046)]
        s._c(tubo([(0, .012 if z > .2 else .005, z) for z, a, b in perf], [(a * musc, b * musc) for z, a, b in perf], s.mr, T, 32))
        for l in (-1, 1): s.brazos[l] = s._brazo(l, musc)
        if F['prenda'] == 'uniforme':   # cuello marinero, pañuelo y falda tableada
            cu = [(-.15, .02, .345), (-.1, -.08, .335), (0, -.1, .235), (.1, -.08, .335), (.15, .02, .345), (.15, .1, .335), (.13, .115, .22), (-.13, .115, .22), (-.15, .1, .335)]
            for l in (-1, 1):
                q = [(l * .036, -.042, .388), (l * .115, -.05, .338), (l * .118, -.088, .285), (l * .06, -.103, .24), (0, -.108, .19), (l * .012, -.09, .29)]
                s._c(objeto('Solapa', q + [(x * .97, y + .012, z) for x, y, z in q], [(0, 1, 2, 3, 4, 5)[::l], (6, 7, 8, 9, 10, 11)[::-l]], tinta(F['abajo'], F['abajo_s']), T, liso=False), 0)
                s._c(tubo([(l * .104, -.055, .338), (l * .106, -.092, .288), (l * .054, -.107, .246), (0, -.112, .203)], [(.0022, .0022)] * 4, plano(F['ropa']), T, 6), 0)
            s._c(tubo([(0, .095, .37), (0, .118, .3), (0, .116, .2)], [(.1, .008), (.14, .008), (.14, .006)], s.ma, T, 12))
            for l, a in ((-1, .2), (1, -.2)): s._c(tubo([(0, -.112, .205), (l * .02, -.125, .15), (l * .035, -.115, .075)], [(.012, .008), (.026, .008), (.004, .004)], s.md, T, 10), .6)
            s._c(bola(.018, (0, -.117, .2), s.md, T, (1.1, .7, 1), 14), .6); s._falda()
        elif F['prenda'] in ('chaqueta', 'chaqueta_h', 'camisa'):
            s._c(tubo([(0, .01, .33), (0, .0, .37), (0, -.004, .405)], [(.09 * musc, .072 * musc), (.075 * musc, .07 * musc), (.082 * musc, .078 * musc)], s.md, T, 24))
            for l in (-1, 1): s._c(tubo([(l * .012, -.1 * musc, -.08), (l * .012, -.105 * musc, .1), (l * .02, -.108 * musc, .25), (l * .045, -.08 * musc, .35)], [.0045] * 4, s.md, T, 8), .4)
        elif F['prenda'] == 'combate':   # gi abierto con cinta
            for l in (-1, 1): s._c(tubo([(l * .1, -.05, .365), (l * .06, -.105, .27), (-l * .01, -.118, .14), (-l * .06, -.1, .02)], [(.02, .014)] * 4, s.md, T, 10), .7)
            s._c(tubo([(0, .005, -.06), (0, .005, -.01)], [(.15, .108), (.147, .106)], s.md, T, 28))
        s.piernas = {}
        for l in (-1, 1):
            g = vacio('Pierna', (l * .068 * musc, .005, -.1), T); m = s.ma if F['prenda'] != 'uniforme' else s.mp
            ro = vacio('Rodilla', (0, 0, -.4), g); an = 1.35 * musc if F['prenda'] != 'uniforme' else 1
            s._c(tubo([(0, 0, .04), (0, 0, -.12), (0, -.004, -.3), (0, -.004, -.42)], [.074 * an, .07 * an, .052 * an, .046 * an], m, g, 18))
            s._c(tubo([(0, -.004, .02), (0, .008, -.1), (0, .004, -.28), (0, 0, -.4)], [.046 * an, .05 * an, .034 * an, .03 * an], m if F['prenda'] != 'uniforme' else s.ma, ro, 18))
            s._c(tubo([(0, .035, -.41), (0, -.01, -.41), (0, -.07, -.425), (0, -.125, -.437)], [(.03, .032), (.036, .036), (.037, .026), (.022, .014)], s.md if F['prenda'] != 'uniforme' else tinta('#4a2d2a', '#26161a'), ro, 14, frente=(0, 0, 1)))
            s.piernas[l] = (g, ro)
    def _falda(s, n=20, z0=-.0, largo=.44):
        lados = n * 2; T = s.torso; filas = 8
        def pts(t=0, v=0, d=Vector((1, .35, .2))):
            out = []
            for i in range(filas + 1):
                u = i / filas
                for j in range(lados):
                    a = TAU * j / lados; ta = 1 + (.055 if j % 2 else -.055) * u; ra = lerp(.118, .265, u ** .8) * ta; rb = lerp(.082, .235, u ** .8) * ta
                    onda = v * u * u * .11 * math.sin(t * 5 - a * 2 - u * 2); out.append((math.cos(a) * ra + d.x * v * u * u * .13 + onda * math.cos(a), .005 + math.sin(a) * rb + d.y * v * u * u * .1 + onda * math.sin(a), z0 - u * largo + abs(onda) * .4))
            return out
        fs = [(i * lados + j, i * lados + (j + 1) % lados, (i + 1) * lados + (j + 1) % lados, (i + 1) * lados + j) for i in range(filas) for j in range(lados)]
        o = normales_afuera(objeto('Falda', pts(), fs, s.ma, T, liso=False)); s._c(o); s.telas.append(lambda t, v, d: cambiar(o, pts(t, v, d)))
    def _brazo(s, l, musc):
        F = s.f; T = s.torso; H = vacio('Hombro', (l * s.hombro, .01, .305), T); C = vacio('Codo', (0, 0, -.25), H); M = vacio('Muneca', (0, 0, -.225), C); desnudo = F['prenda'] == 'combate'
        ma = s.mr; k = musc * (1.0 if not desnudo else 1.15)
        s._c(tubo([(-l * .05, 0, .008), (-l * .02, 0, -.002), (l * .002, 0, -.03), (l * .004, 0, -.09), (0, 0, -.18), (0, 0, -.262)], [.036 * k, .049 * k, .052 * k, .046 * k, .041 * k, .038 * k], ma, H, 18))
        if desnudo: s._c(tubo([(0, 0, .015), (0, -.004, -.07), (0, 0, -.17), (0, 0, -.225)], [.038 * k, .046 * k, .035 * k, .027 * k], s.mp, C, 18)); s._c(tubo([(0, 0, -.15), (0, 0, -.235)], [.036 * k, .031 * k], s.md, C, 16))
        else: s._c(tubo([(0, 0, .012), (0, 0, -.1), (0, 0, -.2)], [.04 * k, .041 * k, .038 * k], ma, C, 18)); s._c(tubo([(0, 0, -.19), (0, 0, -.222)], [.041 * k, .039 * k], s.ma if F['prenda'] == 'uniforme' else s.md, C, 18))
        return dict(h=H, c=C, m=M, mano=s._mano(l, M, musc))
    def _mano(s, l, M, k):
        palma = s._c(tubo([(0, 0, .02), (0, 0, -.02), (0, 0, -.055), (0, 0, -.085)], [(.02 * k, .016 * k), (.017 * k, .028 * k), (.016 * k, .038 * k), (.013 * k, .037 * k)], s.mp, M, 14, frente=(1, 0, 0)), .8); dedos = []
        for i in range(4):
            y = (-.028 + .0185 * i) * k; la = (.03, .034, .032, .025)[i] * k; a = vacio('D1', (0, y, -.08 * k), M); b = vacio('D2', (0, 0, -la), a); c = vacio('D3', (0, 0, -la * .75), b); gr = .0098 * k
            for g, lg, r0 in ((a, la, gr), (b, la * .75, gr * .93), (c, la * .6, gr * .85)): s._c(tubo([(0, 0, r0 * .6), (0, 0, -lg * .5), (0, 0, -lg), (0, 0, -lg - r0 * .6)], [r0 * .8, r0, r0 * .97, r0 * .5], s.mp, g, 10), .55)
            dedos.append((a, b, c))
        p = vacio('P1', (0, -.03 * k, -.022 * k), M); q = vacio('P2', (0, 0, -.036 * k), p)
        s._c(tubo([(0, 0, .012), (0, 0, -.018 * k), (0, 0, -.04 * k)], [.011 * k, .0135 * k, .011 * k], s.mp, p, 10), .55); s._c(tubo([(0, 0, .004), (0, 0, -.016 * k), (0, 0, -.032 * k)], [.0108 * k, .0105 * k, .005 * k], s.mp, q, 10), .55)
        return dict(dedos=dedos, pulgar=(p, q), l=l)
    def mano(s, l, forma='relajada'):   # relajada | puño | abierta | señala | garra
        d = s.brazos[l]['mano']; fl = {'relajada': (.35, .45, .3), 'puño': (1.5, 1.65, 1.0), 'abierta': (.0, .04, .02), 'garra': (.35, .85, .75), 'señala': (1.5, 1.65, 1.0)}[forma]
        for i, (a, b, c) in enumerate(d['dedos']):
            f = (0, 0, 0) if forma == 'señala' and i == 0 else fl; ab = (i - 1.5) * (.16 if forma in ('abierta', 'garra') else .02)
            a.rotation_euler = (ab, -l * -f[0] * 1, 0); b.rotation_euler = (0, l * f[1], 0); c.rotation_euler = (0, l * f[2], 0)
        p, q = d['pulgar']; p.rotation_euler, q.rotation_euler = {'puño': ((-.25, l * 1.0, 0), (.9, l * .5, 0)), 'abierta': ((-.95, l * .2, 0), (.15, 0, 0)), 'garra': ((-.9, l * .5, 0), (.3, l * .4, 0))}.get(forma, ((-.45, l * .35, 0), (.25, l * .1, 0)))
    def brazo(s, l, hombro, codo, muneca=(0, 0, 0)):   # ángulos en grados
        b = s.brazos[l]
        for k, a in (('h', hombro), ('c', codo), ('m', muneca)): b[k].rotation_euler = [math.radians(x) for x in a]
    def alcanzar(s, l, meta, codo=(1, .4, -1), giro=0):
        """Lleva la muñeca a un punto (en el espacio del torso). codo = hacia dónde apunta el codo (x>0 = afuera)."""
        b = s.brazos[l]; H = Vector(b['h'].location); D = Vector(meta) - H; a, c = .25, .225; d = max(.05, min(D.length, (a + c) * .999)); D.normalize()
        x = (a * a - c * c + d * d) / (2 * d); y = math.sqrt(max(0, a * a - x * x)); P = Vector((codo[0] * l, codo[1], codo[2])); P = (P - D * P.dot(D)).normalized(); E = H + D * x + P * y; W = H + D * d
        def base_(z, lado): z = -z.normalized(); xx = (lado - z * lado.dot(z)).normalized(); return Matrix((xx, z.cross(xx), z)).transposed()
        ref = Vector((l, .001, .001)) if abs(D.x) < .95 else Vector((0, -1, 0))
        R1 = base_(E - H, ref); R2 = base_(W - E, ref) @ Matrix.Rotation(giro, 3, 'Z')
        b['h'].rotation_euler = R1.to_euler(); b['c'].rotation_euler = (R1.inverted() @ R2).to_euler()
    def pierna(s, l, cadera, rodilla):
        g, r = s.piernas[l]; g.rotation_euler = [math.radians(x) for x in cadera]; r.rotation_euler = (math.radians(rodilla), 0, 0)
    def cabeza(s, x=0, y=0, z=0): s.cuello.rotation_euler = [math.radians(a * .4) for a in (x, y, z)]; s.cab.rotation_euler = [math.radians(a * .6) for a in (x, y, z)]
    def tronco(s, x=0, y=0, z=0): s.torso.rotation_euler = [math.radians(a) for a in (x, y, z)]
