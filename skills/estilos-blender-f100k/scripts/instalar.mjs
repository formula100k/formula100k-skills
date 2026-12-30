// Deja la compu lista con una sola orden: Blender, el programa de video y las piezas de los acabados. No pide contraseña ni usa Homebrew o winget.
import { spawnSync } from 'node:child_process';
import { createWriteStream, createReadStream, existsSync, mkdirSync, rmSync, renameSync, statfsSync, readdirSync, cpSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { arch, totalmem } from 'node:os';
import { join } from 'node:path';
import { Readable } from 'node:stream';
import { pipeline } from 'node:stream/promises';
import { CAJA, PIEZAS, win, mac, salir, buscarBlender, olvidar, pythonDeBlender, probarPiezas, buscarFfmpeg, entorno } from './comun.mjs';

const correr = (c, a) => { const r = spawnSync(c, a, { encoding: 'utf8', env: entorno() }); if (r.error || r.status) throw new Error((r.stderr || String(r.error)).trim().split('\n').slice(-3).join(' ')); return r.stdout; };
// En una Mac con chip Apple, un Node de Intel dice x64: se le pregunta al sistema.
const chip = () => (mac && spawnSync('sysctl', ['-n', 'hw.optional.arm64'], { encoding: 'utf8' }).stdout?.trim() === '1' ? 'arm64' : /ARM64/i.test(process.env.PROCESSOR_ARCHITEW6432 || process.env.PROCESSOR_ARCHITECTURE || '') ? 'arm64' : arch());
async function traer(url) { const r = await fetch(url); if (!r.ok) throw new Error(`${r.status} al abrir ${url}`); return r; }
async function bajar(url, destino, suma) {
  const r = await traer(url), total = Number(r.headers.get('content-length')) || 0; let van = 0, aviso = 0;
  const cuerpo = Readable.fromWeb(r.body); cuerpo.on('data', (d) => { van += d.length; const p = total ? Math.floor((van / total) * 4) : 0; if (p > aviso) { aviso = p; console.log(`  ${p * 25} %`); } });
  await pipeline(cuerpo, createWriteStream(destino));
  const h = createHash('sha256'); await pipeline(createReadStream(destino), h); if (h.digest('hex') !== suma) { rmSync(destino, { force: true }); throw new Error('La descarga llegó dañada. Corre la misma orden otra vez.'); }
}
export async function ponerBlender(serie) {
  const c = chip(); if (!mac && !win) salir('En Linux instala Blender 4.2 o más nuevo desde blender.org y corre esta orden otra vez.');
  serie ||= mac && c !== 'arm64' ? '4.5' : '5.2'; const cola = mac ? `macos-${c === 'arm64' ? 'arm64' : 'x64'}.dmg` : `windows-${c === 'arm64' ? 'arm64' : 'x64'}.zip`, sitio = `https://download.blender.org/release/Blender${serie}/`;
  const lista = await (await traer(sitio)).text(), v = [...new Set([...lista.matchAll(new RegExp(`blender-(${serie.replace('.', '\\.')}\\.\\d+)-${cola.replace('.', '\\.')}`, 'g'))].map((m) => m[1]))].sort((a, b) => a.localeCompare(b, undefined, { numeric: true })).pop();
  if (!v) throw new Error('No encontré Blender para tu compu en blender.org.');
  const nombre = `blender-${v}-${cola}`, suma = (await (await traer(`${sitio}blender-${v}.sha256`)).text()).split('\n').find((l) => l.trim().endsWith(nombre))?.trim().split(/\s+/)[0]; if (!suma) throw new Error('blender.org no publicó la suma de comprobación.');
  const dir = join(CAJA, 'blender'), final = join(dir, v), tmp = join(CAJA, 'descarga'); if (existsSync(final)) return;
  rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp, { recursive: true }); mkdirSync(dir, { recursive: true });
  console.log(`Descargando Blender ${v} de blender.org…`); const f = join(tmp, nombre), sale = join(tmp, 'sale'); await bajar(sitio + nombre, f, suma); mkdirSync(sale);
  console.log('Instalando Blender…');
  if (mac) { const m = join(tmp, 'disco'); mkdirSync(m); correr('hdiutil', ['attach', f, '-nobrowse', '-readonly', '-noautoopen', '-mountpoint', m]); try { correr('ditto', [join(m, 'Blender.app'), join(sale, 'Blender.app')]); } finally { spawnSync('hdiutil', ['detach', m, '-force']); } renameSync(sale, final); }
  else { correr(join(process.env.SystemRoot || 'C:\\Windows', 'System32', 'tar.exe'), ['-xf', f, '-C', sale]); const d = join(sale, readdirSync(sale)[0]); try { renameSync(d, final); } catch { cpSync(d, final, { recursive: true }); } }
  rmSync(tmp, { recursive: true, force: true }); olvidar();
}
function ponerPiezas(p) {
  const nuevo = `${p.paquetes}-nuevo`; rmSync(nuevo, { recursive: true, force: true });
  // pip viene guardado dentro del Python de Blender; se usa desde ahí, sin instalar nada en Blender.
  const pip = "import sys,os,glob,ensurepip;sys.path.insert(0,glob.glob(os.path.join(os.path.dirname(ensurepip.__file__),'_bundled','pip-*.whl'))[0]);from pip._internal.cli.main import main;sys.exit(main(sys.argv[1:]))";
  correr(p.python, ['-I', '-c', pip, 'install', '--quiet', '--disable-pip-version-check', '--no-input', '--no-cache-dir', '--no-deps', '--only-binary', ':all:', '--target', nuevo, ...PIEZAS]);
  rmSync(p.paquetes, { recursive: true, force: true }); renameSync(nuevo, p.paquetes);
}
export function estado() {
  const b = buscarBlender(), p = b && pythonDeBlender(), falla = p ? (existsSync(p.paquetes) ? probarPiezas(p) : 'no están') : 'espera a Blender', f = buscarFfmpeg();
  return { b, p, piezas: !falla, falla, f, listo: Boolean(b && p && !falla && f) };
}
export function decir(e) {
  console.log(`${e.b ? '✓' : '✗'} Blender ${e.b ? e.b.v : '(falta)'}\n${e.piezas ? '✓' : '✗'} Piezas de los acabados${e.piezas ? '' : ` (${e.falla})`}\n${e.f ? '✓' : '✗'} Programa de video (ffmpeg)\n· ${Math.round(totalmem() / 2 ** 30)} GB de memoria`);
}
export async function instalar() {
  mkdirSync(CAJA, { recursive: true }); let e = estado(); if (e.listo) { decir(e); return console.log('TODO_LISTO: ya tenías todo.'); }
  const s = statfsSync(CAJA), libre = (s.bavail * s.bsize) / 2 ** 30; if (libre < (e.b ? 2 : 5)) salir(`Tu compu tiene ${libre.toFixed(1)} GB libres y hacen falta ${e.b ? 2 : 5}. Libera espacio y corre la misma orden.`);
  try {
    if (!e.b) await ponerBlender();
    const p = pythonDeBlender(); if (!p) salir('Blender está, pero no abre. Reinicia la compu y corre la misma orden.');
    if (!existsSync(p.paquetes) || probarPiezas(p)) { console.log('Instalando las piezas de los acabados…'); ponerPiezas(p); }
  } catch (x) { salir(`NO_TERMINÓ: ${x.message}\nRevisa tu internet y corre la misma orden: sigue con lo que falte.`); }
  e = estado(); decir(e); console.log(e.listo ? 'TODO_LISTO' : 'FALTA_ALGO: corre la misma orden otra vez.'); if (!e.listo) process.exit(1);
}
