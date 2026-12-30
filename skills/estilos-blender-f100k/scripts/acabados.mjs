// Los 10 acabados: Blender dibuja las capas y el pintor las convierte, los dos a la vez. Aquí también se arma el video.
import { spawn, spawnSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync, readdirSync, rmSync } from 'node:fs';
import { cpus, totalmem } from 'node:os';
import { join, resolve, dirname, isAbsolute } from 'node:path';
import { SKILL, CAJA, buscarBlender, blender, ffmpeg, pythonDeBlender, probarPiezas, entorno, salir } from './comun.mjs';

const PASO = { comic: 2, plano: 2, mapa: 1, cuaderno: 2, afiche: 2, blanconegro: 2, pixel: 3, luna: 1, estudio: 1, plasti: 3 }, TRES = ['luna', 'estudio', 'plasti'], FPS = 30;
const TODOS = ['luna', 'comic', 'plano', 'mapa', 'cuaderno', 'plasti', 'afiche', 'blanconegro', 'pixel', 'estudio'];
const HEX = /^#[0-9a-f]{6}$/i;
export function revisarFicha(ficha, carpeta) {
  const f = structuredClone(ficha); f.duracion = Number(f.duracion || (f.acabado === 'todos' ? 10 : 5)); if (!(f.duracion >= 2 && f.duracion <= 12)) salir('La duración va de 2 a 12 segundos.');
  if (f.modelo) { f.modelo = isAbsolute(f.modelo) ? f.modelo : resolve(carpeta, f.modelo); if (!existsSync(f.modelo)) salir(`No encuentro el modelo 3D: ${f.modelo}`); }
  for (const [k, v] of Object.entries(f.colores || {})) if (!HEX.test(v)) salir(`El color «${k}» va así: #ff6a3d`);
  if (f.acabado !== 'todos' && !PASO[f.acabado]) salir(`No conozco el acabado «${f.acabado}».`); return f;
}
function plan(ficha, orden = TODOS) {      // qué acabado lleva cada cuadro y de qué cuadro sale
  const n = Math.round(ficha.duracion * FPS), es = ficha.acabado === 'todos' ? orden : [ficha.acabado], cuadros = [];
  es.forEach((e, i) => { const a = Math.round((n * i) / es.length), b = Math.round((n * (i + 1)) / es.length); for (let f = a; f < b; f++) cuadros.push({ f, e, g: a + Math.floor((f - a) / PASO[e]) * PASO[e] }); });
  return { n, cuadros };
}
const num = (x) => String(x).padStart(5, '0');
async function dibujar({ ficha, cuadros, n, salida, tam, tam3, segundos = 0 }) {
  const p = pythonDeBlender(), falla = p ? (existsSync(p.paquetes) ? probarPiezas(p) : 'no están') : 'no hay Blender'; if (falla) salir(`FALTAN LAS PIEZAS DE LOS ACABADOS (${falla}). Corre: instalar`);
  mkdirSync(salida, { recursive: true }); const pide = new Map(); for (const c of cuadros) pide.set(`${c.e}|${c.g}`, c);
  const faltan = [...pide.values()].filter((c) => !existsSync(join(salida, `${num(c.g)}.png`))), modos = {}; for (const c of faltan) (modos[TRES.includes(c.e) ? c.e : 'capas'] ||= []).push(c);
  const marca = join(CAJA, `tarjeta-lista-${buscarBlender().v}`), pesado = TRES.some((m) => modos[m]); if (pesado && !existsSync(marca)) console.log('La primera vez, Blender prepara tu tarjeta de video. Puede tardar varios minutos y no se repite.');
  const t0 = Date.now(), tiempos = {}; let completo = true;
  for (const [modo, lista] of Object.entries(modos)) {
    const queda = segundos ? segundos - (Date.now() - t0) / 1000 : 0; if (segundos && queda < 5) { completo = false; break; }
    const capas = join(salida, `.${modo}`), fin = join(capas, 'fin'); rmSync(fin, { force: true }); mkdirSync(capas, { recursive: true }); for (const f of readdirSync(capas)) if (f.startsWith('tmp_')) rmSync(join(capas, f));
    const ext = modo === 'capas' ? 'exr' : 'png', T = modo === 'capas' ? tam : tam3, gs = [...new Set(lista.map((c) => c.g))].sort((a, b) => a - b);
    const manos = Math.max(1, Math.min(4, gs.length, Math.floor(cpus().length / 3), Math.floor(totalmem() / 2 ** 30 / 4))), turnos = Array.from({ length: manos }, () => []);
    gs.forEach((g, i) => { const cs = lista.filter((c) => c.g === g); cs.forEach((c, j) => turnos[i % manos].push([c.e, g, join(capas, `${num(g)}.${ext}`), join(salida, `${num(g)}.png`), j === cs.length - 1])); });
    let error = '', reg = ''; const hijos = [], lanzar = (cmd, a, env) => new Promise((ok) => { const h = spawn(cmd, a, { env, windowsHide: true }); let t = ''; hijos.push(h); h.stdout.on('data', (d) => { t += d; }); h.stderr.on('data', (d) => { t += d; }); h.on('error', (x) => ok({ c: 1, t: String(x) })); h.on('close', (c) => ok({ c, t })); });
    const cierra = (r) => { if (r.c && !error) { error = r.t; hijos.forEach((h) => h.kill()); } reg += r.t; };
    const pinta = lanzar(blender(), ['-b', '--factory-startup', '--python-exit-code', '3', '-P', join(SKILL, 'acabados', 'escena3d.py'), '--', JSON.stringify({ modo, ficha, total: n, lista: gs, tam: T, salida: capas, segundos: queda })], entorno()).then((r) => { cierra(r); writeFileSync(fin, ''); });
    await new Promise((ok) => { const v = setInterval(() => { if (existsSync(join(capas, 'encuadre.json')) || existsSync(fin)) { clearInterval(v); ok(); } }, 150); });
    if (!error) await Promise.all(turnos.map((trabajos) => lanzar(p.python, [join(SKILL, 'acabados', 'acabados.py'), JSON.stringify({ ficha, tam, capas, fin, trabajos })], entorno({ F100K_PAQUETES: p.paquetes })).then(cierra)));
    await pinta; if (error) { rmSync(capas, { recursive: true, force: true }); salir(`NO SALIÓ EL DIBUJO:\n${error.split('\n').filter((l) => /Error|error:|No |line \d/.test(l)).slice(-6).join('\n') || error.slice(-600)}`); }
    const ts = [...reg.matchAll(/^CUADRO \S+ \d+ ([\d.]+)/gm)].map((m) => +m[1]); if (ts.length > 1) tiempos[modo] = ts.slice(1).reduce((a, b) => a + b, 0) / (ts.length - 1); else if (ts.length && (modo === 'capas' || existsSync(marca))) tiempos[modo] = ts[0]; else if (ts.length) tiempos.aprox = true; // el primer cuadro incluye preparar la tarjeta
    const cpu = /DIBUJA_CON procesador/.test(reg); if (cpu) console.log('Tu compu no tiene una tarjeta de video compatible: este acabado va a tardar bastante más.');
    if (/SE_ACABO_EL_TIEMPO/.test(reg)) completo = false; rmSync(capas, { recursive: true, force: true }); if (!completo) break;
  }
  if (completo && pesado) writeFileSync(marca, '');
  return { completo, tiempos, hechos: [...pide.values()].filter((c) => existsSync(join(salida, `${num(c.g)}.png`))).length, de: pide.size };
}
const correrF = (a) => { const r = spawnSync(ffmpeg(), ['-v', 'error', '-y', ...a], { encoding: 'utf8' }); if (r.status) salir(r.stderr || String(r.error)); };
export async function hojaAcabado(ficha, carpeta, tiempos) {
  const t = join(carpeta, '.hoja'); rmSync(t, { recursive: true, force: true }); const { n, cuadros } = plan(ficha), pedidos = tiempos ? String(tiempos).split(',').map(Number) : [];
  if (pedidos.some((x) => !(x >= 0 && x <= ficha.duracion)) || pedidos.length > 8) salir(`--tiempos lleva hasta 8 segundos entre 0 y ${ficha.duracion}, separados por comas: 1,3.5`);
  const juntos = ficha.acabado === 'todos', k = juntos ? 10 : 8, fs = [...new Set(pedidos.length ? pedidos.map((x) => Math.min(n - 1, Math.round(x * FPS))) : Array.from({ length: k }, (_, i) => Math.min(n - 1, Math.round(juntos ? (n * (i + 0.5)) / k : 2 + ((n - 6) * i) / 7))))].sort((a, b) => a - b), cs = fs.map((f) => ({ ...cuadros[f], g: f }));
  const r = await dibujar({ ficha, cuadros: cs, n, salida: t, tam: [540, 960], tam3: [540, 960] }), dest = join(carpeta, tiempos ? 'hoja-detalle.jpg' : 'hoja.jpg');
  writeFileSync(join(t, 'l.txt'), cs.map((c) => `file '${num(c.g)}.png'`).join('\n')); const col = juntos ? 5 : 4;
  correrF(['-f', 'concat', '-i', join(t, 'l.txt'), '-vf', `scale=${juntos ? 320 : 400}:-1,tile=${Math.min(col, cs.length)}x${Math.ceil(cs.length / col)}:padding=8`, '-frames:v', '1', dest]); rmSync(t, { recursive: true, force: true });
  console.log(`HOJA ${dest}\nSegundos, de izquierda a derecha: ${fs.map((x) => (x / FPS).toFixed(1)).join(' · ')}`);
  let seg = 25; const pl = [...new Map(cuadros.map((c) => [`${c.e}|${c.g}`, c])).values()]; for (const c of pl) seg += TRES.includes(c.e) ? (r.tiempos[c.e] || 3) * (ficha.alta ? 4 : 1.8) + 0.2 : Math.max(0.6, (r.tiempos.capas || 0.4) * 2);
  console.log(`Dura ${ficha.duracion} s. El video final tarda cerca de ${Math.max(1, Math.ceil(seg / 60))} min en esta compu.`);
}
export async function renderAcabado(ficha, carpeta, { minutos = 0, video = 'video.mp4', orden } = {}) {
  const q = join(carpeta, 'cuadros'), firma = join(q, 'firma.txt'), huella = JSON.stringify(ficha), { n, cuadros } = plan(ficha, orden);
  if (existsSync(firma) && readFileSync(firma, 'utf8') !== huella) rmSync(q, { recursive: true, force: true }); mkdirSync(q, { recursive: true }); writeFileSync(firma, huella);
  const r = await dibujar({ ficha, cuadros, n, salida: q, tam: [1080, 1920], tam3: ficha.alta ? [1080, 1920] : [720, 1280], segundos: minutos * 60 }); console.log(`CUADROS ${r.hechos} de ${r.de}`);
  if (!r.completo || r.hechos < r.de) return console.log('RENDER_SIGUE: corre la misma orden para continuar.'), false;
  writeFileSync(join(q, 'l.txt'), cuadros.map((c) => `file '${num(c.g)}.png'\nduration ${1 / FPS}`).join('\n') + `\nfile '${num(cuadros.at(-1).g)}.png'\n`);
  correrF(['-f', 'concat', '-i', join(q, 'l.txt'), '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-r', String(FPS), '-frames:v', String(n), '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', join(carpeta, video)]); console.log(`VIDEO ${join(carpeta, video)}`); return true;
}
export function abrirAcabado(ficha, carpeta) {
  const modo = TRES.includes(ficha.acabado) ? ficha.acabado : 'capas', t = join(carpeta, '.abrir'), dest = join(carpeta, 'escena.blend');
  const r = spawnSync(blender(), ['-b', '--factory-startup', '--python-exit-code', '3', '-P', join(SKILL, 'acabados', 'escena3d.py'), '--', JSON.stringify({ modo, ficha, total: Math.round(ficha.duracion * FPS), lista: [], tam: [1080, 1920], salida: t, guardar: dest })], { encoding: 'utf8', env: entorno(), maxBuffer: 1 << 28 }); rmSync(t, { recursive: true, force: true });
  if (!/ESCENA_GUARDADA/.test(r.stdout)) salir(r.stderr); console.log(`ESCENA ${dest} (es el primer cuadro; el dibujo se pone después, fuera de Blender)`);
}
