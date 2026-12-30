"""Edición «reality horizontal»: color de cine + papelitos recortados + tele vieja + fotos sobre la mesa + nombre gigante con video adentro.
uso: reality.py plan.json mudo.mp4             render completo (por escenas, con caché)
     reality.py plan.json hoja.jpg --en 0.5,3   solo esos segundos, en una hoja
Lee _g/f (cuadros 1920x1080), _g/m (máscaras) y palabras.json junto al plan."""
import sys, json, math, unicodedata, subprocess as sp, functools, hashlib
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
AQUI = Path(__file__).parent; PLAN = Path(sys.argv[1]).resolve(); D = PLAN.parent
P = json.load(open(PLAN)); PAL = json.load(open(D / 'palabras.json')); W, H, FPS = 1920, 1080, 30
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
COL = {k: hexa(v) for k, v in P['colores'].items()}               # papel, tinta, acento
NC = len(list((D / '_g/f').glob('*.jpg'))); CARA = P.get('cara', [960, 400])
suave = lambda q: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, q)))
frena = lambda q: 1 - (1 - min(1, max(0, q))) ** 4
nace = lambda k: PAL[k][1] - P.get('antes', .07)

@functools.lru_cache(None)
def fuente(tam, peso=780):
    f = ImageFont.truetype(str(AQUI / 'fuentes/InterTight.ttf'), int(tam)); f.set_variation_by_axes([peso]); return f
@functools.lru_cache(None)
def ruido(h, w, s, semilla):
    r = np.random.default_rng(semilla).normal(0, 1, (max(2, int(h / s) + 2), max(2, int(w / s) + 2))).astype(np.float32); return cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC)

# ───────── papelitos y palabras
@functools.lru_cache(None)
def papelito(t, s, color='papel', rot=0.0):
    """recorte de papel con borde irregular, fibra y sombra corta -> rgb, alfa"""
    sem = sum(map(ord, t)) + int(s); rg = np.random.default_rng(sem); f = fuente(s); an = int(f.getlength(t) - .004 * s * len(t)); px, m = int(s * .34), 26
    w, h = an + 2 * px, int(s * 1.42); im = Image.new('L', (w + 2 * m, h + 2 * m)); d = ImageDraw.Draw(im); n = max(4, w // 14); j = lambda: rg.uniform(-1.6, 1.6); inc = rg.uniform(-2.5, 2.5, 4)
    d.polygon([(m + w * i / n, m + inc[0] * i / n + j()) for i in range(n + 1)] + [(m + w + inc[1] + j(), m + h * i / 4) for i in range(1, 4)] + [(m + w * i / n, m + h + inc[2] * i / n + j()) for i in range(n, -1, -1)] + [(m + inc[3] + j(), m + h * i / 4) for i in range(3, 0, -1)], fill=255)
    a = np.asarray(im, np.float32) / 255; tx = Image.new('L', im.size); d = ImageDraw.Draw(tx); x = m + px
    for c in t: d.text((x, m + h * .5 + s * .355), c, font=f, fill=255, anchor='ls'); x += f.getlength(c) - .004 * s
    tx = np.asarray(tx, np.float32)[..., None] / 255; hh, ww = a.shape
    base = COL[color] * (1 + .022 * ruido(hh, ww, 2, sem) + .03 * ruido(hh, ww, 38, sem + 1))[..., None]
    return girar(base * (1 - tx) + COL['tinta'] * tx, a, rot, .5)
@functools.lru_cache(None)
def pintada(t, s, color='papel', rot=0.0, sombra=.55, junta=.022):
    """palabra grande sin papel, impresa y gastada"""
    f = fuente(s, 800); m = int(s * .22) + 14; w = int(sum(f.getlength(c) - junta * s for c in t)); im = Image.new('L', (w + 2 * m, int(s * 1.25) + 2 * m)); d = ImageDraw.Draw(im); x = m
    for c in t: d.text((x, m + s * .95), c, font=f, fill=255, anchor='ls'); x += f.getlength(c) - junta * s
    a = np.asarray(im, np.float32) / 255; h, w = a.shape; sem = sum(map(ord, t)); g = ruido(h, w, max(3, s / 26), sem) + .5 * ruido(h, w, 2, sem + 3)
    a = a * np.clip((2.35 - g) * 3, 0, 1); return girar(COL[color] * (1 + .045 * ruido(h, w, 3, sem + 5) + .03 * ruido(h, w, 60, sem + 6))[..., None], a, rot, sombra)
def girar(rgb, a, rot, sombra):
    h, w = a.shape
    if rot:
        c, s = abs(math.cos(math.radians(rot))), abs(math.sin(math.radians(rot))); nw, nh = int(w * c + h * s) + 2, int(w * s + h * c) + 2; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, 1); M[:, 2] += [(nw - w) / 2, (nh - h) / 2]
        rgb = cv2.warpAffine(rgb.astype(np.float32), M, (nw, nh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(a, M, (nw, nh), flags=cv2.INTER_LINEAR)
    so = cv2.GaussianBlur(np.roll(a, (5, 3), (0, 1)), (0, 0), 6) * sombra; al = a + so * (1 - a); return rgb * (a / np.maximum(al, 1e-4))[..., None], al
def pegar(img, rgb, a, cx, cy, esc=1.0, op=1.0, tapa=None):
    """pega centrado; 'tapa' = máscara de la persona que queda por delante"""
    if esc != 1: rgb, a = cv2.resize(rgb, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_LINEAR), cv2.resize(a, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA if esc < 1 else cv2.INTER_LINEAR)
    h, w = a.shape; x, y = int(round(cx - w / 2)), int(round(cy - h / 2)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    m = a[y0 - y:y1 - y, x0 - x:x1 - x] * op
    if tapa is not None: m = m * (1 - tapa[y0:y1, x0:x1])
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - m[..., None]) + rgb[y0 - y:y1 - y, x0 - x:x1 - x] * m[..., None]
def estampar(img, r, t, nac, tapa=None):
    """un papelito nace en 2 cuadros (barrido y ya) y se queda quieto"""
    k = int(round((t - nac) * FPS))
    if k < 0: return
    rgb, a = (pintada if r.get('pinta') else papelito)(r['t'], r['s'], r.get('c', 'papel'), r.get('rot', 0))
    if k == 0: a = cv2.blur(a, (1, max(3, a.shape[0] // 2))) * .75; rgb = cv2.blur(rgb, (max(3, a.shape[0] // 3), 1))
    pegar(img, rgb, a, r['x'], r['y'], 1.07 if k == 1 else 1, 1, tapa)
def fila(it, s, cx, y):
    """renglón de papelitos centrado: '~palabra' va sin papel, '!palabra' va en el color de acento"""
    R = []; x = 0
    for i, (t, w) in enumerate(it):
        pin, ac = t[0] == '~', t[0] == '!'; t = t.lstrip('~!'); f = fuente(s * (1.22 if pin else 1), 800 if pin else 780); an = f.getlength(t) - (.022 * 1.22 if pin else .004) * s * len(t) + (0 if pin else .68 * s)
        x += s * .16 if pin else 0; R.append({'t': t, 'w': w, 's': int(s * 1.22) if pin else s, 'pinta': pin, 'c': 'acento' if ac else 'papel', 'x': x + an / 2, 'y': y + [-2, 3, -4, 2][i % 4], 'rot': 0 if pin else [.6, -.9, .8, -.5][(i + len(t)) % 4]}); x += an + s * (.24 if pin else .1)
    for r in R: r['x'] += cx - x / 2
    return R
def textos(img, e, t, t1, tapa=None):
    for g in e.get('detras', []):                                 # palabra gigante detrás de la cabeza
        if nace(g['w']) <= t + 1e-6: estampar(img, {'pinta': 1, 's': 300, 'x': W / 2, 'y': 330, **g}, t, nace(g['w']), tapa)
    F = e.get('pie', []); F = F if F and isinstance(F[0], dict) else ([{'p': F}] if F else [])
    for i, b in enumerate(F):                                     # renglones del pie: el siguiente borra al anterior
        if i + 1 < len(F) and t >= nace(F[i + 1]['p'][0][1]): continue
        for r in fila(b['p'], e.get('s', 58), b.get('x', W / 2), b.get('y', e.get('y', 968))): estampar(img, r, t, nace(r['w']))
    for r in e.get('p', []): estampar(img, {'s': 74, **r}, t, nace(r['w']) if 'w' in r else r['en'])

# ───────── color
def grado(f, k=1.0):
    """color de cine: baja la luz, sombras frías, piel cálida, esquinas oscuras"""
    f = np.clip(f / 255, 0, 1); l = f @ np.array([.299, .587, .114], np.float32); f = l[..., None] + (f - l[..., None]) * .84; c = np.clip(f, 0, 1) ** 1.16; c = c * c * (3 - 2 * c) * .5 + c * .5; s = np.clip(1 - l * 2.1, 0, 1)[..., None]
    c = c * (1 - s * np.array([.30, .10, .02], np.float32)) + s * np.array([.004, .014, .022], np.float32); return c * VIN[..., None] * 255 * k
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIN = 1 - .42 * np.clip(((xx - W / 2) / W * 1.75) ** 2 + ((yy - H * .46) / H * 1.5) ** 2, 0, 1) ** 1.4
def leer(p): return cv2.cvtColor(cv2.imread(str(p), cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB).astype(np.float32)
@functools.lru_cache(3)
def cuadro_base(n):
    n = min(max(n, 0), NC - 1); fino = D / f'_g/mf/{n + 1:05d}.png'; r = D / f'_g/m/{n + 1:05d}.png'; f = leer(D / f'_g/f/{n + 1:05d}.jpg')
    if fino.exists(): return f, cv2.imread(str(fino), 0).astype(np.float32) / 255
    return f, np.clip((cv2.GaussianBlur(cv2.imread(str(r), 0).astype(np.float32) / 255, (0, 0), 1.2) - .06) / .52, 0, 1) if r.exists() else np.zeros((H, W), np.float32)
def camara(n, z, foco=None, ancla=None):
    """acerca hacia la cara; ancla = en qué punto de la pantalla queda la cara"""
    f, m = cuadro_base(n); fx, fy = foco or CARA; ax, ay = ancla or (fx, fy)
    tx = min(0, max(W - W * z, ax - fx * z)); ty = min(0, max(H - H * z, ay - fy * z)); M = np.array([[z, 0, tx], [0, z, ty]], np.float32)
    f, m = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(m, M, (W, H))
    return grado(f), m, (fx * z + tx, fy * z + ty)
@functools.lru_cache(None)
def foto(ruta, w, h, cx=.5, cy=.5, z=1.0):
    im = leer(D / ruta); hh, ww = im.shape[:2]; k = max(w / ww, h / hh) * z; cw, ch = w / k, h / k; x, y = (ww - cw) * cx, (hh - ch) * cy
    return cv2.warpAffine(im, np.array([[k, 0, -x * k], [0, k, -y * k]], np.float32), (w, h), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(None)
def negro(): return np.clip(np.array([15, 13, 16], np.float32) * (1 + .13 * ruido(H, W, 90, 1) + .10 * ruido(H, W, 9, 2) + .16 * ruido(H, W, 2, 3))[..., None], 0, 60)
def gris(a): return np.repeat((a @ np.array([.299, .587, .114], np.float32))[..., None], 3, 2)
def trazo(img, pts, q, color, g):
    """línea a mano que se dibuja: q = avance 0–1"""
    if q <= 0: return
    p = np.array(pts, np.float32); u = np.linspace(0, len(p) - 1, 70); C = []
    for v in u:
        i = min(int(v), len(p) - 2); f = v - i; a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]; C.append(.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    C = np.array(C)[:max(2, int(70 * min(1, q)))]; m = np.zeros(img.shape[:2], np.uint8)
    for i in range(len(C) - 1): cv2.line(m, tuple(int(v) for v in C[i]), tuple(int(v) for v in C[i + 1]), 255, max(2, int(g * (1 + .28 * math.sin(i * .37 + pts[0][0])))), cv2.LINE_AA)
    a = (m.astype(np.float32) / 255)[..., None]; img[:] = img * (1 - a) + color * a
def flecha(img, pts, q, color, g):
    trazo(img, pts, q / .7, color, g)
    if q > .7:
        a, b = np.array(pts[-2], float), np.array(pts[-1], float); v = (a - b) / max(1, np.hypot(*(a - b))) * g * 5.5
        for an in (.62, -.62): r = np.array([v[0] * math.cos(an) - v[1] * math.sin(an), v[0] * math.sin(an) + v[1] * math.cos(an)]); trazo(img, [tuple(b), tuple(b + r)], (q - .7) / .3, color, g)
def caja_sel(img, c, g=5):
    """marco de selección blanco con sus 8 tiradores; c = 4 esquinas"""
    c = np.array(c, np.float32); cv2.polylines(img, [c.astype(np.int32)], True, (250, 250, 250), g, cv2.LINE_AA); ux = (c[1] - c[0]) / np.hypot(*(c[1] - c[0])); uy = np.array([-ux[1], ux[0]])
    for p in list(c) + [(c[i] + c[(i + 1) % 4]) / 2 for i in range(4)]: cv2.fillConvexPoly(img, np.array([p + ux * a * 11 + uy * b * 11 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]).astype(np.int32), (250, 250, 250), cv2.LINE_AA)
def cursor(img, x, y, s=2.6):
    p = np.array([(0, 0), (0, 17), (4, 13), (7, 20), (10, 19), (7, 12), (12, 12)], np.float32) * s + [x, y]; cv2.fillPoly(img, [p.astype(np.int32)], (18, 16, 20), cv2.LINE_AA); cv2.polylines(img, [p.astype(np.int32)], True, (250, 250, 250), 4, cv2.LINE_AA)

# ───────── tele vieja
@functools.lru_cache(None)
def lente():
    x, y = (xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2); r = x * x + y * y; k = 1.05 + .055 * r + .035 * r * r; u, v = x * k, y * k
    d = np.maximum(np.abs(u), np.abs(v)); a = np.clip((1.0 - d) * 90, 0, 1); esq = np.clip((1.93 - np.abs(u) - np.abs(v)) * 24, 0, 1); return ((u + 1) * W / 2).astype(np.float32), ((v + 1) * H / 2).astype(np.float32), a * esq * (1 - .38 * np.clip(d, 0, 1) ** 5)
def tele(e, t, t0, t1):
    k = int(round((t - t0) * FPS)); z = 1.04 + .05 * (t - t0); c = foto(e['f'], W, H, e.get('cx', .5), e.get('cy', .5), e.get('z', 1.0)) * e.get('luz', .68)
    c = cv2.warpAffine(c, cv2.getRotationMatrix2D((W / 2, H / 2), 0, z), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if e.get('txt') and t >= nace(e['w']): pegar(c, *pintada(e['txt'], e.get('st', 230), 'acento', 0, .9), e.get('x', W / 2), e.get('ty', H / 2))
    if e.get('borde'):
        for y in (118, H - 118):
            for i in range(9): pegar(c, *pintada(e['borde'], 58, 'papel', 0, .9), W / 2 + (i - 4) * 196, y)
    mx, my, a = lente(); c = np.dstack([cv2.remap(c[..., i], mx + (i - 1) * 2.6, my, cv2.INTER_LINEAR) for i in range(3)]); c = c * (.80 + .20 * np.sin(yy * math.pi / 2.5))[..., None] * 1.1
    if k < 2: c = c * [2.6, 1.6][k] + [70, 26][k]
    c = c * a[..., None] + np.array([5, 8, 10], np.float32); fu = t1 - t
    return c * (.25 if fu < 1.5 / FPS else 1)

# ───────── fotos sobre la mesa: arranca pegada al cuadro congelado y la cámara se aleja
@functools.lru_cache(4)
def mesa_lienzo(ie):
    e = P['escenas'][ie]; MW, MH = 3600, 2100; g = np.mgrid[0:MH, 0:MW].astype(np.float32); veta = np.sin(g[0] / 34 + 1.6 * ruido(MH, MW, 260, 5) + .4 * ruido(MH, MW, 40, 6))
    m = np.array([44, 29, 21], np.float32) * (1 + .16 * veta + .10 * ruido(MH, MW, 3, 7) + .12 * ruido(MH, MW, 120, 8))[..., None]
    for f in e['fotos']:
        w, h, b = f['w'], f['h'], f.get('b', 26); im = grado_foto(cuadro_congelado(ie) if f['f'] == 'camara' else foto(f['f'], w, h, f.get('cx', .5), f.get('cy', .5), f.get('z', 1)), w, h)
        bb = b * (3 if f.get('polaroid') else 1); q = np.empty((h + b + bb, w + 2 * b, 3), np.float32); q[:] = np.array([232, 226, 212], np.float32); q *= (1 + .02 * ruido(q.shape[0], q.shape[1], 2, 9))[..., None]; q[b:b + h, b:b + w] = im
        if f.get('rotulo'): pegar_en(q, *pintada(f['rotulo'], int(bb * .56), 'tinta', 0, 0, .01), q.shape[1] / 2, b + h + bb * .5)
        M = cv2.getRotationMatrix2D((w / 2 + b, h / 2 + b), f.get('rot', 0), 1); M[:, 2] += [f['x'] - w / 2 - b, f['y'] - h / 2 - b]; a = cv2.warpAffine(np.ones(q.shape[:2], np.float32), M, (MW, MH), flags=cv2.INTER_LINEAR); q = cv2.warpAffine(q, M, (MW, MH), flags=cv2.INTER_LINEAR)
        s = cv2.resize(cv2.GaussianBlur(cv2.resize(a, (MW // 4, MH // 4)), (0, 0), 7), (MW, MH)); s = np.roll(s, (22, 16), (0, 1)); m *= (1 - .7 * s)[..., None]; m = m * (1 - a[..., None]) + q * 1.0 * (a[..., None] > 0) * a[..., None]
    return m
def pegar_en(q, rgb, a, cx, cy):
    h, w = a.shape; x, y = int(cx - w / 2), int(cy - h / 2); y0, y1, x0, x1 = max(0, y), min(q.shape[0], y + h), max(0, x), min(q.shape[1], x + w); m = a[y0 - y:y1 - y, x0 - x:x1 - x, None]; q[y0:y1, x0:x1] = q[y0:y1, x0:x1] * (1 - m) + rgb[y0 - y:y1 - y, x0 - x:x1 - x] * m
def grado_foto(im, w, h):
    if im.shape[:2] != (h, w): im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
    f = np.clip(im / 255, 0, 1); l = f @ np.array([.299, .587, .114], np.float32); return np.clip(l[..., None] + (f - l[..., None]) * .9, 0, 1) ** 1.1 * 245
@functools.lru_cache(4)
def cuadro_congelado(ie): e = P['escenas'][ie]; return camara(int(round(e['t'] * FPS)) - 1, e.get('z', 1.1))[0]
def mesa(ie, e, t, t0):
    m = mesa_lienzo(ie); C = e['cam']                              # cada paso: en, x, y, z, rot, dur
    def vista(u):
        v = np.array(C[0]['v'], float)
        for a in C[1:]: v = v + (np.array(a['v'], float) - v) * (suave if a.get('suave') else frena)((u - a['en']) / a.get('dur', .5))
        return v
    def tomar(v): x, y, z, r = v; M = cv2.getRotationMatrix2D((x, y), r, z); M[:, 2] += [W / 2 - x, H / 2 - y]; return cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), M
    a, b = vista(t), vista(t - .6 / FPS); vel = abs(a[2] - b[2]) * 900 + math.hypot(a[0] - b[0], a[1] - b[1]) * a[2]; n = min(9, 1 + int(vel / 7)); img = sum(tomar(a + (b - a) * i / max(1, n))[0] for i in range(n)) / n; M = tomar(a)[1]
    luz = 1.12 - .85 * np.clip(np.hypot((xx - W * .44) / W, (yy - H * .42) / H * .8) * 1.45, 0, 1) ** 1.7; l = suave((t - t0) / .4); img = img * (1 - l + luz * l)[..., None]
    for f in e.get('flechas', []):
        q = (t - f['en']) / f.get('dur', .3)
        if q > 0: flecha(img, [tuple(M @ np.array([*p, 1.0])) for p in f['pts']], q, COL[f.get('c', 'acento')], int(f.get('g', 13) * a[2]))
    return img

# ───────── nombre gigante con el video adentro de las letras (letras propias, talladas en ángulo)
LET = {'N': [[(0, 0), (30, 0), (66, 52), (66, 0), (100, 0), (96, 100), (68, 100), (32, 50), (34, 100), (2, 96)]], 'I': [[(0, 4), (100, 0), (92, 100), (6, 96)]], 'C': [[(14, 0), (100, 6), (94, 34), (46, 30), (36, 44), (38, 64), (96, 66), (100, 98), (20, 100), (0, 78), (2, 20)]],
       'H': [[(0, 0), (33, 3), (34, 36), (66, 34), (66, 0), (100, 4), (97, 100), (67, 97), (66, 64), (35, 66), (33, 100), (4, 97)]], 'O': [[(18, 0), (86, 4), (100, 26), (96, 80), (80, 100), (16, 97), (0, 74), (3, 20)], [(38, 32), (64, 34), (64, 66), (36, 64)]], 'L': [[(0, 0), (36, 4), (38, 64), (100, 62), (96, 100), (4, 97)]],
       'G': [[(16, 0), (98, 5), (94, 32), (44, 30), (35, 44), (37, 66), (62, 68), (62, 60), (50, 58), (51, 42), (100, 44), (96, 98), (18, 100), (0, 78), (2, 18)]], 'A': [[(28, 0), (74, 3), (100, 100), (68, 97), (64, 78), (37, 78), (33, 100), (0, 97)], [(46, 34), (56, 34), (61, 56), (41, 56)]],
       'E': [[(0, 0), (100, 4), (96, 30), (38, 29), (38, 38), (84, 39), (82, 62), (38, 62), (38, 71), (100, 70), (96, 100), (4, 97)]], 'R': [[(0, 0), (78, 3), (98, 24), (92, 52), (76, 60), (100, 100), (64, 97), (44, 66), (36, 66), (35, 100), (4, 97)], [(36, 27), (62, 28), (62, 42), (36, 42)]], 'S': [[(14, 0), (100, 5), (95, 31), (40, 30), (40, 38), (84, 39), (100, 56), (94, 90), (80, 100), (0, 96), (5, 69), (60, 70), (60, 62), (14, 61), (0, 44), (3, 14)]],
       'T': [[(0, 0), (100, 4), (97, 33), (67, 32), (65, 100), (33, 97), (35, 32), (3, 31)]], 'V': [[(0, 3), (36, 0), (51, 58), (66, 0), (100, 4), (68, 100), (34, 97)]], 'D': [[(0, 0), (70, 3), (100, 28), (96, 76), (72, 100), (4, 97)], [(37, 31), (58, 32), (63, 42), (62, 60), (55, 69), (37, 68)]], 'M': [[(0, 0), (28, 0), (50, 44), (72, 0), (100, 3), (96, 100), (70, 98), (69, 52), (52, 84), (33, 52), (31, 100), (4, 97)]],
       'U': [[(0, 0), (36, 3), (38, 64), (63, 64), (64, 0), (100, 4), (96, 80), (80, 100), (18, 98), (2, 80)]], 'P': [[(0, 0), (80, 3), (100, 26), (94, 58), (76, 70), (37, 68), (35, 100), (4, 97)], [(37, 28), (63, 29), (63, 43), (37, 43)]]}
TIL = [(40, -30), (88, -34), (60, -10), (36, -10)]
LET.update({'B': [[(0, 0), (78, 3), (95, 22), (86, 47), (100, 62), (96, 88), (78, 100), (4, 97)], [(36, 25), (60, 26), (60, 39), (36, 39)], [(36, 60), (63, 60), (63, 74), (36, 74)]], 'F': [[(0, 0), (100, 4), (96, 32), (38, 31), (38, 44), (84, 45), (82, 70), (38, 69), (36, 100), (4, 97)]],
       'J': [[(30, 0), (100, 3), (97, 80), (80, 100), (16, 98), (0, 78), (3, 58), (34, 60), (36, 69), (62, 69), (64, 32), (28, 31)]], 'K': [[(0, 0), (33, 2), (34, 38), (62, 0), (100, 3), (64, 48), (100, 98), (63, 100), (36, 62), (33, 100), (4, 97)]],
       'Q': [[(18, 0), (86, 4), (100, 26), (97, 72), (89, 82), (100, 93), (82, 100), (72, 94), (16, 97), (0, 74), (3, 20)], [(38, 32), (64, 34), (64, 62), (36, 64)]], 'W': [[(0, 0), (28, 0), (33, 58), (50, 20), (66, 58), (72, 0), (100, 3), (88, 100), (62, 97), (50, 66), (37, 100), (11, 97)]],
       'X': [[(0, 0), (36, 2), (51, 30), (66, 0), (100, 4), (70, 50), (100, 98), (64, 100), (49, 70), (33, 100), (0, 96), (30, 49)]], 'Y': [[(0, 0), (36, 3), (50, 36), (66, 0), (100, 4), (66, 62), (65, 100), (33, 97), (34, 62)]], 'Z': [[(3, 0), (100, 3), (97, 28), (46, 69), (100, 68), (96, 100), (0, 97), (3, 72), (54, 31), (4, 30)]]})
VIR = [(12, -8), (32, -32), (62, -22), (86, -36), (82, -12), (62, -2), (36, -12), (20, 0)]
def letra(c):
    """dibujo de la letra y su tilde (Á É Í Ó Ú, Ü sin puntos, Ñ con virgulilla)"""
    b = unicodedata.normalize('NFD', c.upper())[0]
    if b not in LET: raise SystemExit(f'La letra «{c}» no se puede tallar en la escena «nombre»: usa solo letras de la A a la Z, Ñ y tildes.')
    return LET[b], VIR if c.upper() == 'Ñ' else TIL if c.upper() in 'ÁÉÍÓÚ' else None
def nombre(e, t, t0, n):
    k = int(round((t - t0) * FPS)); n0 = int(round(t0 * FPS)); z = 1.16 + .05 * (t - t0); base, _, c = camara(n0, z); bn = gris(base) * 1.55 + 14; img = bn.copy()
    R = e['filas']; q = [0, .15, .55, .8, .94, 1][min(k, 5)]; lado = 250 + (e.get('lado', 560) - 250) * q; an = e.get('rot', -11) * q; ca, sa = math.cos(math.radians(an)), math.sin(math.radians(an)); L = []; mg = 34; alto = (H - 2 * mg - (len(R) - 1) * 26 - 40) / len(R)
    for i, fi in enumerate(R):                                    # cada letra ocupa su celda; el hueco '_' es donde va la cara
        pes = [e.get('hueco', 2.5) if x == '_' else .55 if x == 'I' or x == 'Í' else 1 for x in fi]; u = (W - 2 * mg - 14 * (len(fi) - 1)) / sum(pes); x = mg
        for c0, pe in zip(fi, pes):
            if c0 != '_':
                y = mg + 40 + i * (alto + 26); f = lambda p: (x + p[0] / 100 * u * pe, y + p[1] / 100 * alto); L.append([np.array([f(p) for p in s], np.int32) for s in letra(c0)[0]] + ([np.array([(x + p[0] / 100 * u * pe, y + p[1] * (1.1 if i == 0 else .66)) for p in letra(c0)[1]], np.int32)] if letra(c0)[1] else []))
            x += u * pe + 14
    ver = L[:max(0, (k - 1) * 3)]
    if ver:
        m = np.zeros((H, W), np.uint8)
        for s in ver: cv2.fillPoly(m, s, 255, cv2.LINE_AA)
        if k >= 2 + math.ceil(len(L) / 3): img = bn * (m[..., None] / 255.0) + np.array([8, 7, 9], np.float32) * (1 - m[..., None] / 255.0)
        for s in ver: cv2.polylines(img, s, True, tuple(float(v) for v in COL['acento']), 9, cv2.LINE_AA)
    cx, cy = e.get('centro', [W / 2, H / 2 + 10]); cx = c[0] + (cx - c[0]) * q; cy = c[1] + (cy - c[1]) * q; esc = lado / e.get('rostro', 430); M = np.array([[ca * esc, -sa * esc, cx - (ca * c[0] - sa * c[1]) * esc], [sa * esc, ca * esc, cy - (sa * c[0] + ca * c[1]) * esc]], np.float32)
    r = cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * (1.9 if k in (0, 2) else 1.02); es = [(cx + (a * ca - b * sa) * lado / 2, cy + (a * sa + b * ca) * lado / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    m = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(m, np.array(es, np.int32), 255, cv2.LINE_AA); a = m[..., None] / 255.0; img = (img * (1 - a) + r * a).astype(np.float32).copy(); caja_sel(img, es); return img

# ───────── la palabra que estalla
def explota(e, t, t0, n):
    u = t - t0; b, _, _ = camara(int(round(t0 * FPS)), e.get('z', 1.0)); hu = max(0, 1 - u / .2); img = negro() + (np.array([60, 26, 16], np.float32) * np.exp(-((xx - W / 2) ** 2 + (yy - H * .4) ** 2) / 260000)[..., None]) * max(0, 1 - u / .8)
    if u < .13: img = b * .55 + img * .45
    img = img * (1 - hu * .72) + np.array([205, 200, 192], np.float32) * hu * .72; rg = np.random.default_rng(7); av = frena(u / .5) * .62 + u * .55
    for i in range(150):                                          # papel picado
        an, v, s, g = rg.uniform(0, 6.28), rg.uniform(200, 1500), rg.uniform(5, 24), rg.uniform(0, 6.28); x, y = W / 2 + math.cos(an) * v * av * 1.2, H * .4 + math.sin(an) * v * av * .8 + 420 * u * u; c = COL['acento'] if i % 6 == 0 else COL['papel']; p = [(x + math.cos(g + j * 1.57 + rg.uniform(-.3, .3)) * s, y + math.sin(g + j * 1.57) * s * .8) for j in range(4)]; cv2.fillConvexPoly(img, np.array(p, np.int32), tuple(float(v) for v in c), cv2.LINE_AA)
    T = e['palabra']; s = e.get('s', 330); f = fuente(s, 800); A = [f.getlength(c) for c in T]; x = W / 2 - sum(A) / 2
    for i, c in enumerate(T):
        cx = x + A[i] / 2; x += A[i]; d = (cx - W / 2); g = rg.uniform(-1, 1); pegar(img, *pintada(c, s, 'papel', round(g * 58 * av), .5), cx + d * av * .75, H * .4 + rg.uniform(-150, 190) * av + 380 * u * u) if c != ' ' else None
    return img

def cuadro(n):
    t = n / FPS; E = P['escenas']; i = max(k for k, e in enumerate(E) if e['t'] <= t + 1e-6); e = E[i]; t0 = e['t']; t1 = E[i + 1]['t'] if i + 1 < len(E) else P['dur']; tp = e['tipo']; tapa = None; q = (t - t0) / max(.01, t1 - t0)
    if tp == 'camara':
        z0, z1 = e.get('zoom', [1.0, 1.04]); z = z0 + (z1 - z0) * (frena(q * 2.2) if e.get('golpe') else q); img, tapa, _ = camara(n, z, None, e.get('ancla'))
    elif tp == 'tele': img = tele(e, t, t0, t1)
    elif tp == 'mesa': img = mesa(i, e, t, t0)
    elif tp == 'nombre': img = nombre(e, t, t0, n)
    elif tp == 'explota': img = explota(e, t, t0, n)
    elif tp == 'foto':                                            # foto real a pantalla completa; el marco elige el detalle y lo demás pierde el color
        z = 1.0 + .05 * q; M = cv2.getRotationMatrix2D((W * e.get('hx', .5), H / 2), 0, z); img = cv2.warpAffine(grado(foto(e['f'], W, H, e.get('cx', .5), e.get('cy', .5), e.get('z', 1)), 1.12), M, (W, H), borderMode=cv2.BORDER_REPLICATE)
        if e.get('marco') and t >= e['marco']['en']:
            g = frena((t - e['marco']['en']) / .3); d = np.array(e['marco']['c'], np.float32); d = (M[:, :2] @ d.T).T + M[:, 2]; c = np.array([(60, 60), (W - 60, 60), (W - 60, H - 60), (60, H - 60)], np.float32); c = c + (d - c) * g; m = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(m, c.astype(np.int32), 255, cv2.LINE_AA); a = m[..., None] / 255.0
            img = (gris(img) * .5 * (1 - a) + img * 1.12 * a).astype(np.float32).copy(); caja_sel(img, c)
    elif tp == 'tarjeta':                                         # fondo negro: foto con borde de papel o recorte suelto
        img = negro().copy(); 
        for o in e['o']:
            k = t - o.get('en', t0)
            if k < 0: continue
            rgb, a = objeto(json.dumps(o)); g = frena(k / .3); pegar(img, rgb, a, o['x'] + (1 - g) * o.get('dx', 0), o['y'] + (1 - g) * o.get('dy', 160) - 8 * k, 1 + .06 * (1 - g))
    img = img.astype(np.float32).copy() if not img.flags['C_CONTIGUOUS'] or not img.flags['WRITEABLE'] else img.astype(np.float32)
    for o in e.get('ovalos', []):                                 # círculo a mano alrededor de una palabra
        a = [(o['x'] + math.cos(v) * o['rx'] * (1 + .03 * v / 6), o['y'] + math.sin(v) * o['ry'] * (1 + .05 * v / 6)) for v in np.linspace(-2.6, 4.0, 14)]; trazo(img, a, (t - o['en']) / .3, COL[o.get('c', 'acento')], o.get('g', 9))
    textos(img, e, t, t1, tapa)
    if e.get('cursor'):
        c = e['cursor']; g = suave((t - c['en']) / .4)
        if t >= c['en']: cursor(img, c['de'][0] + (c['a'][0] - c['de'][0]) * g, c['de'][1] + (c['a'][1] - c['de'][1]) * g)
    if tp != 'tele': img += (np.random.default_rng(n).normal(0, 1, (H // 2, W // 2)).astype(np.float32).repeat(2, 0).repeat(2, 1) * 2.6)[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)
@functools.lru_cache(None)
def objeto(js):
    o = json.loads(js)
    if o['f'].endswith('.png'):
        im = cv2.cvtColor(cv2.imread(str(D / o['f']), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32); k = o['h'] / im.shape[0]; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); a = cv2.copyMakeBorder(im[..., 3] / 255, 30, 30, 30, 30, cv2.BORDER_CONSTANT); return girar(cv2.copyMakeBorder(im[..., :3], 30, 30, 30, 30, cv2.BORDER_REPLICATE), cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3))), (0, 0), .8), o.get('rot', 0), .6)
    w, h, b, m = o['w'], o['h'], 14, 30; q = np.empty((h + 2 * b + 2 * m, w + 2 * b + 2 * m, 3), np.float32); q[:] = COL['papel']; q[m + b:m + b + h, m + b:m + b + w] = grado_foto(foto(o['f'], w, h, o.get('cx', .5), o.get('cy', .5), o.get('z', 1)), w, h); a = np.zeros(q.shape[:2], np.float32); a[m:-m, m:-m] = 1; return girar(q, a, o.get('rot', 0), .6)

if __name__ == '__main__':
    sal = sys.argv[2]
    if '--en' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--en') + 1].split(',')]; c = 4; w, h = 640, 360; im = Image.new('RGB', (c * w, math.ceil(len(ts) / c) * h))
        for i, t in enumerate(ts): im.paste(Image.fromarray(cuadro(int(round(t * FPS)))).resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
        im.save(sal, quality=90); sys.exit()
    if '--parte' in sys.argv:
        a, b = map(int, sys.argv[sys.argv.index('--parte') + 1].split('-'))
        ff = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-threads', '2', '-preset', 'veryfast', '-maxrate', '16M', '-bufsize', '32M', '-crf', '16', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', sal], stdin=sp.PIPE)
        for n in range(a, b): ff.stdin.write(cuadro(n).tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
    # una parte por escena, guardada en _g/cache: al retocar solo se redibuja la escena que cambió
    from concurrent.futures import ThreadPoolExecutor
    E = P['escenas']; C = D / '_g/cache'; C.mkdir(parents=True, exist_ok=True); lim = [int(math.ceil(e['t'] * FPS - 1e-4)) for e in E] + [int(round(P['dur'] * FPS))]; T = []
    for i, e in enumerate(E):
        h = hashlib.md5((json.dumps([e, lim[i:i + 2], len(list((D / '_g/mf').glob('*.png'))) if e.get('detras') else 0, P['colores'], CARA, PAL, P.get('antes')], sort_keys=True) + Path(__file__).read_text()).encode()).hexdigest()[:14]; T.append((C / f'{h}.mp4', f'{lim[i]}-{lim[i + 1]}'))
    falta = [x for x in T if not x[0].exists()]
    def hacer(x):
        tmp = x[0].with_suffix('.tmp.mp4'); sp.run([sys.executable, __file__, str(PLAN), str(tmp), '--parte', x[1]], check=True); tmp.rename(x[0])
    with ThreadPoolExecutor(4) as ex: list(ex.map(hacer, falta))
    print(f'{len(falta)} de {len(T)} escenas dibujadas'); lst = Path(sal + '.txt'); lst.write_text(''.join(f"file '{a}'\n" for a, _ in T))
    sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', sal], check=True); lst.unlink()
