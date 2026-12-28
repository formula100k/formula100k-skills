// node nuevo.mjs <carpeta-del-corto>   copia la plantilla y el motor; nunca pisa un corto que ya existe
import {cpSync,existsSync,mkdirSync} from 'node:fs';import {resolve,join,dirname} from 'node:path';import {fileURLToPath} from 'node:url';
const S=join(dirname(fileURLToPath(import.meta.url)),'..'),d=process.argv[2]&&resolve(process.argv[2]);
if(!d){console.log('Uso: node nuevo.mjs <carpeta>');process.exit(1)}
if(existsSync(join(d,'escenas.js'))){console.log('Ya hay un corto en '+d+'. Usa otra carpeta.');process.exit(1)}
mkdirSync(d,{recursive:true});cpSync(join(S,'plantilla'),d,{recursive:true});cpSync(join(S,'motor'),join(d,'motor'),{recursive:true});cpSync(join(S,'fuentes'),join(d,'fuentes'),{recursive:true});mkdirSync(join(d,'voz'),{recursive:true});
console.log('Listo: '+d);
