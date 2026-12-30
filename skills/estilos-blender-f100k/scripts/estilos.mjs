#!/usr/bin/env node
// Estilos de Blender: lista · nuevo · hoja · render · muestra · abrir. Funciona igual en Mac y en Windows.
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync, copyFileSync, readdirSync, rmSync } from 'node:fs';
import { homedir, platform, totalmem } from 'node:os';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
const AQUI = dirname(fileURLToPath(import.meta.url)), win = platform() === 'win32', CASA = homedir();
export const ESTILOS = JSON.parse(readFileSync(join(AQUI, '..', 'estilos.json'), 'utf8'));
const args = process.argv.slice(2), orden = args[0], op = (n, d) => { const i = args.indexOf(`--${n}`); return i < 0 ? d : args[i + 1]; };
const salir = (m) => { console.error(m); process.exit(1); };
const hay = (c, a = ['-version']) => { const r = spawnSync(c, a, { encoding: 'utf8' }); return !r.error && r.status === 0; };
function blender() {
  const c = [process.env.BLENDER, '/Applications/Blender.app/Contents/MacOS/Blender', join(CASA, 'Applications/Blender.app/Contents/MacOS/Blender')];
  if (win) { const b = join(process.env.ProgramFiles || 'C:\\Program Files', 'Blender Foundation'); if (existsSync(b)) for (const d of readdirSync(b).sort((x, y) => y.localeCompare(x, undefined, { numeric: true }))) c.push(join(b, d, 'blender.exe')); }
  const ruta = c.find((x) => x && existsSync(x)); if (ruta) return ruta; if (hay('blender', ['--version'])) return 'blender';
  salir(`FALTA BLENDER (es gratis). En ${win ? 'Windows: winget install -e --id BlenderFoundation.Blender' : 'Mac: brew install --cask blender'}`);
}
const ffmpeg = () => (hay('ffmpeg') ? 'ffmpeg' : salir(`FALTA FFMPEG. En ${win ? 'Windows: winget install -e --id Gyan.FFmpeg' : 'Mac: brew install ffmpeg'}`));
const limpio = (t) => String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const buscar = (n) => { const k = limpio(n); return ESTILOS.find((e) => e.id === k || limpio(e.nombre) === k || (e.alias || []).some((a) => limpio(a) === k)) || salir(`No conozco el estilo «${n}». Estos hay: ${ESTILOS.map((e) => e.nombre).join(' · ')}`); };
const base = () => join(CASA, win ? '' : 'Documents', 'mis-animaciones-3d');
const carpeta = (n) => { if (!limpio(n)) salir('Falta el nombre del proyecto.'); return join(base(), limpio(n)); };
function correr(datos) {
  const r = spawnSync(blender(), ['-b', '--factory-startup', '-P', join(AQUI, 'cuadros.py'), '--', JSON.stringify(datos)], { encoding: 'utf8', maxBuffer: 1 << 28 }); const t = `${r.stdout}\n${r.stderr}`;
  if (/Traceback|Error:/.test(t) && !/CUADROS|ESCENA_GUARDADA/.test(t)) salir(`LA ESCENA TIENE UN ERROR:\n${t.split('\n').filter((l) => /Error|File .*escena|line \d/.test(l)).slice(-8).join('\n')}`);
  return t;
}
const ACABADOS = {
  limpio: 'format=yuv420p',
  cine: "split[a][b];[b]colorlevels=rimin=0.55:gimin=0.5:bimin=0.5,gblur=sigma=26[g];[a][g]blend=all_mode=screen:all_opacity=0.42,noise=alls=5:allf=t,vignette=PI/5.5,format=yuv420p",
  pintura: "split[a][b];[b]colorlevels=rimin=0.5:gimin=0.5:bimin=0.5,gblur=sigma=30[g];[a]smartblur=lr=1.6:ls=0.8:lt=-6,format=gbrp[c];[g]format=gbrp[g2];[c][g2]blend=all_mode=screen:all_opacity=0.5,noise=alls=4:allf=t,vignette=PI/5.5,format=yuv420p",
  pelicula: "gblur=sigma=0.9,split[a][b];[b]colorlevels=rimin=0.5:gimin=0.55:bimin=0.55,colorchannelmixer=rr=1.1:gg=0.62:bb=0.6,gblur=sigma=20[g];[a][g]blend=all_mode=screen:all_opacity=0.6,rgbashift=rh=2:bh=-2,eq=contrast=0.95:saturation=1.06:gamma=1.04,noise=alls=11:allf=t,vignette=PI/6,format=yuv420p",
};
function datosDe(ruta) { const t = readFileSync(ruta, 'utf8'); return { acabado: (t.match(/ACABADO[^=\n]*=.*'(pelicula|cine|pintura|limpio)'/) || [])[1] || 'limpio' }; }
function armar(cuadros, escena, salida, ancho = 1080) {
  const a = datosDe(escena).acabado; const v = `[0:v]format=gbrp,${ACABADOS[a]}${ancho === 1080 ? '' : `,scale=${ancho}:-2:flags=lanczos`}[v]`;
  const r = spawnSync(ffmpeg(), ['-v', 'error', '-y', '-framerate', '24', '-i', join(cuadros, '%05d.png'), '-filter_complex', v, '-map', '[v]', '-c:v', 'libx264', '-crf', ancho === 1080 ? '17' : '24', '-preset', 'slow', '-movflags', '+faststart', salida], { encoding: 'utf8' }); if (r.status) salir(r.stderr);
}
function hoja(escena, ficha, dest, tiempos) {
  const t = join(dirname(dest), '.hoja'); rmSync(t, { recursive: true, force: true }); mkdirSync(t, { recursive: true });
  const d = Number(ficha.duracion || (readFileSync(escena, 'utf8').match(/^NOMBRE, DURACION.*?= *'[^']*', *([\d.]+)/m) || [])[1] || 5); const n = Math.round(d * 24); const pedidos = tiempos ? String(tiempos).split(',').map(Number) : []; if (pedidos.some((x) => !(x >= 0 && x <= d)) || pedidos.length > 8) salir(`--tiempos lleva hasta 8 segundos entre 0 y ${d}, separados por comas: 3,11.2`);
  const lista = [...new Set(pedidos.length ? pedidos.map((x) => Math.min(n - 1, Math.round(x * 24))) : Array.from({ length: 8 }, (_, i) => Math.min(n - 1, Math.round(3 + (n - 6) * i / 7))))].sort((a, b) => a - b);
  const t0 = correr({ escena, ficha, salida: t, escala: 0.5, lista }); const fs = readdirSync(t).filter((f) => f.endsWith('.png')).sort(); if (!fs.length) salir('No salió ningún cuadro.');
  fs.forEach((f, i) => copyFileSync(join(t, f), join(t, `h${i}.png`))); const r = spawnSync(ffmpeg(), ['-v', 'error', '-y', '-start_number', '0', '-i', join(t, 'h%d.png'), '-vf', 'scale=400:-1,tile=4x2:padding=8', '-frames:v', '1', dest], { encoding: 'utf8' }); if (r.status) salir(r.stderr); rmSync(t, { recursive: true, force: true }); console.log(`HOJA ${dest}\nSegundos, de izquierda a derecha: ${lista.map((x) => (x / 24).toFixed(1)).join(' · ')}`);
  const seg = Number((t0.match(/POR_CUADRO ([\d.]+)/) || [])[1]); if (seg) console.log(`Dura ${d} s (${n} cuadros). El video final tarda cerca de ${Math.max(1, Math.ceil(seg * (/'AgX'/.test(readFileSync(escena, 'utf8')) ? 3.2 : 1.8) * n / 60))} min en esta compu.`);
}
const leer = (c) => { const f = join(c, 'escena.py'); if (!existsSync(f)) salir(`No existe ${f}. Empieza con: nuevo <nombre> --estilo "…"`); const j = join(c, 'ficha.json'); return { escena: f, ficha: existsSync(j) ? JSON.parse(readFileSync(j, 'utf8')) : {} }; };

if (orden === 'lista') for (const e of ESTILOS) console.log(`${e.grupo} · ${e.nombre} — ${e.queSeVe}`);
else if (orden === 'comprobar') { const v = spawnSync(blender(), ['--version'], { encoding: 'utf8' }).stdout.split('\n')[0]; ffmpeg(); console.log(`✓ ${v} · ✓ ffmpeg · ${Math.round(totalmem() / 2 ** 30)} GB de memoria`); }
else if (orden === 'nuevo') {
  const e = buscar(op('estilo', '')), c = carpeta(args[1]); if (existsSync(join(c, 'escena.py'))) salir(`Ya existe ${c}. Usa otro nombre: no piso tu trabajo.`);
  mkdirSync(c, { recursive: true }); copyFileSync(join(AQUI, 'estilos', `${e.id}.py`), join(c, 'escena.py')); writeFileSync(join(c, 'ficha.json'), '{}\n'); console.log(`LISTO ${c}\nEstilo: ${e.nombre}. Edita escena.py con su historia y corre: hoja ${limpio(args[1])}`);
} else if (orden === 'hoja') { const c = carpeta(args[1]); const { escena, ficha } = leer(c); hoja(escena, ficha, join(c, op('tiempos') ? 'hoja-detalle.jpg' : 'hoja.jpg'), op('tiempos')); }
else if (orden === 'render') {
  const c = carpeta(args[1]), { escena, ficha } = leer(c), q = join(c, 'cuadros'), firma = join(q, 'firma.txt'), huella = readFileSync(escena, 'utf8') + JSON.stringify(ficha);
  if (existsSync(firma) && readFileSync(firma, 'utf8') !== huella) rmSync(q, { recursive: true, force: true }); mkdirSync(q, { recursive: true }); writeFileSync(firma, huella);
  const t = correr({ escena, ficha, salida: q, segundos: op('minutos') ? Number(op('minutos')) * 60 : 0 }); console.log((t.match(/CUADROS.*/) || [''])[0]);
  if (/RENDER_SIGUE/.test(t)) console.log('RENDER_SIGUE: corre la misma orden para continuar.'); else { armar(q, escena, join(c, 'video.mp4')); console.log(`VIDEO ${join(c, 'video.mp4')}`); }
} else if (orden === 'muestra') {   // para probar un estilo tal cual viene
  const e = buscar(args[1]), d = resolve(op('salida', join(base(), 'muestras'))), q = join(d, `.${e.id}`), escena = join(AQUI, 'estilos', `${e.id}.py`); rmSync(q, { recursive: true, force: true }); mkdirSync(q, { recursive: true });
  const t = correr({ escena, ficha: {}, salida: q }); console.log((t.match(/CUADROS.*/) || [''])[0]); armar(q, escena, join(d, `${e.id}.mp4`), Number(op('ancho', 1080))); rmSync(q, { recursive: true, force: true }); console.log(`VIDEO ${join(d, `${e.id}.mp4`)}`);
} else if (orden === 'abrir') { const c = carpeta(args[1]), { escena, ficha } = leer(c); correr({ escena, ficha, salida: c, guardar: join(c, 'escena.blend') }); console.log(`ESCENA ${join(c, 'escena.blend')} (es el primer cuadro: el movimiento vive en escena.py)`); }
else console.log('Órdenes: comprobar · lista · nuevo <nombre> --estilo "…" · hoja <nombre> [--tiempos 3,11.2] · render <nombre> [--minutos 8] · muestra "<estilo>" · abrir <nombre>');
