// Prueba de fugas: pinta el cuadro SOLO con relleno y SOLO con tinta. Donde dos colores se tocan tiene que haber tinta encima.
// node fugas.mjs calco.html carpeta 3,38,...
import {createRequire} from 'node:module';import {resolve} from 'node:path';import {writeFileSync,mkdirSync} from 'node:fs';import {homedir} from 'node:os';
const {chromium}=createRequire(homedir()+'/.claude/skills/animacion-dibujada-f100k/')('playwright-core');const[,,pz,out,cs]=process.argv;mkdirSync(out,{recursive:true});
const n=await chromium.launch({channel:'chrome',args:['--allow-file-access-from-files']}),p=await n.newPage();p.on('pageerror',e=>console.log('ERROR',e.message));await p.goto('file://'+resolve(pz)+'?render');await p.evaluate('LISTO');
for(const f of cs.split(','))for(const m of['relleno','tinta']){const d=await p.evaluate(([f,m])=>{draw(+f,m);return document.querySelector('canvas').toDataURL('image/png')},[f,m]);writeFileSync(`${out}/${f}_${m}.png`,Buffer.from(d.split(',')[1],'base64'))}
await n.close();
