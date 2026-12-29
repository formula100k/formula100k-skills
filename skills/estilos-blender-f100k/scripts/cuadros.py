# Dibuja los cuadros de una escena. Lo llama estilos.mjs; no hace falta correrlo a mano.
import sys, os, json, importlib.util, time
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import bpy, base
a = json.loads(sys.argv[sys.argv.index('--') + 1])
base.limpiar(); random = __import__('random'); random.seed(7)
sp = importlib.util.spec_from_file_location('escena_actual', a['escena']); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
cfg = {**getattr(E, 'FICHA', {}), **a.get('ficha', {})}; fps = 24; dur = cfg.get('duracion', E.DURACION); total = round(dur * fps); k = a.get('escala', 1)
s = base.escena(round(1080 * k), round(1920 * k), a.get('muestras') or getattr(E, 'MUESTRAS', 16), vista=getattr(E, 'VISTA', 'Standard'))
cuadro = E.armar(cfg); a2 = getattr(E, 'A_DOSES', True)
lista = a.get('lista') or range(a.get('desde', 0), a.get('hasta', total), 1); t0 = time.time(); hechos = 0; marcas = []
if a.get('guardar'):
    cuadro(0.0, dur); bpy.ops.wm.save_as_mainfile(filepath=a['guardar']); print('ESCENA_GUARDADA'); sys.exit(0)
for i in lista:
    f = os.path.join(a['salida'], f'{i:05d}.png')
    if os.path.exists(f) and os.path.getsize(f) > 0: continue
    if a.get('segundos') and time.time() - t0 > a['segundos']: print('RENDER_SIGUE'); break
    cuadro(i / fps, dur); s.render.filepath = f + '.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(f + '.tmp.png', f); hechos += 1; marcas.append(time.time())
print('CUADROS', hechos, 'de', total, 'SEGUNDOS', round(time.time() - t0, 1))
if len(marcas) > 2: print('POR_CUADRO', round((marcas[-1] - marcas[0]) / (len(marcas) - 1), 3))   # sin el primero, que carga la escena
