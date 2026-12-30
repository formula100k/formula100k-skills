#!/usr/bin/env node
// Estilos de Blender: instalar · elegir · lista · nuevo · hoja · render · muestra · abrir. Funciona igual en Mac y en Windows.
import { spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync, copyFileSync, readdirSync, rmSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { AQUI, base, blender, ffmpeg, entorno, limpio, salir } from './comun.mjs';
import { instalar, estado, decir } from './instalar.mjs';
import { revisarFicha, hojaAcabado, renderAcabado, abrirAcabado } from './acabados.mjs';
export const ESTILOS = JSON.parse(readFileSync(join(AQUI, '..', 'estilos.json'), 'utf8'));
const args = process.argv.slice(2), orden = args[0], op = (n, d) => { const i = args.indexOf(`--${n}`); return i < 0 ? d : args[i + 1]; };
const buscar = (n) => { const k = limpio(n); return ESTILOS.find((e) => e.id === k || limpio(e.nombre) === k) || ESTILOS.find((e) => (e.alias || []).some((a) => limpio(a) === k)) || salir(`No conozco el estilo «${n}». Estos hay: ${ESTILOS.map((e) => e.nombre).join(' · ')}`); };
const carpeta = (n) => { if (!limpio(n)) salir('Falta el nombre del proyecto.'); return join(base(), limpio(n)); };
function correr(datos) {
  const r = spawnSync(blender(), ['-b', '--factory-startup', '-P', join(AQUI, 'cuadros.py'), '--', JSON.stringify(datos)], { encoding: 'utf8', maxBuffer: 1 << 28, env: entorno() }); const t = `${r.stdout}\n${r.stderr}`;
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
const leerJSON = (j) => { try { return JSON.parse(readFileSync(j, 'utf8')); } catch (x) { return salir(`ficha.json tiene un error de escritura: ${x.message}`); } };
const esAcabado = (c) => { const j = join(c, 'ficha.json'); if (!existsSync(j) || existsSync(join(c, 'escena.py'))) return null; const f = leerJSON(j); return f.acabado ? revisarFicha(f, c) : null; };
const leer = (c) => { const f = join(c, 'escena.py'); if (!existsSync(f)) salir(`No existe ${f}. Empieza con: nuevo <nombre> --estilo "…"`); const j = join(c, 'ficha.json'); return { escena: f, ficha: existsSync(j) ? leerJSON(j) : {} }; };

if (orden === 'lista') for (const e of ESTILOS) console.log(`${e.grupo} · ${e.nombre} — ${e.queSeVe}`);
else if (orden === 'instalar') await instalar();
else if (orden === 'comprobar') { const e = estado(); decir(e); console.log(e.listo ? 'TODO_LISTO' : 'FALTA_ALGO: corre instalar'); if (!e.listo) process.exit(1); }
else if (orden === 'elegir') await (await import('./elegir.mjs')).elegir(ESTILOS, { minutos: Number(op('minutos', 9)), abrir: !args.includes('--sin-abrir') });
else if (orden === 'nuevo') {
  const e = buscar(op('estilo', '')), c = carpeta(args[1]); if (existsSync(join(c, 'escena.py')) || existsSync(join(c, 'ficha.json'))) salir(`Ya existe ${c}. Usa otro nombre: no piso tu trabajo.`);
  if (e.acabado) {
    const f = { acabado: e.acabado, duracion: e.acabado === 'todos' ? 10 : 5 }; if (op('modelo')) f.modelo = resolve(op('modelo')); revisarFicha(f, c);
    mkdirSync(c, { recursive: true }); writeFileSync(join(c, 'ficha.json'), `${JSON.stringify(f, null, 2)}\n`); console.log(`LISTO ${c}\nEstilo: ${e.nombre}. Completa ficha.json (references/acabados.md) y corre: hoja ${limpio(args[1])}`); process.exit(0);
  }
  mkdirSync(c, { recursive: true }); copyFileSync(join(AQUI, 'estilos', `${e.id}.py`), join(c, 'escena.py')); writeFileSync(join(c, 'ficha.json'), '{}\n'); console.log(`LISTO ${c}\nEstilo: ${e.nombre}. Edita escena.py con su historia y corre: hoja ${limpio(args[1])}`);
} else if (orden === 'modelar') {   // construir el objeto de la persona cuando no tiene un archivo 3D
  const c = carpeta(args[1]), py = join(c, 'modelo.py'), glb = join(c, 'modelo.glb'), j = join(c, 'ficha.json'); if (!existsSync(j) || !leerJSON(j).acabado) salir('Primero: nuevo <nombre> --estilo "…" con uno de los 10 acabados.');
  if (!existsSync(py)) { copyFileSync(join(AQUI, 'modelo_base.py'), py); console.log(`LISTO ${py}\nTrae una taza de ejemplo: cámbiala por su producto y corre la misma orden.`); }
  else {
    const r = spawnSync(blender(), ['-b', '--factory-startup', '--python-exit-code', '3', '-P', join(AQUI, 'modelar.py'), '--', py, glb], { encoding: 'utf8', env: entorno(), maxBuffer: 1 << 28 }); if (!/MODELO_GUARDADO/.test(r.stdout)) salir(`EL MODELO TIENE UN ERROR:\n${`${r.stdout}\n${r.stderr}`.split('\n').filter((l) => /Error|modelo\.py|line \d/.test(l)).slice(-6).join('\n')}`);
    const f = leerJSON(j); f.modelo = 'modelo.glb'; f.modelo_v = (f.modelo_v || 0) + 1; writeFileSync(j, `${JSON.stringify(f, null, 2)}\n`); console.log(`MODELO ${glb}\nYa quedó puesto en ficha.json. Míralo con: hoja ${limpio(args[1])}`);
  }
}
else if (orden === 'hoja' && esAcabado(carpeta(args[1]))) await hojaAcabado(esAcabado(carpeta(args[1])), carpeta(args[1]), op('tiempos'));
else if (orden === 'render' && esAcabado(carpeta(args[1]))) await renderAcabado(esAcabado(carpeta(args[1])), carpeta(args[1]), { minutos: Number(op('minutos', 0)) });
else if (orden === 'abrir' && esAcabado(carpeta(args[1]))) abrirAcabado(esAcabado(carpeta(args[1])), carpeta(args[1]));
else if (orden === 'hoja') { const c = carpeta(args[1]); const { escena, ficha } = leer(c); hoja(escena, ficha, join(c, op('tiempos') ? 'hoja-detalle.jpg' : 'hoja.jpg'), op('tiempos')); }
else if (orden === 'render') {
  const c = carpeta(args[1]), { escena, ficha } = leer(c), q = join(c, 'cuadros'), firma = join(q, 'firma.txt'), huella = readFileSync(escena, 'utf8') + JSON.stringify(ficha);
  if (existsSync(firma) && readFileSync(firma, 'utf8') !== huella) rmSync(q, { recursive: true, force: true }); mkdirSync(q, { recursive: true }); writeFileSync(firma, huella);
  const t = correr({ escena, ficha, salida: q, segundos: op('minutos') ? Number(op('minutos')) * 60 : 0 }); console.log((t.match(/CUADROS.*/) || [''])[0]);
  if (/RENDER_SIGUE/.test(t)) console.log('RENDER_SIGUE: corre la misma orden para continuar.'); else { armar(q, escena, join(c, 'video.mp4')); console.log(`VIDEO ${join(c, 'video.mp4')}`); }
} else if (orden === 'muestra') {   // para probar un estilo tal cual viene
  const e = buscar(args[1]), d = resolve(op('salida', join(base(), 'muestras'))), q = join(d, `.${e.id}`);
  if (e.acabado) { mkdirSync(q, { recursive: true }); if (await renderAcabado(revisarFicha({ acabado: e.acabado, duracion: Number(op('duracion', 0)) || undefined }, d), q, { minutos: Number(op('minutos', 0)), video: `${e.id}.mp4` })) { copyFileSync(join(q, `${e.id}.mp4`), join(d, `${e.id}.mp4`)); rmSync(q, { recursive: true, force: true }); console.log(`VIDEO ${join(d, `${e.id}.mp4`)}`); } process.exit(0); }
  const escena = join(AQUI, 'estilos', `${e.id}.py`); rmSync(q, { recursive: true, force: true }); mkdirSync(q, { recursive: true });
  const t = correr({ escena, ficha: {}, salida: q }); console.log((t.match(/CUADROS.*/) || [''])[0]); armar(q, escena, join(d, `${e.id}.mp4`), Number(op('ancho', 1080))); rmSync(q, { recursive: true, force: true }); console.log(`VIDEO ${join(d, `${e.id}.mp4`)}`);
} else if (orden === 'abrir') { const c = carpeta(args[1]), { escena, ficha } = leer(c); correr({ escena, ficha, salida: c, guardar: join(c, 'escena.blend') }); console.log(`ESCENA ${join(c, 'escena.blend')} (es el primer cuadro: el movimiento vive en escena.py)`); }
else console.log('Órdenes: instalar · comprobar · elegir · lista · nuevo <nombre> --estilo "…" [--modelo archivo.glb] · modelar <nombre> · hoja <nombre> [--tiempos 3,11.2] · render <nombre> [--minutos 8] · muestra "<estilo>" · abrir <nombre>');
