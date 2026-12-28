// node render.mjs <corto> hoja [salida.jpg] [t1,t2,…|cada:1.5]   ·   node render.mjs <corto> video
import {spawn,execFileSync} from 'node:child_process';import {writeFileSync,mkdtempSync,rmSync} from 'node:fs';import {resolve,join} from 'node:path';import {tmpdir,cpus,totalmem} from 'node:os';import {pathToFileURL} from 'node:url';
let chromium;try{({chromium}=await import('playwright-core'))}catch{console.log('Falta instalar una vez: npm install (dentro de la carpeta de la skill)');process.exit(1)}
const [dir,modo,a1,a2]=process.argv.slice(2);if(!dir||!['hoja','video'].includes(modo)){console.log('Uso: node render.mjs <corto> hoja|video');process.exit(1)}
process.chdir(resolve(dir));const args=['--allow-file-access-from-files'];let nav;
for(const canal of ['chrome','msedge'])try{nav=await chromium.launch({channel:canal,args});break}catch{}
if(!nav){console.log('Necesitas Google Chrome (o Edge) instalado.');process.exit(1)}
const err=new Set(),d=mkdtempSync(join(tmpdir(),'cab-')),t0=Date.now();
try{
const abre=async()=>{const p=await nav.newPage();p.on('pageerror',e=>err.add(e.message));await p.goto(pathToFileURL(resolve('pieza.html')).href+'?render');if(await p.evaluate(()=>typeof window.draw)!='function')throw new Error([...err][0]||'escenas.js no llegó a arranca()');await p.evaluate(()=>window.LISTO);return p};
const foto=(p,f,m)=>p.evaluate(([f,m])=>{try{draw(f)}catch(e){throw new Error('segundo '+(f/24).toFixed(1)+': '+e.message)}const c=document.querySelector('canvas');if(!m)return c.toDataURL('image/jpeg',.94).split(',')[1];const k=document.createElement('canvas');k.width=360;k.height=640;const g=k.getContext('2d');g.drawImage(c,0,0,360,640);g.fillStyle='#000';g.fillRect(0,0,84,28);g.fillStyle='#fff';g.font='700 20px monospace';g.fillText((f/24).toFixed(1),6,21);return k.toDataURL('image/jpeg',.9).split(',')[1]},[f,m]).then(b=>Buffer.from(b,'base64'));
const N=Math.max(2,Math.min(modo=='hoja'?4:10,Math.floor(cpus().length*.7),Math.floor(totalmem()/2**30/1.6)));
const uno=await abre(),D=await uno.evaluate(()=>DATOS),G=D.frames;writeFileSync('datos.json',JSON.stringify(D));
const P=[uno,...await Promise.all(Array.from({length:N-1},abre))];
if(modo=='hoja'){const sal=a1||'hoja.jpg',q=a2||'cada:1.5';let L=[];if(q.startsWith('cada')){for(let t=.3;t<G/24;t+=+q.split(':')[1]||1.5)L.push(t)}else L=q.split(',').map(Number);
  // máximo 24 por hoja: más no se alcanza a leer
  const H=[];for(let i=0;i<L.length;i+=24)H.push(L.slice(i,i+24));
  for(const[h,T]of H.entries()){let i=0;await Promise.all(P.map(async p=>{while(i<T.length){const k=i++;writeFileSync(join(d,`h${h}_${String(k).padStart(3,'0')}.jpg`),await foto(p,Math.min(G-1,Math.round(T[k]*24)),1))}}));
    const c=Math.min(6,T.length),s=H.length>1?sal.replace(/(\.\w+)$/,`_${h+1}$1`):sal;execFileSync('ffmpeg',['-y','-v','error','-i',join(d,`h${h}_%03d.jpg`),'-vf',`tile=${c}x${Math.ceil(T.length/c)}`,'-frames:v','1','-update','1',s]);console.log(s)}}
else{const n=Math.ceil(G/N);await Promise.all(P.map(async(p,i)=>{if(i*n>=G)return;const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-color_range','tv','-c:v','libx264','-crf','18','-threads','2',join(d,`s${String(i).padStart(2,'0')}.mp4`)],{stdio:['pipe','inherit','inherit']});
    for(let f=i*n;f<Math.min(G,(i+1)*n);f++)if(!ff.stdin.write(await foto(p,f)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();await new Promise((r,x)=>ff.on('close',c=>c?x(new Error('ffmpeg falló')):r()))}));
  writeFileSync(join(d,'l.txt'),P.map((_,i)=>i*n<G?`file 's${String(i).padStart(2,'0')}.mp4'`:'').filter(Boolean).join('\n'));execFileSync('ffmpeg',['-y','-v','error','-f','concat','-i',join(d,'l.txt'),'-c','copy','mudo.mp4'])}
for(const a of await uno.evaluate(()=>AVISOS))console.log('⚠️',a);
console.log(modo,G,'cuadros',((Date.now()-t0)/1000).toFixed(0)+' s');
}catch(e){err.add(e.message.split('\n')[0])}
rmSync(d,{recursive:true,force:true});await nav.close();if(err.size){console.log('ERRORES',[...err].slice(0,5));process.exit(1)}
