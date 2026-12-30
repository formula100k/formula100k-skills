// El selector: abre una página en la propia compu (nada sale a internet), espera la elección y se la devuelve a Claude.
import { createServer } from 'node:http';
import { createReadStream, createWriteStream, existsSync, mkdirSync, statSync, writeFileSync, rmSync, renameSync, readFileSync } from 'node:fs';
import { randomBytes } from 'node:crypto';
import { join, extname, basename } from 'node:path';
import { pipeline } from 'node:stream/promises';
import { SKILL, base, limpio, abrirArchivo } from './comun.mjs';

const TIPOS = { '.html': 'text/html; charset=utf-8', '.m4v': 'video/mp4', '.jpg': 'image/jpeg', '.ttf': 'font/ttf' }, MODELOS = ['.glb', '.gltf', '.obj', '.fbx', '.stl'], TOPE = 300 * 2 ** 20;
const texto = (v, n) => String(v ?? '').replace(/[\u0000-\u001f]+/g, ' ').trim().slice(0, n);
export function ordenar(d, estilos, dirModelos) {       // solo pasa lo que el programa conoce
  const e = estilos.find((x) => x.id === d.estilo); if (!e) return null; const r = { estilo: e.id, nombre: e.nombre, tema: texto(d.tema, 400), duracion: Math.min(e.acabado ? 12 : 60, Math.max(3, Number(d.duracion) || 5)) };
  if (e.acabado) {
    r.colores = {}; for (const k of ['traje', 'detalle', 'visor']) if (/^#[0-9a-f]{6}$/i.test(d.colores?.[k] || '')) r.colores[k] = d.colores[k];
    if (d.modelo) { const f = join(dirModelos, basename(String(d.modelo))); if (existsSync(f)) r.modelo = f; }
  }
  return r;
}
export async function elegir(estilos, { minutos = 9, abrir = true } = {}) {
  const llave = randomBytes(12).toString('hex'), dir = join(SKILL, 'elegir'), guardado = base(), dirModelos = join(guardado, 'modelos'); mkdirSync(guardado, { recursive: true });
  const lista = estilos.map((e) => ({ id: e.id, nombre: e.nombre, grupo: e.grupo, queSeVe: e.queSeVe, sirvePara: e.sirvePara, acabado: e.acabado || '' }));
  let listo; const fin = new Promise((ok) => { listo = ok; });
  const srv = createServer(async (q, s) => {
    const di = (c, t, tipo = 'text/plain; charset=utf-8') => { s.writeHead(c, { 'content-type': tipo, 'cache-control': 'no-store' }); s.end(t); };
    try {
      const yo = `127.0.0.1:${srv.address().port}`, u = new URL(q.url, `http://${yo}`); if (q.headers.host !== yo) return di(403, 'No');
      if (q.method === 'GET' && u.pathname.startsWith('/m/')) {
        const f = basename(decodeURIComponent(u.pathname)), r = [join(dir, 'muestras', f), join(SKILL, 'acabados', 'letras', f)].find((x) => TIPOS[extname(f)] && existsSync(x)); if (!r) return di(404, 'No está');
        const t = statSync(r).size, m = /bytes=(\d+)-(\d*)/.exec(q.headers.range || ''), a = m ? Math.min(+m[1], t - 1) : 0, b = m && m[2] ? Math.min(+m[2], t - 1) : t - 1;
        s.writeHead(m ? 206 : 200, { 'content-type': TIPOS[extname(f)], 'accept-ranges': 'bytes', 'content-length': b - a + 1, ...(m ? { 'content-range': `bytes ${a}-${b}/${t}` } : {}) }); return createReadStream(r, { start: a, end: b }).pipe(s);
      }
      if (u.searchParams.get('k') !== llave) return di(403, 'Abre el selector desde Claude.');
      if (q.method === 'GET' && u.pathname === '/') return di(200, readFileSync(join(dir, 'index.html'), 'utf8').replace('/*ESTILOS*/[]', () => JSON.stringify(lista).replace(/</g, '\\u003c')), TIPOS['.html']);
      if (q.method !== 'POST' || (q.headers.origin && q.headers.origin !== `http://${yo}`)) return di(405, 'No');
      if (u.pathname === '/modelo') {
        const n = basename(u.searchParams.get('n') || ''), x = extname(n).toLowerCase(); if (!MODELOS.includes(x)) return di(400, 'El modelo tiene que ser .glb, .gltf, .obj, .fbx o .stl');
        if (Number(q.headers['content-length']) > TOPE) return di(413, 'Ese archivo pesa más de 300 MB.'); mkdirSync(dirModelos, { recursive: true });
        const f = `${limpio(n.slice(0, -x.length)) || 'modelo'}${x}`, tmp = join(dirModelos, `.${f}.parte`); let van = 0; q.on('data', (d) => { van += d.length; if (van > TOPE) q.destroy(new Error('muy grande')); });
        try { await pipeline(q, createWriteStream(tmp)); renameSync(tmp, join(dirModelos, f)); } catch (e) { rmSync(tmp, { force: true }); throw e; } return di(200, JSON.stringify({ archivo: f }), 'application/json');
      }
      if (u.pathname === '/elegir') {
        let t = ''; for await (const d of q) { t += d; if (t.length > 2e4) return di(413, 'Muy largo'); }
        const r = ordenar(JSON.parse(t), estilos, dirModelos); if (!r) return di(400, 'Ese estilo no existe'); di(200, 'ok'); return listo(r);
      }
      di(404, 'No está');
    } catch (e) { if (!s.headersSent) di(500, `No se pudo: ${e.message}`); }
  });
  await new Promise((ok) => srv.listen(0, '127.0.0.1', ok)); const url = `http://127.0.0.1:${srv.address().port}/?k=${llave}`; console.log(`SELECTOR ${url}\nEsperando la elección…`); if (abrir) abrirArchivo(url);
  const t = setTimeout(() => listo(null), minutos * 60e3), r = await fin; clearTimeout(t); setTimeout(() => process.exit(0), 700).unref(); srv.close(); srv.closeIdleConnections?.();
  if (!r) { console.log('SIN_ELECCION: se cerró por tiempo. Corre elegir otra vez si quiere seguir mirando.'); process.exit(0); }
  writeFileSync(join(guardado, 'eleccion.json'), `${JSON.stringify(r, null, 2)}\n`); console.log(`ELECCION ${JSON.stringify(r)}`);
}
