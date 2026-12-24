#!/usr/bin/env python3
"""Block-in en Blender para tu serie (solo Python estándar; Blender corre en modo fondo).

  python3 blockin.py comprobar [mi-serie]               Paso 0: busca Blender, renderiza un cubo de prueba, mira ffmpeg
  python3 blockin.py plan     mi-serie/ep01 [--escena esc01] [--reemplazar]
                                                         Paso 5A-1: borrador del plan de cada escena (blockin/escNN_plan.json)
  python3 blockin.py paneles  mi-serie/ep01 [--escena esc01] [--motor eevee] [--res 480x854]
                                                         Paso 5A-2 / 5B: arma el .blend, renderiza paneles y la hoja de contacto
  python3 blockin.py previs   mi-serie/ep01 [--escena esc01]
                                                         Paso 5C: previs mp4 de cada escena + medición de movimiento
  python3 blockin.py medir    mi-serie/ep01 [--escena esc01]
  python3 blockin.py anotar   mi-serie "texto"           Una línea en mi-serie/avance.md

En Windows usa  py  en lugar de  python3  si hace falta.
"""
import json
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun  # noqa: E402
import plan as P  # noqa: E402


def opcion(args, nombre, defecto=None):
    if nombre in args:
        i = args.index(nombre)
        return args[i + 1] if i + 1 < len(args) else defecto
    return defecto


def leer_escenas(ep):
    f = Path(ep) / "escenas.json"
    if not f.exists():
        print(f"No encuentro {f}. Primero hay que escribir el guion del episodio (escenas.json).")
        sys.exit(1)
    return json.loads(f.read_text(encoding="utf-8"))


def escenas_elegidas(datos, args):
    sola = opcion(args, "--escena")
    escs = [e for e in datos["escenas"] if not sola or e["id"] == sola]
    if not escs:
        print(f"No hay ninguna escena con id {sola}."); sys.exit(1)
    return escs


# ------------------------------------------------------------------ paso 0
def comprobar(args):
    destino = Path(args[0]) if args else Path("mi-serie")
    b = comun.encontrar_blender()
    if not b:
        print(comun.instrucciones_blender()); sys.exit(2)
    print("Blender:", b)
    prueba = destino / "_prueba_blender"; prueba.mkdir(parents=True, exist_ok=True)
    png = prueba / "cubo_prueba.png"
    if png.exists():
        png.unlink()
    cod = comun.correr_blender("blender_cubo.py", [png.resolve()], log=prueba / "log_cubo.txt")
    if cod != 0 or not png.exists():
        print(f"Blender abrió pero no pudo renderizar (mira {prueba / 'log_cubo.txt'}).")
        print("Suele pasar en compus sin tarjeta de video compatible o con controladores viejos: actualiza los controladores de video y reintenta.")
        sys.exit(5)
    print("CUBO DE PRUEBA:", png.resolve())
    f = comun.encontrar_ffmpeg()
    print("ffmpeg:", f if f else "NO ESTÁ")
    if not f:
        print(comun.instrucciones_ffmpeg())


# ------------------------------------------------------------------ paso 5A-1
def hacer_plan(args):
    ep = Path(args[0]); datos = leer_escenas(ep)
    bl = ep / "blockin"; bl.mkdir(parents=True, exist_ok=True)
    for esc in escenas_elegidas(datos, args):
        f = bl / f"{esc['id']}_plan.json"
        if f.exists() and "--reemplazar" not in args:
            print(f"YA EXISTE {f}: no lo toco (puede tener tus correcciones). Para rehacerlo desde cero agrega --reemplazar.")
            continue
        if f.exists():
            comun.guardar_anterior([f], bl)
        pl = P.borrador(esc, datos.get("personajes", {}))
        f.write_text(json_legible(pl), encoding="utf-8")
        revisar = [o for o in pl["set"] if "REVISA" in o.get("nota", "")]
        print(f"PLAN {f}  ·  {len(pl['personajes'])} personajes · {len(pl['set'])} piezas de set · {len(pl['planos'])} planos"
              + (f" · {len(revisar)} muebles por acomodar según la descripción" if revisar else ""))


def json_legible(d):
    """JSON con sangría pero con las listas cortas de números en una sola línea (más fácil de corregir a mano)."""
    import re
    def redondear(x):
        if isinstance(x, float): return round(x, 2)
        if isinstance(x, list): return [redondear(i) for i in x]
        if isinstance(x, dict): return {k: redondear(v) for k, v in x.items()}
        return x
    t = json.dumps(redondear(d), ensure_ascii=False, indent=2)
    return re.sub(r"\[\s*([-\d.,\s]+?)\s*\]", lambda m: "[" + ", ".join(v.strip() for v in m.group(1).split(",")) + "]", t)


def cargar_plan(ep, esc_id):
    f = Path(ep) / "blockin" / f"{esc_id}_plan.json"
    if not f.exists():
        print(f"Falta {f}: corre primero  blockin.py plan {ep}"); sys.exit(1)
    return json.loads(f.read_text(encoding="utf-8"))


def resolver_y_guardar(ep, esc_id, args, cuadros_por_plano=4):
    pl = cargar_plan(ep, esc_id)
    res = tuple(int(x) for x in opcion(args, "--res", "480x854").lower().split("x"))
    R = P.resolver(pl, res=res, motor=opcion(args, "--motor", "workbench"), cuadros_por_plano=cuadros_por_plano)
    bl = Path(ep) / "blockin"
    (bl / f"{esc_id}_resuelto.json").write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")
    (bl / f"{esc_id}_camaras.json").write_text(json.dumps({"escena": esc_id, "planos": R["informe"], "avisos": R["avisos"]},
                                                          ensure_ascii=False, indent=2), encoding="utf-8")
    return R


def imprimir_informe(R):
    malos = 0
    for a in R["avisos"]:
        print("  aviso:", a)
    for i in R["informe"]:
        lados = ", ".join(f"{k} {v}" for k, v in i["en_pantalla"].items())
        print(f"  P{i['plano']} {i['encuadre']} {i['lente_mm']}mm {i['movimiento']} · cámara a {i['distancia_m']} m, "
              f"altura {i['altura_cam_m']} m, recorre {i['recorrido_pct']} % · en pantalla: {lados}")
        for pr in i["problemas"]:
            print("     ✗", pr); malos += 1
    return malos


# ------------------------------------------------------------------ paso 5A-2 / 5B
def paneles(args):
    ff = comun.exigir_ffmpeg(); comun.exigir_blender()
    ep = Path(args[0]); datos = leer_escenas(ep); bl = ep / "blockin"
    total_malos = 0
    for esc in escenas_elegidas(datos, args):
        e = esc["id"]
        R = resolver_y_guardar(ep, e, args)
        carpeta = bl / "paneles"
        viejos = sorted(carpeta.glob(f"{e}_*.png")) + [bl / f"contacto_{e}.jpg"]
        comun.guardar_anterior(viejos, bl)
        print(f"{e}: armando la escena y renderizando {len(R['paneles'])} paneles…")
        cod = comun.correr_blender("blender_escena.py", [(bl / f"{e}_resuelto.json").resolve(), (bl / f"{e}.blend").resolve(),
                                                         "paneles", carpeta.resolve()], log=bl / f"log_{e}.txt")
        if cod != 0:
            print(f"Blender falló en {e}: mira {bl / f'log_{e}.txt'}"); sys.exit(4)
        hoja = bl / f"contacto_{e}.jpg"
        cols = max(1, len(R["paneles"]) // max(1, len(R["camaras"])))
        filas = len(R["camaras"])
        subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(carpeta / f"{e}_%03d.png"), "-vf",
                        f"scale=220:-2,tile={cols}x{filas}:padding=6:margin=6:color=white", "-frames:v", "1",
                        "-q:v", "3", str(hoja)], check=True)
        print(f"HOJA DE CONTACTO {hoja.resolve()}  (una fila por plano, {cols} cuadros por plano)")
        total_malos += imprimir_informe(R)
    print(f"PROBLEMAS DE CÁMARA: {total_malos}" + ("  → corrige el plan y vuelve a correr paneles" if total_malos else "  ✓"))


# ------------------------------------------------------------------ paso 5C
def previs(args):
    ff = comun.exigir_ffmpeg(); comun.exigir_blender()
    ep = Path(args[0]); datos = leer_escenas(ep); bl = ep / "blockin"
    fallas = 0
    for esc in escenas_elegidas(datos, args):
        e = esc["id"]
        R = resolver_y_guardar(ep, e, args)
        cuadros = bl / "_cuadros" / e
        if cuadros.exists():
            shutil.rmtree(cuadros)
        cuadros.mkdir(parents=True)
        comun.guardar_anterior([bl / f"{e}_previs.mp4", bl / f"contacto_previs_{e}.jpg"], bl)
        print(f"{e}: renderizando {R['frames']} cuadros ({R['frames'] / R['fps']:.0f} s)…")
        cod = comun.correr_blender("blender_escena.py", [(bl / f"{e}_resuelto.json").resolve(), (bl / f"{e}.blend").resolve(),
                                                         "previs", cuadros.resolve()], log=bl / f"log_{e}.txt")
        if cod != 0:
            print(f"Blender falló en {e}: mira {bl / f'log_{e}.txt'}"); sys.exit(4)
        mp4 = bl / f"{e}_previs.mp4"
        subprocess.run([ff, "-y", "-loglevel", "error", "-framerate", str(R["fps"]), "-start_number", "1",
                        "-i", str(cuadros / "f_%04d.jpg"), "-frames:v", str(R["frames"]), "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", str(mp4)], check=True)
        shutil.rmtree(cuadros)
        try:
            cuadros.parent.rmdir()
        except OSError:
            pass
        print(f"PREVIS {mp4.resolve()}")
        # hoja de contacto del video final (los mismos cuadros que los paneles)
        sel = "+".join(f"eq(n\\,{p['f'] - 1})" for p in R["paneles"])
        cols = max(1, len(R["paneles"]) // max(1, len(R["camaras"])))
        subprocess.run([ff, "-y", "-loglevel", "error", "-i", str(mp4), "-vf",
                        f"select='{sel}',scale=220:-2,tile={cols}x{len(R['camaras'])}:padding=6:margin=6:color=white",
                        "-frames:v", "1", "-fps_mode", "vfr", "-q:v", "3", str(bl / f"contacto_previs_{e}.jpg")], check=True)
        print(f"CONTACTO DEL PREVIS {(bl / f'contacto_previs_{e}.jpg').resolve()}")
        fallas += medir_una(ff, mp4, R)
        fallas += imprimir_informe(R)
    print("RESULTADO:", "✓ todo en orden" if not fallas else f"✗ {fallas} cosa(s) por corregir antes de mostrar")
    sys.exit(0 if not fallas else 6)


# ------------------------------------------------------------------ medición de movimiento
def medir_una(ff, mp4, R, umbral=0.5, salto=6.0):
    """Mide el movimiento por plano en el mp4 final.
    CONGELADO = la mediana de la diferencia entre un cuadro y el de medio segundo después es < umbral
      (calibrado: cámara quieta con solo la vida de las cabezas ≈ 0,1; el empuje más lento del 12 % ≈ 1,1).
    SALTO = un cuadro difiere del siguiente más de `salto` veces la mediana del plano y más de 4 (brinco raro).
    Los cortes entre planos no cuentan."""
    W, H = 72, 128
    raw = subprocess.run([ff, "-loglevel", "error", "-i", str(mp4), "-vf", f"scale={W}:{H},format=gray",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    n = len(raw) // (W * H)
    cuadros = [raw[i * W * H:(i + 1) * W * H] for i in range(n)]
    def dif(i, j):
        return sum(abs(a - b) for a, b in zip(cuadros[i], cuadros[j])) / (W * H)
    paso = max(1, R["fps"] // 2)
    malos = 0
    dur = n / R["fps"]
    esperado = R["frames"] / R["fps"]
    print(f"  MOVIMIENTO {Path(mp4).name}: {n} cuadros = {dur:.1f} s (escena: {esperado:.1f} s)")
    if abs(dur - esperado) > 0.1:
        print("     ✗ la duración no coincide con la escena"); malos += 1
    for c in R["camaras"]:
        a, b = c["f_ini"] - 1, min(c["f_fin"] - 1, n - 1)   # índices de cuadro dentro del plano (sin el corte)
        if b - a < 2:
            continue
        seg = [dif(i, i + 1) for i in range(a, b)]
        lento = [dif(i, i + paso) for i in range(a, b - paso, 3)] or [0.0]
        med, mov = statistics.median(seg), statistics.median(lento)
        raros = [a + i + 2 for i, v in enumerate(seg) if v > max(4.0, salto * med)]
        estado = "ok"
        if mov < umbral:
            estado = "✗ CONGELADO (no se mueve nada)"; malos += 1
        if raros:
            estado += f" ✗ SALTO en cuadros {raros[:6]}"; malos += 1
        print(f"     {c['nombre']}: movimiento {mov:5.2f} (mín {umbral}) · brinco máx {max(seg):5.2f} · {estado}")
    return malos


def medir(args):
    ff = comun.exigir_ffmpeg()
    ep = Path(args[0]); datos = leer_escenas(ep); bl = ep / "blockin"; fallas = 0
    for esc in escenas_elegidas(datos, args):
        e = esc["id"]; mp4 = bl / f"{e}_previs.mp4"; rj = bl / f"{e}_resuelto.json"
        if not mp4.exists() or not rj.exists():
            print(f"{e}: todavía no hay previs."); continue
        fallas += medir_una(ff, mp4, json.loads(rj.read_text(encoding="utf-8")))
    print("RESULTADO:", "✓" if not fallas else f"✗ {fallas}")


def main():
    for flujo in (sys.stdout, sys.stderr):  # consola de Windows: que ✓ y ✗ no rompan nada
        try:
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "ayuda"):
        print(__doc__); return
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "comprobar":
        comprobar(args)
    elif cmd == "plan":
        hacer_plan(args)
    elif cmd == "paneles":
        paneles(args)
    elif cmd == "previs":
        previs(args)
    elif cmd == "medir":
        medir(args)
    elif cmd == "anotar":
        comun.anotar_avance(args[0], args[1])
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
