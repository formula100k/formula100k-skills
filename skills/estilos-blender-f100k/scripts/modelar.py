# Arma modelo.py y lo guarda en .glb. Lo llama estilos.mjs.
import sys, os, importlib.util
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); fuente, salida = sys.argv[sys.argv.index('--') + 1:]
import bpy, base
base.limpiar(); sp = importlib.util.spec_from_file_location('modelo_actual', fuente); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M); M.armar()
n = sum(o.type == 'MESH' for o in bpy.data.objects)
if not n: raise SystemExit('Error: armar() no creó ninguna forma')
bpy.ops.export_scene.gltf(filepath=salida, export_apply=True, export_animations=False, export_cameras=False, export_lights=False); print('MODELO_GUARDADO', n)
