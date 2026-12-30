"""Un solo comando para todo. Se corre DENTRO de la carpeta del proyecto (la del video), nunca dentro de la skill.
  hacer.py revisar                                   ¿está lista la compu?
  hacer.py preparar VIDEO [--quitar 51-59,12] [--sin-corte]   corta, saca cuadros, palabras y silueta
                                                     (--quitar: números de palabra que salen, p. ej. una frase repetida)
  hacer.py foto IMAGEN                               recorta el objeto -> fotos/r_<nombre>.png
  hacer.py hoja "0.1,0.8" "2,3,4"                    mira esos segundos en hoja.jpg
  hacer.py recorte [--rapido]                        recorte final de la persona
  hacer.py armar FINAL.mp4 [--musica cancion.mp3]    video + sonido + hoja completa + medidas"""
import sys, os, json, functools, shutil, subprocess as sp, math
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
A = Path(__file__).resolve().parent; D = Path.cwd(); G = D / '_g'; MOTOR = 'reality.py' if (A / 'reality.py').exists() else 'editar.py'
print = functools.partial(print, flush=True); ENV = {**os.environ, 'PYTHONUTF8': '1', 'PYTORCH_ENABLE_MPS_FALLBACK': '1'}; arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
def corre(c, **k):
    r = sp.run([str(x) for x in c], env=ENV, **k)
    if r.returncode: sys.exit(f'✗ falló: {Path(str(c[0])).name} {" ".join(str(x) for x in c[1:6])}…')
    return r
def py(script, *a, con=(), **k): return corre(['uv', 'run', '-q', '--no-project', '--python', '3.12', *con_(con), 'python', A / script, *a], **k)
# versiones probadas juntas: no las subas sin volver a probar todo
V = {'pillow': '13.0.0', 'numpy': '2.6.0', 'opencv-python-headless': '5.1.0.95', 'onnxruntime': '1.32.0', 'faster-whisper': '1.2.1', 'torch': '2.16.0', 'torchvision': '0.29.2', 'onnx': '1.24.0', 'onnx2torch': '1.5.15', 'onnxslim': '0.1.101', 'scipy': '1.18.1'}
def con_(L): return [y for x in L for y in ('--with', f'{x}=={V[x]}')]
IMG = ('pillow', 'numpy', 'opencv-python-headless')
def dura(f): return float(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout)

def revisar():
    mal = 0
    for x, m, w in (('ffmpeg', 'brew install ffmpeg', 'winget install -e --id Gyan.FFmpeg'), ('uv', 'brew install uv', 'winget install -e --id astral-sh.uv')):
        ok = shutil.which(x); mal += not ok; print('✓' if ok else '✗', x, '' if ok else f'→ {w if os.name == "nt" else m}')
    libre = shutil.disk_usage(D).free / 1e9; print('✓' if libre > 10 else '✗', f'{libre:.0f} GB libres (hacen falta 10)')
    print('Todo listo.' if not mal and libre > 10 else 'Arregla lo que tiene ✗ y vuelve a revisar.'); sys.exit(bool(mal))

def preparar():
    v = Path(sys.argv[2]).resolve(); G.mkdir(exist_ok=True); (D / 'fotos').mkdir(exist_ok=True)
    w, h = map(int, sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0:s=x', str(v)], capture_output=True, text=True).stdout.strip().strip('x').split('x')[:2])
    rot = 'rotation=' in (r := sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream_side_data=rotation', '-of', 'default', str(v)], capture_output=True, text=True).stdout) and abs(int(float(r.split('rotation=')[1].split()[0]))) % 180 == 90
    if rot: w, h = h, w
    if w < h * 1.3: sys.exit(f'✗ El video mide {w}×{h}: no es horizontal. Este estilo necesita una toma grabada con el celular acostado.')
    t = G / 'toma30.mov'; base = D / 'base_corte.mov'; pal = D / 'palabras.json'; IDI = ['--idioma', arg('--idioma')] if arg('--idioma') else []; WH = ('faster-whisper', 'numpy'); sello = f'{v}|{v.stat().st_mtime}'; marca = G / 'toma.txt'; fq = G / 'quitar.json'
    nueva = not (marca.exists() and marca.read_text(encoding='utf8') == sello and t.exists() and (G / 'toma.json').exists())
    if nueva:
        print('1/5 preparo la toma y escucho las palabras (la primera vez baja ~1,6 GB de modelos)…'); fq.unlink(missing_ok=True)
        corre(['ffmpeg', '-v', 'error', '-y', '-i', v, '-vf', 'fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-ar', '48000', '-c:a', 'pcm_s16le', t])
        py('palabras.py', t, G / 'toma.json', *IDI, con=WH, stdout=sp.DEVNULL); marca.write_text(sello, encoding='utf8')
    print('2/5 corto pausas y lo que pediste quitar…'); Q = json.load(open(fq)) if fq.exists() else []
    if arg('--quitar'):                                   # palabras del corte actual -> segundos de la toma original
        W = json.load(open(pal, encoding='utf8')); edl = json.load(open(str(base) + '.edl.json'))
        def orig(x):
            c = 0
            for a, b in edl:
                if x <= c + b - a: return a + x - c
                c += b - a
            return edl[-1][1]
        for r in arg('--quitar').split(','):
            i, j = (map(int, r.split('-')) if '-' in r else (int(r), int(r))); Q.append([orig(W[i][1]), orig(W[j + 1][1] if j + 1 < len(W) else W[j][2]) - .04])
        json.dump(Q, open(fq, 'w'))
    TW = json.load(open(G / 'toma.json', encoding='utf8')); hue = [] if '--sin-corte' in sys.argv else [[a[2] + .14, b[1] - .16] for a, b in zip(TW, TW[1:]) if b[1] - a[2] > .42]      # huecos sin palabras: pausas con ruido y tomas repetidas que no se transcribieron
    fin = dura(t); hue += [] if '--sin-corte' in sys.argv else [x for x in ([0, TW[0][1] - .12], [TW[-1][2] + .35, fin]) if x[1] - x[0] > .3]; ex = ['--quitar', ','.join(f'{a:.3f}-{b:.3f}' for a, b in Q + hue)] if Q + hue else []
    if arg('--umbral'): ex.append('--umbral=' + arg('--umbral'))
    py('corte_aire.py', t, base, *ex, '--min', '99' if '--sin-corte' in sys.argv else arg('--min', '0.26'), con=('numpy',))
    print('3/5 cuadros…')
    for c in ('f', 'm', 'mf', 'mz'): shutil.rmtree(G / c, ignore_errors=True)
    (G / 'f').mkdir(); corre(['ffmpeg', '-v', 'error', '-y', '-i', base, '-q:v', '2', G / 'f' / '%05d.jpg']); n = len(list((G / 'f').glob('*.jpg')))
    print('4/5 y 5/5 mido cada palabra en el corte y saco la silueta…'); vieja = None
    if pal.exists() and (D / 'plan.json').exists(): vieja = D / 'palabras_antes.json'; shutil.copy(pal, vieja); shutil.copy(D / 'plan.json', D / 'plan_antes.json')
    with ThreadPoolExecutor(2) as ex:
        ta = [ex.submit(py, 'palabras.py', base, pal, *IDI, con=WH), ex.submit(py, 'silueta.py', 'm', con=('onnxruntime', 'pillow', 'numpy'))]
        for x in ta: x.result()
    if vieja: py('recolocar.py', D / 'plan_antes.json', vieja, pal, round(n / 30, 3), D / 'plan.json'); print('El plan que ya tenías quedó ajustado al corte nuevo (copia en plan_antes.json).')
    elif not (D / 'plan.json').exists():
        cara = json.load(open(G / 'cara.json')); P = {'dur': round(n / 30, 3), 'colores': json.load(open(A / 'colores.json', encoding='utf8'))}
        P['cara' if MOTOR == 'reality.py' else 'luz_corte'] = cara if MOTOR == 'reality.py' else cara[0]
        P['escenas'] = [{'t': 0, 'tipo': 'camara'}]; json.dump(P, open(D / 'plan.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'Listo: {n / 30:.1f} s. Lee la transcripción completa, busca frases repetidas y escribe las escenas en plan.json.')

def foto():
    f = Path(sys.argv[2]).resolve(); s = D / 'fotos' / f'r_{f.stem}.png'; s.parent.mkdir(exist_ok=True); py('recortar_foto.py', f, s, con=('onnxruntime', 'pillow', 'numpy'))
def hoja():
    G.mkdir(exist_ok=True); gr = [x for x in sys.argv[2:] if x[0].isdigit()]; L = [G / f'hoja{i}.jpg' for i in range(len(gr))]
    for i in range(0, len(gr), 3):
        ps = [sp.Popen(['uv', 'run', '-q', '--no-project', '--python', '3.12', *con_(IMG), 'python', str(A / MOTOR), 'plan.json', str(l), '--en', g], env=ENV) for g, l in zip(gr[i:i + 3], L[i:i + 3])]
        if any([p.wait() for p in ps]): sys.exit('✗ el plan tiene un error: lee el mensaje de arriba')
    if len(L) == 1: shutil.copy(L[0], D / 'hoja.jpg')
    else: corre(['ffmpeg', '-v', 'error', '-y', *[y for l in L for y in ('-i', l)], '-filter_complex', f'vstack=inputs={len(L)}', '-q:v', '3', D / 'hoja.jpg'])
    print('Mira', D / 'hoja.jpg')
def recorte():
    if '--rapido' in sys.argv: return py('silueta.py', 'mf', con=('onnxruntime', 'pillow', 'numpy'))
    py('recorte_final.py', 'plan.json', con=('torch', 'torchvision', 'pillow', 'numpy', 'onnx', 'onnx2torch', 'onnxslim'))
    if (A / 'rescate_manos.py').exists(): py('rescate_manos.py', 'base_corte.mov.edl.json', con=('onnxruntime', 'pillow', 'numpy', 'scipy')); py('parpadeo.py', con=('pillow', 'numpy'))
def armar():
    fin = Path(sys.argv[2]).resolve(); P = json.load(open(D / 'plan.json', encoding='utf8')); E = P['escenas']; mus = arg('--musica')
    usa = any(e.get('detras') for e in E) if MOTOR == 'reality.py' else any(e['tipo'] in ('camara', 'solo', 'insercion') for e in E)
    if usa and not list((G / 'mf').glob('*.png')): print('⚠ Va con la silueta de borrador. Antes de publicar corre «recorte» y vuelve a armar.')
    py(MOTOR, 'plan.json', G / 'mudo.mp4', con=IMG)
    if not mus: mus = G / 'silencio.wav'; corre(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anoisesrc=a=0.00002:r=48000', '-t', P['dur'] + 1, mus])
    elif dura(mus) < P['dur']: s = G / 'musica.wav'; corre(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '-1', '-i', mus, '-t', P['dur'] + 1, s]); mus = s
    print('sonido…')
    py('mezcla.py', 'plan.json', G / 'mudo.mp4', 'base_corte.mov', mus, *([] if MOTOR == 'reality.py' else [A / 'sfx/golpe_suave.wav']), fin)
    n = math.ceil(P['dur'] * 2 / 8); corre(['ffmpeg', '-v', 'error', '-y', '-i', fin, '-vf', f'fps=2,scale=400:-1,tile=8x{n}', '-frames:v', '1', D / 'hoja.jpg'])
    r = sp.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(fin), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf8', errors='replace').stderr.split('Summary:')[-1]; I = float(r.split('I:')[1].split('LUFS')[0])
    lar = max(((E[i + 1]['t'] if i + 1 < len(E) else P['dur']) - e['t'], e['t']) for i, e in enumerate(E))
    print(f'✓ {fin}\n  dura {dura(fin):.1f} s · volumen {I:.1f} LUFS ({"bien" if -16 < I < -12 else "REVISAR: debe quedar cerca de -14"}) · la escena más larga dura {lar[0]:.1f} s (empieza en {lar[1]:.1f}){" · pasa de 4 s: pártela o suma algo" if lar[0] > 4 else ""}\n  Mira hoja.jpg completa antes de entregarlo.')
if __name__ == '__main__':
    F = {'revisar': revisar, 'preparar': preparar, 'foto': foto, 'hoja': hoja, 'recorte': recorte, 'armar': armar}
    if len(sys.argv) < 2 or sys.argv[1] not in F or (sys.argv[1] in ('preparar', 'foto', 'armar', 'hoja') and len(sys.argv) < 3): sys.exit(__doc__)
    if sys.argv[1] != 'revisar' and (D == A or A.parent in (D, *D.parents)): sys.exit('✗ Estás dentro de la carpeta de la skill. Crea una carpeta para tu video y corre el comando desde ahí.')
    try: sys.stdout.reconfigure(encoding='utf8')
    except Exception: pass
    F[sys.argv[1]]()
