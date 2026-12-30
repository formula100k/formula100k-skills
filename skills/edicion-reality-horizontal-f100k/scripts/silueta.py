"""Silueta de la persona siguiendo el movimiento (RVM, en el procesador). uso: silueta.py m   (borrador) | silueta.py mf   (final rápido, más detalle)
Deja también _g/cara.json con el centro aproximado de la cara."""
import sys, os, json, urllib.request
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
G = Path('_g'); DEST = sys.argv[1] if len(sys.argv) > 1 else 'm'; NOM = 'rvm_resnet50_fp32.onnx' if DEST == 'mf' else 'rvm_mobilenetv3_fp32.onnx'; MOD = Path.home() / '.cache/formula100k' / NOM
def tramo(ab):
    import onnxruntime as ort
    a, b = ab; o = ort.SessionOptions(); o.intra_op_num_threads = 3; s = ort.InferenceSession(str(MOD), o, providers=['CPUExecutionProvider']); rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4; C = []; k = 1 if DEST == 'mf' else 2
    for j in [*range(min(b, a + 10), a, -1), *range(a, b + 1)]:              # arranca al revés para que el primer cuadro ya tenga memoria
        im = Image.open(G / f'f/{j:05d}.jpg').convert('RGB'); x = np.asarray(im.resize((im.width // k, im.height // k)), np.float32).transpose(2, 0, 1)[None] / 255
        _, p, *rec = s.run(None, dict(src=x, r1i=rec[0], r2i=rec[1], r3i=rec[2], r4i=rec[3], downsample_ratio=np.array([.3 * k if k > 1 else .3], np.float32)))
        Image.fromarray((p[0, 0] * 255).astype('uint8')).resize(im.size, 2).save(G / DEST / f'{j:05d}.png', compress_level=1)
        if j % 30 == 0:
            m = p[0, 0] > .5; f = np.where(m.sum(1) > m.shape[1] * .03)[0]
            if len(f): y = f[0]; z = m[y:y + int(m.shape[0] * .3)]; C.append((float(np.where(z)[1].mean()) * k, float(y + m.shape[0] * .17) * k))
    return C
if __name__ == '__main__':
    if not MOD.exists():
        MOD.parent.mkdir(parents=True, exist_ok=True); t = MOD.with_suffix('.tmp'); print('bajo el modelo de recorte (una sola vez)…'); urllib.request.urlretrieve(f'https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/{NOM}', t); t.rename(MOD)
    (G / DEST).mkdir(exist_ok=True); N = len(list((G / 'f').glob('*.jpg'))); K = max(1, min(4, (os.cpu_count() or 4) // 3, N // 30)); L = [N * i // K for i in range(K + 1)]; T = [(L[i] + 1, L[i + 1]) for i in range(K)]
    if DEST == 'mf' and (Path(__file__).parent / 'reality.py').exists():      # aquí solo hacen falta los cuadros con una palabra detrás
        P = json.load(open('plan.json', encoding='utf8')); E = P['escenas']; T = [(max(1, int(e['t'] * 30) - 1), min(N, int((E[i + 1]['t'] if i + 1 < len(E) else P['dur']) * 30) + 2)) for i, e in enumerate(E) if e.get('detras')]
        if not T: sys.exit('Este plan no tiene palabras detrás de la cabeza: no hace falta el recorte.')
    with ProcessPoolExecutor(K) as ex: C = sum(ex.map(tramo, T), [])
    if DEST == 'mf': print('Recorte listo. Saca otra hoja y mira el pelo y las manos.'); sys.exit()
    if not C: sys.exit('✗ No encuentro a la persona en la toma.')
    c = [int(v) for v in np.median(np.array(C), 0)]; json.dump(c, open(G / 'cara.json', 'w')); print(N, 'cuadros · centro de la cara', c)
