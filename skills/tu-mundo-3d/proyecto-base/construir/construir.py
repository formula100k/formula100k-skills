# Blender -b --factory-startup -P construir/construir.py -- mundos/mi-mundo.json [personaje|lugar|todo]
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import personaje, lugares
a = sys.argv[sys.argv.index("--")+1:]; M = json.load(open(a[0], encoding="utf-8")); que = a[1] if len(a) > 1 else "todo"
if que in ("todo", "personaje"): personaje.construye(M["personaje"])
if que in ("todo", "lugar"): getattr(lugares, M["lugar"]["tipo"])(M["lugar"]); print("LISTO lugar")
