"""Edición «conversación horizontal»: persona en blanco y negro + palabra gigante detrás de la cabeza + lienzos de color.
uso: editar.py plan.json mudo.mp4            render completo (en partes paralelas)
     editar.py plan.json hoja.jpg --en 0.5,3  solo esos segundos, en una hoja
Lee _g/f (cuadros 1920x1080), _g/m (máscaras) y palabras.json junto al plan. Todo sale de plan.json."""
import sys, json, math, subprocess as sp, functools
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = Path(__file__).parent; PLAN = Path(sys.argv[1]).resolve(); D = PLAN.parent
P = json.loads(PLAN.read_text(encoding='utf8')); PAL = json.loads((D / 'palabras.json').read_text(encoding='utf8'))
W, H, FPS = 1920, 1080, 30
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
COL = {k: hexa(v) for k, v in P['colores'].items()}          # acento, tinta, hueso
CAB = P.get('cabeza', [780, 1240])                            # de dónde a dónde va la cabeza (px)
FU = {  # estilo: archivo, ejes de la letra, ancho, interletra
    'grot':    ('InterTight.ttf', {'wght': 420}, 1.0, -.045), 'grot_b': ('InterTight.ttf', {'wght': 780}, 1.0, -.05),
    'grot_i':  ('InterTightI.ttf', {'wght': 420}, 1.0, -.05), 'serif':  ('Fraunces.ttf', {'opsz': 144, 'wght': 800, 'SOFT': 0, 'WONK': 0}, .80, -.035),
    'serif_l': ('Gloock.ttf', None, .80, -.03),                'mont':   ('Montserrat.ttf', {'wght': 700}, 1.0, -.01),
    'num':     ('Montserrat.ttf', {'wght': 250}, 1.0, 0)}
TAG = {b'Weight': 'wght', b'Optical Size': 'opsz', b'Softness': 'SOFT', b'Wonky': 'WONK'}

@functools.lru_cache(None)
def fuente(est, tam):
    a, ej, _, _ = FU[est]; f = ImageFont.truetype(str(AQUI / 'fuentes' / a), tam)
    if ej: f.set_variation_by_axes([ej.get(TAG.get(x['name'], ''), x['default']) for x in f.get_variation_axes()])
    return f

@functools.lru_cache(None)
def linea(txt, est, tam):
    """máscara de la línea + borde derecho de cada letra + línea base"""
    f = fuente(est, tam); _, _, cx, tr = FU[est]; x = 0; pos = []
    for i, c in enumerate(txt):
        pos.append(x); x += (f.getlength(txt[i:i + 2]) - f.getlength(txt[i + 1:i + 2]) if i + 1 < len(txt) else f.getlength(c)) + tr * tam
    asc, m = int(tam * 1.15), int(tam * .15); im = Image.new('L', (int(x + tam * .4) + 2 * m, int(tam * 1.6))); d = ImageDraw.Draw(im)
    for c, px in zip(txt, pos): d.text((px + m, asc), c, font=f, fill=255, anchor='ls')
    n = Image.new('L', im.size); n.paste(im); an = int(im.width * cx); n = n.resize((an, im.height), Image.LANCZOS)
    lim = [(p + m) * cx for p in pos] + [an]
    return np.asarray(n, np.float32) / 255, lim, asc, m * cx, (x - tr * tam) * cx

def ancho(txt, est, tam): return linea(txt, est, tam)[4]
def tam_para(txt, est, an, tope):
    return int(min(tope, 200 * an / ancho(txt, est, 200)))

def tiempos(b):
    """segundo en que nace cada letra: sigue a la palabra hablada; 'w' = índice de la primera palabra en palabras.json"""
    ant = b.get('antes', .2 if b.get('s', 0) > 150 else .12); T = []; k = b['w'];   # la palabra gigante se adelanta un pelo a la voz
    toks = b['t'].split(' ')
    if b.get('rotulo'):                                         # texto que no se dice: sale corrido desde la palabra 'w'
        return [PAL[k][1] - ant + j / 45 for j in range(len(b['t']))]
    for i, tk in enumerate(toks):
        t, fin = PAL[min(k + i, len(PAL) - 1)][1:3]; paso = min(1 / 30, max(.12, fin - t) / max(1, len(tk)))
        T += [t - ant + j * paso for j in range(len(tk))] + ([t - ant + len(tk) * paso] if i < len(toks) - 1 else [])
    return T

def poner(img, masc, x, y, color, mult=None):
    x, y = int(round(x)), int(round(y)); h, w = masc.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    m = masc[y0 - y:y1 - y, x0 - x:x1 - x]
    if mult is not None: m = m * mult[None, x0 - x:x1 - x]
    m = m[..., None]; img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - m) + color * m

@functools.lru_cache(None)
def sombra(txt, est, tam):
    m = linea(txt, est, tam)[0]
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(5, tam * .05))), np.float32) / 255 * .38

def texto(img, b, t, con_sombra):
    M, lim, asc, m, _ = linea(b['t'], b['e'], b['s']); T = tiempos(b)
    if t < T[0] - .05: return
    mult = np.zeros(M.shape[1], np.float32); FADE = .23
    for i, ti in enumerate(T):                                  # cada letra se enciende en ~8 cuadros, una tras otra
        q = min(1, max(0, (t - ti) / FADE)); mult[int(lim[i]):int(lim[i + 1]) + (M.shape[1] if i == len(T) - 1 else 0)] = q * q * (3 - 2 * q)
    x, y = b['x'] - m, b['y'] - asc
    if b.get('caja'):                                           # etiqueta de color pegada a la palabra
        px, h = int(b['s'] * .22), int(b['s'] * 1.12); x0 = int(b['x'] - px); an = int(b.get('an') or ancho(b['t'], b['e'], b['s']) + 2 * px)
        y0 = int(b['y'] - b['s'] * .88); img[y0:y0 + h, max(0, x0):min(W, x0 + an)] = COL[b['caja']]
    elif con_sombra: poner(img, sombra(b['t'], b['e'], b['s']), x, y + 3, np.zeros(3, np.float32), mult)
    poner(img, M, x, y, COL[b['c']], mult)

# ───────── composición de bloques: los moldes del estilo
@functools.lru_cache(None)
def cabeza(t0, t1, y0=230, y1=560):
    """bordes izquierdo y derecho de la cabeza (con pelo) mientras dura el bloque, medidos en la máscara"""
    A, B = [], []
    for t in np.linspace(t0, max(t0, t1 - .05), 5):
        m = np.asarray(Image.open(D / f'_g/m/{min(NC, int(t * FPS) + 1):05d}.png').convert('L').resize((480, 270)))[y0 // 4:y1 // 4] > 128
        c = np.where(m.mean(0) > .45)[0]
        if len(c): A.append(c[0] * 4); B.append(c[-1] * 4)
    return (int(np.median(A)), int(np.median(B))) if A else (780, 1240)

def colocar(b, CAB):
    """convierte un bloque del plan en líneas con x, y y tamaño"""
    L = []; f = lambda k, **r: L.append({'t': b[k]['t'], 'w': b[k]['w'], 'e': b[k].get('e', r.pop('e')), 'c': b[k].get('c', r.pop('c')), **r})
    mol = b['molde']; ch = 104; base = b.get('y', 590); cg = 'acento' if b.get('acento', True) else 'hueso'
    if mol == 'cruz':                                            # palabra gigante cruzada por detrás de la cabeza
        e = b['g'].get('e', 'serif'); s = tam_para(b['g']['t'], e, 1640, 400); an = ancho(b['g']['t'], e, s); x = b.get('cx', 960) - an / 2
        f('g', e=e, c=cg, x=x, y=base, s=s); alto = s * (.76 if any(c in 'bdfhkltíáéóúiBDFHKLN' for c in b['g']['t']) else .55)
        if 'a' in b: f('a', e='grot_i', c='hueso', x=max(60, min(x + 20, CAB[0] - 30 - ancho(b['a']['t'], b['a'].get('e', 'grot_i'), ch))), y=base - alto - 34, s=ch)
        if 'b' in b: f('b', e='grot_i', c='hueso', x=CAB[1] + 50, y=base - alto - 34, s=ch)
        if 'z' in b: f('z', e='grot_i', c='hueso', x=x + an - ancho(b['z']['t'], b['z'].get('e', 'grot_i'), ch) - 10, y=base + s * .24 + 74, s=ch)
    elif mol == 'par':                                           # una palabra a cada lado de la cabeza
        e = b['g'].get('e', 'serif'); s = min(tam_para(b['g']['t'], e, CAB[0] - 90, 300), tam_para(b['h']['t'], e, W - CAB[1] - 90, 300))
        x = CAB[0] - 10 - ancho(b['g']['t'], e, s); f('g', e=e, c=cg, x=x, y=base, s=s); f('h', e=e, c=cg, x=CAB[1] + 10, y=base, s=s)
        if 'a' in b: f('a', e='grot_b', c='hueso', x=max(90, x + 10), y=base - s * .78 - 26, s=ch)
        if 'z' in b: f('z', e='grot_i', c='hueso', x=CAB[1] + 20, y=base + s * .24 + 74, s=ch)
    elif mol == 'lado':                                          # pila en el lado libre
        x0, x1 = (90, CAB[0] - 30) if b['lado'] == 'izq' else (b.get('x', CAB[1] + 40), W - 70); e = b['g'].get('e', 'grot_b')
        s = tam_para(b['g']['t'], e, x1 - x0, 300); cc = 'tinta' if b.get('claro') else 'hueso'; f('g', e=e, c=b['g'].get('c', cc), x=x0, y=base, s=s)
        if 'a' in b: f('a', e='grot_i', c=cc, x=x0 + 8, y=base - s * .78 - 26, s=min(ch, tam_para(b['a']['t'], 'grot_i', x1 - x0 - 10, ch)))
        y = base + s * .16 + 100
        for k in ('z', 'y2'):
            if k in b:
                f(k, e='grot_i', c=cc, x=x0 + (24 if b[k].get('caja') else 8), y=y, s=min(ch, tam_para(b[k]['t'], b[k].get('e', 'grot_i'), x1 - x0 - 30, ch)))
                if b[k].get('caja'): L[-1]['caja'] = b[k]['caja']; L[-1]['c'] = 'tinta'
                y += 122
    elif mol == 'barras':                                        # rótulos pegados al borde derecho
        y = b.get('y', 830)
        for i, r in enumerate(b['r']):
            s = 74; an = ancho(r['t'], 'mont', s); x = W - 60 - an
            L.append({'t': r['t'], 'w': r['w'], 'e': 'mont', 's': s, 'x': x, 'y': y + i * 118, 'rotulo': r.get('rotulo'), 'c': ['tinta', 'acento'][i % 2], 'caja': ['acento', 'tinta'][i % 2], 'an': W})
    elif mol == 'libre':
        for r in b['l']:
            r = dict(r); r['e'] = r.get('e', 'grot_i')
            if 'an' in r and not r.get('caja'): r['s'] = tam_para(r['t'], r['e'], r['an'], r.get('tope', 520))
            r.setdefault('s', ch); r.setdefault('c', 'tinta'); L.append(r)
    return L

# ───────── fotos
def tono(im):                                                    # blanco y negro duro, teñido de tinta a hueso
    g = np.asarray(im.convert('L'), np.float32) / 255; a = np.asarray(im.split()[-1], np.float32) / 255 if im.mode == 'RGBA' else np.ones_like(g)
    v = g[a > .5]; lo, hi = np.percentile(v, 2), np.percentile(v, 98); g = np.clip((g - lo) / (hi - lo + 1e-6), 0, 1); g = g * g * (3 - 2 * g) * .55 + g * .45
    return g, a

@functools.lru_cache(None)
def recorte(ruta, alto, rot=0):
    im = Image.open(D / ruta).convert('RGBA'); im = im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    g, a = tono(im); a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)), np.float32) / 255
    return (COL['tinta'] + (np.array([248, 246, 244], np.float32) - COL['tinta']) * g[..., None]), a

@functools.lru_cache(None)
def trama(ruta, w, h, cy=.5, cx=.5, luz=1.0):
    """foto a rayas diagonales de dos tintas (acento sobre tinta)"""
    im = Image.open(D / ruta).convert('RGB'); k = max(w / im.width, h / im.height); im = im.resize((math.ceil(im.width * k), math.ceil(im.height * k)), Image.LANCZOS)
    x, y = int((im.width - w) * cx), int((im.height - h) * cy); im = im.crop((x, y, x + w, y + h)).filter(ImageFilter.UnsharpMask(6, 90)); g, _ = tono(im); g = g * luz
    yy, xx = np.mgrid[0:h, 0:w]; s = np.abs(((xx + yy) / 7.0) % 1 * 2 - 1) * .74 + .13; q = np.clip((g - s) * 5 + .5, 0, 1)[..., None]
    return COL['tinta'] * (1 - q) + COL['acento'] * q

sale = lambda q: 1 - (1 - min(1, max(0, q))) ** 4                # llega rápido y frena
entra = lambda q: min(1, max(0, q)) ** 3

def sprite(img, o, t, t0, t1):
    rgb, al = recorte(o['f'], o['h'], o.get('rot', 0)); h, w = al.shape; ti = t0 + o.get('en', 0); DUR = .36
    if t < ti: return
    def pos(u):
        q = sale((u - ti) / DUR); dx, dy = {'der': (W - o['x'] + 60, 0), 'izq': (-o['x'] - w - 60, 0), 'aba': (0, H - o['y'] + 60), 'no': (0, 0)}[o.get('de', 'aba')]
        x, y = o['x'] + dx * (1 - q) + (u - ti) * o.get('deriva', 5), o['y'] + dy * (1 - q)
        if o.get('abre') and u > t1 - .4: z = entra((u - t1 + .4) / .4); x += 900 * z; y -= 700 * z
        return x, y
    a, b = pos(t), pos(t - .7 / FPS); d = math.hypot(a[0] - b[0], a[1] - b[1]); n = 1 if d < 3 else min(11, int(d / 9) + 3)
    if n == 1: return pegar(img, rgb, al, *a)
    acc, aa = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)      # desenfoque de movimiento real
    for i in range(n):
        q = i / (n - 1); x, y = int(a[0] + (b[0] - a[0]) * q), int(a[1] + (b[1] - a[1]) * q); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        if x1 > x0 and y1 > y0:
            m = al[y0 - y:y1 - y, x0 - x:x1 - x]; acc[y0:y1, x0:x1] += rgb[y0 - y:y1 - y, x0 - x:x1 - x] * m[..., None] / n; aa[y0:y1, x0:x1] += m / n
    img *= (1 - aa[..., None]); img += acc

def pegar(img, rgb, al, x, y):
    x, y = int(round(x)), int(round(y)); h, w = al.shape; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    m = al[y0 - y:y1 - y, x0 - x:x1 - x, None]; img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - m) + rgb[y0 - y:y1 - y, x0 - x:x1 - x] * m

# ───────── cámara
xx = np.arange(W, dtype=np.float32)
CORTE = P.get('luz_corte', 1010); LUZ = 1 / (1 + np.exp((xx - CORTE) / P.get('luz_suave', 26)))   # pared clara a la izquierda, negro a la derecha
def camara(n):
    f = np.asarray(Image.open(D / f'_g/f/{n + 1:05d}.jpg').convert('L'), np.float32) / 255
    fino = next((q for q in (D / f'_g/{c}/{n + 1:05d}.png' for c in ('mz', 'mf')) if q.exists()), D / '_g/no')                            # recorte final (recorte_final.py); si no está, el borrador de mascara.py
    if fino.exists(): m = np.clip((np.asarray(Image.open(fino).convert('L').filter(ImageFilter.GaussianBlur(.8)), np.float32) / 255 - .3) / .65, 0, 1)
    else: m = np.clip((np.asarray(Image.open(D / f'_g/m/{n + 1:05d}.png').convert('L').filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255 - .06) / .52, 0, 1)
    p = np.clip((f - .04) / .84, 0, 1); p = (p * p * (3 - 2 * p) * .7 + p * .3) * .92
    b = np.asarray(Image.fromarray((f * 255).astype(np.uint8)).resize((480, 270)).filter(ImageFilter.GaussianBlur(2)).resize((W, H)), np.float32) / 255
    fondo = (.21 + b * .34) * LUZ + b * .10 * (1 - LUZ); t = np.array([1, .985, .965], np.float32) * 255
    return p[..., None] * t, m, fondo[..., None] * t
def correr(a, dx):
    dx = int(dx); return a if not dx else np.concatenate([a[:, -dx:], np.repeat(a[:, -1:], -dx, 1)], 1)

NC = len(list((D / '_g/f').glob('*.jpg')))
def cuadro(n):
    t = n / FPS; E = P['escenas']; i = max(k for k, e in enumerate(E) if e['t'] <= t + 1e-6); e = E[i]; t0 = e['t']; t1 = E[i + 1]['t'] if i + 1 < len(E) else P['dur']
    bl = []
    B = e.get('b', [])
    for k, b in enumerate(B):                                    # un bloque reemplaza al anterior con corte seco ('sigue' lo deja)
        a, z = b.get('de', t0), b.get('hasta', 1e9 if b.get('sigue') or k + 1 == len(B) else B[k + 1].get('de', t0))
        if a <= t + 1e-6 < z:
            c = cabeza(round(a, 2), round(min(z, t1), 2)); dx = e.get('dx', 0) - (e.get('corre', 300) if e['tipo'] == 'insercion' else 0)
            bl += [(x, b.get('delante')) for x in colocar(b, (c[0] + dx, c[1] + dx))]
    tipo = e['tipo']
    if tipo in ('camara', 'insercion', 'solo'):
        p, m, img = camara(min(n, NC - 1)); img = img.copy()
        if tipo == 'solo': img[:] = COL['hueso']
        if e.get('dx') and tipo == 'solo': p, m = correr(p, e['dx']), correr(m, e['dx'])
        if tipo == 'insercion':
            q = sale((t - t0) / .4); dx = -e.get('corre', 300) * q; p, m, img = correr(p, dx), correr(m, dx), correr(img, dx).copy()
            x0 = e.get('x', 470); w = W - x0; tr = trama(e['f'], w, H, e.get('cy', .5), e.get('cx', .5), e.get('luz', .72)); x = int(x0 + w * (1 - q)); img[:, x:] = tr[:, :W - x]
        for x, del_ in bl:
            if not del_: texto(img, x, t, tipo != 'solo')
        if e.get('destello') and n in (0, 2, 4): p = np.full_like(p, 255)
        img = img * (1 - m[..., None]) + p * m[..., None]
        for x, del_ in bl:
            if del_: texto(img, x, t, False)
    elif tipo == 'lienzo':
        img = np.empty((H, W, 3), np.float32); img[:] = COL[e['fondo']]; z = entra((t - t1 + .4) / .4) if e.get('abre') and t > t1 - .4 else 0
        for x, del_ in bl:
            if not del_:
                x = dict(x); x['x'] += z * (-900 if x.get('abre', -1) < 0 else 900) if z else 0; texto(img, x, t, False)
        for o in e.get('fotos', []): sprite(img, o, t, t0, t1)
        for x, del_ in bl:
            if del_: texto(img, x, t, False)
    elif tipo == 'numero':
        img = np.empty((H, W, 3), np.float32); img[:] = COL[e['fondo']]; s = 560; M, _, asc, mm, an = linea(e['n'], 'num', s)
        poner(img, M, W / 2 - an / 2 - mm, H / 2 + s * .36 - asc, COL[e.get('c', 'tinta')])
    elif tipo == 'columnas':
        img = np.empty((H, W, 3), np.float32); img[:] = COL['tinta']; c = e['c']; w = W // len(c)
        for k, o in enumerate(c):
            q = sale((t - o['en']) / .36) if t >= o['en'] else 0
            if q:
                tr = trama(o['f'], w, H, o.get('cy', .5), o.get('cx', .5)); y = int(H * (1 - q)); img[y:, k * w:(k + 1) * w] = tr[:H - y]
        for k, o in enumerate(c):
            if t >= o['en'] + .1: texto(img, {'t': o['t'], 'w': o['w'], 'e': 'mont', 's': 64, 'x': k * w + 40, 'y': 960, 'c': 'hueso' if k == len(c) - 1 else 'acento', 'caja': 'tinta'}, t, False)
    return np.clip(img, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    sal = sys.argv[2]
    if '--en' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--en') + 1].split(',')]; c = 4; w, h = 640, 360; im = Image.new('RGB', (c * w, math.ceil(len(ts) / c) * h))
        for i, t in enumerate(ts): im.paste(Image.fromarray(cuadro(int(round(t * FPS)))).resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
        im.save(sal, quality=90); sys.exit()
    if '--parte' in sys.argv:
        a, b = map(int, sys.argv[sys.argv.index('--parte') + 1].split('-'))
        ff = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', sal], stdin=sp.PIPE)
        for n in range(a, b): ff.stdin.write(cuadro(n).tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
    N = int(round(P['dur'] * FPS)); K = 5; lim = [N * k // K for k in range(K + 1)]
    ps = [sp.Popen([sys.executable, __file__, str(PLAN), f'{sal}.{k}.mp4', '--parte', f'{lim[k]}-{lim[k + 1]}']) for k in range(K)]
    assert not any([p.wait() for p in ps]); lst = Path(sal + '.txt'); lst.write_text(''.join(f"file '{Path(sal).resolve().as_posix()}.{k}.mp4'\n" for k in range(K)), encoding='utf8')
    sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', sal], check=True); lst.unlink(); [Path(f'{sal}.{k}.mp4').unlink() for k in range(K)]
