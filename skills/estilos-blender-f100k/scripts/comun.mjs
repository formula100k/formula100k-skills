// Lo que comparten las órdenes: dónde está Blender, su Python, ffmpeg y las carpetas. Igual en Mac y en Windows.
import { spawnSync } from 'node:child_process';
import { existsSync, readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { homedir, platform } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

export const AQUI = dirname(fileURLToPath(import.meta.url)), SKILL = join(AQUI, '..'), win = platform() === 'win32', mac = platform() === 'darwin', CASA = homedir();
export const CAJA = process.env.F100K_CAJA || join(CASA, '.f100k', 'estilos-blender');      // aquí va lo que instala la skill; borrar esta carpeta lo desinstala
export const PIEZAS = ['opencv-python-headless==5.1.0.95', 'pillow==13.0.0', 'imageio-ffmpeg==0.8.2'];
export const salir = (m) => { console.error(m); process.exit(1); };
export const limpio = (t) => String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
export const base = () => process.env.F100K_PROYECTOS || join(CASA, win ? '' : 'Documents', 'mis-animaciones-3d');
const sirve = (c, a) => { const r = spawnSync(c, a, { encoding: 'utf8' }); return !r.error && r.status === 0 ? r.stdout : ''; };
const INSTALA = `Corre: node "${join(AQUI, 'estilos.mjs')}" instalar`;

// Blender corre con su propia carpeta de ajustes: así no lee ni toca los complementos de la persona.
export const entorno = (mas = {}) => { const d = join(CAJA, 'blender-limpio'); mkdirSync(d, { recursive: true }); return { ...process.env, BLENDER_USER_RESOURCES: d, PYTHONDONTWRITEBYTECODE: '1', ...mas }; };

export function candidatos() {
  const c = [process.env.BLENDER], orden = (d) => readdirSync(d).sort((x, y) => y.localeCompare(x, undefined, { numeric: true }));
  if (process.env.F100K_SOLO_CAJA !== '1') {
    if (mac) c.push('/Applications/Blender.app/Contents/MacOS/Blender', join(CASA, 'Applications/Blender.app/Contents/MacOS/Blender'));
    if (win) { const b = join(process.env.ProgramFiles || 'C:\\Program Files', 'Blender Foundation'); if (existsSync(b)) for (const d of orden(b)) c.push(join(b, d, 'blender.exe')); }
  }
  const p = join(CAJA, 'blender'); if (existsSync(p)) for (const d of orden(p)) c.push(mac ? join(p, d, 'Blender.app/Contents/MacOS/Blender') : join(p, d, win ? 'blender.exe' : 'blender'));
  if (process.env.F100K_SOLO_CAJA !== '1' && sirve('blender', ['--version'])) c.push('blender');
  return c.filter((x) => x && (x === 'blender' || existsSync(x)));
}
export const version = (b) => { const m = sirve(b, ['--version']).match(/Blender (\d+)\.(\d+)(?:\.(\d+))?/); return m ? [+m[1], +m[2], +(m[3] || 0)] : null; };
let _b; export function buscarBlender() {
  if (_b !== undefined) return _b;
  for (const ruta of candidatos()) { const v = version(ruta); if (v && (v[0] > 4 || (v[0] === 4 && v[1] >= 2))) return (_b = { ruta, v: v.join('.') }); }
  return (_b = null);
}
export const olvidar = () => { _b = undefined; };
export const blender = () => buscarBlender()?.ruta || salir(`FALTA BLENDER 4.2 o más nuevo (es gratis). ${INSTALA}`);

// El Python que trae Blender: no hace falta instalar otro.
export function pythonDeBlender() {
  const b = buscarBlender(); if (!b) return null; const nota = join(CAJA, 'python.json');
  try { const n = JSON.parse(readFileSync(nota, 'utf8')); if (n.blender === b.ruta && n.v === b.v && existsSync(n.python)) return n; } catch { /* se busca de nuevo */ }
  const r = spawnSync(b.ruta, ['-b', '--factory-startup', '--python-expr', "import sys;print('PY|'+sys.prefix+'|%d.%d|'%sys.version_info[:2])"], { encoding: 'utf8', env: entorno() });
  const m = (r.stdout || '').match(/PY\|(.+?)\|(\d+\.\d+)\|/); if (!m) return null;
  const python = [join(m[1], 'bin', win ? 'python.exe' : `python${m[2]}`), join(m[1], 'bin', 'python3'), join(m[1], 'python.exe')].find(existsSync); if (!python) return null;
  const n = { blender: b.ruta, v: b.v, python, py: m[2], paquetes: join(CAJA, `paquetes-${m[2]}`) }; mkdirSync(CAJA, { recursive: true }); writeFileSync(nota, JSON.stringify(n)); return n;
}
export const probarPiezas = (p) => { const r = spawnSync(p.python, ['-c', "import sys;sys.path.insert(0,sys.argv[1]);import cv2,numpy,PIL.ImageFont,OpenImageIO;print('BIEN',cv2.__version__)", p.paquetes], { encoding: 'utf8', env: entorno() }); return /BIEN/.test(r.stdout) ? '' : (r.stderr || String(r.error || 'sin respuesta')).trim().split('\n').pop(); };
export function buscarFfmpeg() {
  if (process.env.F100K_SOLO_CAJA !== '1' && sirve('ffmpeg', ['-version'])) return 'ffmpeg';
  if (existsSync(CAJA)) for (const d of readdirSync(CAJA).filter((x) => x.startsWith('paquetes-'))) { const c = join(CAJA, d, 'imageio_ffmpeg', 'binaries'); if (existsSync(c)) for (const f of readdirSync(c)) if (/^ffmpeg/.test(f) && sirve(join(c, f), ['-version'])) return join(c, f); }
  return null;
}
let _f; export const ffmpeg = () => (_f ||= buscarFfmpeg() || salir(`FALTA FFMPEG (es gratis). ${INSTALA}`));
export const abrirArchivo = (r) => spawnSync(mac ? 'open' : win ? 'cmd' : 'xdg-open', win ? ['/c', 'start', '', r] : [r]);
