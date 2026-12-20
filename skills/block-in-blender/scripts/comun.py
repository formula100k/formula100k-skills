"""Herramientas comunes (solo Python estándar): encontrar Blender y ffmpeg, correr Blender en modo fondo,
guardar versiones anteriores y anotar en avance.md. Funciona en Mac, Windows y Linux."""
import datetime
import glob
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SISTEMA = platform.system()  # 'Darwin' (Mac), 'Windows', 'Linux'


def _version(ruta):
    """Ordena rutas tipo 'Blender 4.2' / 'Blender 5.2' por su número."""
    import re
    m = re.findall(r"(\d+)\.(\d+)", str(ruta))
    return tuple(int(x) for x in m[-1]) if m else (0, 0)


def encontrar_blender():
    """Devuelve la ruta del ejecutable de Blender o None."""
    env = os.environ.get("BLENDER")
    if env and Path(env).exists():
        return str(Path(env))
    candidatos = []
    if SISTEMA == "Darwin":
        candidatos += ["/Applications/Blender.app/Contents/MacOS/Blender",
                       str(Path.home() / "Applications/Blender.app/Contents/MacOS/Blender")]
        candidatos += sorted(glob.glob("/Applications/Blender*.app/Contents/MacOS/Blender"), key=_version, reverse=True)
    elif SISTEMA == "Windows":
        for base in (os.environ.get("ProgramFiles", r"C:\Program Files"),
                     os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")):
            candidatos += sorted(glob.glob(os.path.join(base, "Blender Foundation", "Blender*", "blender.exe")),
                                 key=_version, reverse=True)
        # Blender de la Microsoft Store / Steam
        candidatos += sorted(glob.glob(os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WindowsApps", "blender*.exe")))
        candidatos += sorted(glob.glob(r"C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe"))
    else:
        candidatos += ["/snap/bin/blender", "/usr/bin/blender", "/usr/local/bin/blender"]
    for c in candidatos:
        if c and Path(c).exists():
            return c
    return shutil.which("blender")


def instrucciones_blender():
    if SISTEMA == "Darwin":
        como = ("1. Entra a https://www.blender.org/download/ y baja la versión para Mac (Apple Silicon si tu Mac es M1/M2/M3/M4, Intel si es más vieja).\n"
                "2. Abre el .dmg y arrastra Blender a la carpeta Aplicaciones.\n"
                "3. Ábrelo una vez con doble clic (si Mac pregunta, dale «Abrir») y ciérralo.")
    elif SISTEMA == "Windows":
        como = ("1. Entra a https://www.blender.org/download/ y baja el instalador de Windows (.msi).\n"
                "2. Instálalo con las opciones que trae (queda en C:\\Program Files\\Blender Foundation\\).\n"
                "   También sirve: abre PowerShell y escribe  winget install BlenderFoundation.Blender")
    else:
        como = "Instala Blender desde https://www.blender.org/download/ o con  sudo snap install blender --classic"
    return ("NO ENCONTRÉ BLENDER en esta compu.\n" + como +
            "\nNo necesitas saber usarlo: solo tenerlo instalado. Cuando termines, dile a Claude «ya lo instalé».\n"
            "(Si lo instalaste en otro lugar, Claude puede apuntarlo con la variable BLENDER=<ruta al ejecutable>.)")


def encontrar_ffmpeg():
    env = os.environ.get("FFMPEG")
    if env and Path(env).exists():
        return env
    f = shutil.which("ffmpeg")
    if f:
        return f
    extra = []
    if SISTEMA == "Darwin":
        extra = ["/opt/homebrew/bin/ffmpeg", "/usr/local/bin/ffmpeg"]
    elif SISTEMA == "Windows":
        extra = glob.glob(os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Packages", "Gyan.FFmpeg*", "*", "bin", "ffmpeg.exe"))
        extra += [r"C:\ffmpeg\bin\ffmpeg.exe"]
    for e in extra:
        if Path(e).exists():
            return e
    return None


def instrucciones_ffmpeg():
    if SISTEMA == "Darwin":
        como = ("En Mac, Claude puede instalarlo con Homebrew:  brew install ffmpeg\n"
                "Si no tienes Homebrew, primero:  /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"")
    elif SISTEMA == "Windows":
        como = ("En Windows, Claude puede instalarlo con:  winget install --id Gyan.FFmpeg -e\n"
                "Después hay que cerrar y volver a abrir la terminal (o Claude Code) para que lo encuentre.")
    else:
        como = "En Linux:  sudo apt install ffmpeg"
    return "FALTA FFMPEG (lo uso para armar el video y la hoja de contacto).\n" + como


def exigir_ffmpeg():
    f = encontrar_ffmpeg()
    if not f:
        print(instrucciones_ffmpeg())
        sys.exit(3)
    return f


def exigir_blender():
    b = encontrar_blender()
    if not b:
        print(instrucciones_blender())
        sys.exit(2)
    return b


def correr_blender(script, args, log=None, blend=None):
    """Corre Blender en modo fondo con un script nuestro. Devuelve el código de salida."""
    b = exigir_blender()
    cmd = [b, "-b"]
    if blend:
        cmd.append(str(blend))
    cmd += ["--factory-startup", "--python-exit-code", "4", "-P", str(AQUI / script), "--"] + [str(a) for a in args]
    salida = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    texto = salida.stdout + "\n" + salida.stderr
    if log:
        Path(log).write_text(texto, encoding="utf-8")
    for linea in texto.splitlines():
        if linea.startswith(("[blockin]", "Traceback", "Error", "  File")) or "Error:" in linea:
            print(linea)
    return salida.returncode


def guardar_anterior(rutas, carpeta_blockin):
    """Mueve lo que ya existe a blockin/_anteriores/<fecha-hora>/ en vez de borrarlo. Devuelve lo movido."""
    existentes = [Path(r) for r in rutas if Path(r).exists()]
    if not existentes:
        return []
    sello = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    destino = Path(carpeta_blockin) / "_anteriores" / sello
    destino.mkdir(parents=True, exist_ok=True)
    for r in existentes:
        shutil.move(str(r), str(destino / r.name))
    print(f"[aviso] Guardé la versión anterior en {destino} ({len(existentes)} archivo(s)).")
    return existentes


def anotar_avance(mi_serie, texto):
    p = Path(mi_serie) / "avance.md"
    fecha = datetime.date.today().isoformat()
    nuevo = not p.exists()
    with p.open("a", encoding="utf-8") as f:
        if nuevo:
            f.write("# Avance de mi serie\n\n")
        f.write(f"- {fecha} · block-in · {texto}\n")
    print(f"Anotado en {p}")
