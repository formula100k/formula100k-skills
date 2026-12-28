// Sonidos hechos con código (nada que descargar): ambiente del lugar, pisadas, salto y caída. Todos graves.
// Justo antes de saltar el ambiente se calla: ese silencio es lo que hace sentir el salto.
import fs from 'fs';
const F=48000;
export function haceSonido(d,salida){
  const N=Math.ceil(d.T*F),o=new Float32Array(N),amb=new Float32Array(N);let s=7;const r=()=>{s=Math.imul(s^s>>>15,1|s)+0x6D2B79F5|0;return((s^s>>>14)>>>0)/2147483648-1};
  const v={pasos:1,ambiente:1,...d.sonido},son=(t,dur,f)=>{const i0=Math.round(t*F),n=Math.round(dur*F);for(let i=0;i<n;i++)if(i0+i>=0&&i0+i<N)o[i0+i]+=f(i/F,i/n)};
  const ruido=(corte)=>{let y=0,z=0;const a=1-Math.exp(-2*Math.PI*corte/F);return(k=1)=>{y+=a*k*(r()-y);z+=a*k*(y-z);return z}};
  const golpe=(t,f,fz,dur,c)=>{const q=ruido(c);let fa=0;son(t,dur,(x,u)=>{fa+=2*Math.PI*f*(1+1.4*Math.exp(-x*38))/F;return fz*Math.min(1,x*400)*(Math.sin(fa)*Math.exp(-x*20)+5*q()*Math.exp(-x*32))})};
  const aire=(t,dur,fz,c0,c1)=>{let y=0,z=0,w=0;son(t,dur,(x,u)=>{const a=1-Math.exp(-2*Math.PI*(c0+(c1-c0)*Math.sin(Math.PI*u))/F);y+=a*(r()-y);z+=a*(y-z);w+=.006*(z-w);return fz*4*(z-w)*Math.sin(Math.PI*u)**1.5})};
  const suelo={naturaleza:[92,900],cuarto:[118,620],calle:[104,1100]}[d.lugar]||[100,800];let n=0;
  for(const e of d.ev){const c=e.chico?.5:1;
    if(e.que==='paso'){n++;golpe(e.t,suelo[0]*(n%2?1:.92),(e.baile?.42:.24)*v.pasos,.16,suelo[1])}
    if(e.que==='agacha')aire(e.t,.32,.05,250,500);if(e.que==='salta')aire(e.t-.03,.45,.26*c,300,1300);
    if(e.que==='cae'){golpe(e.t,62,.75*c,.42,700);golpe(e.t+.012,96,.32*c,.25,1200)}if(e.que==='mano'){aire(e.t-.2,.28,.12,300,900);aire(e.t+.12,.25,.07,300,800)}}
  const q1=ruido({naturaleza:420,cuarto:160,calle:300}[d.lugar]||300),q2=ruido(1400),nv={naturaleza:1.1,cuarto:.75,calle:.9}[d.lugar]||1,sal=d.ev.filter(e=>e.que==='agacha').map(e=>[e.t,d.ev.find(k=>k.que==='cae'&&k.t>e.t).t]);
  for(let i=0;i<N;i++){const t=i/F;let k=1;for(const [a,b] of sal)k*=t<a-.1?1:t<a+.3?1-(t-a+.1)/.4*.97:t<b?.03:Math.min(1,.03+(t-b)*1.6);
    const ola=.65+.35*Math.sin(t*.9)*Math.sin(t*.37+1);amb[i]=v.ambiente*k*nv*(q1()*ola*.55+(d.lugar==='naturaleza'?q2()*.06*(.5+.5*Math.sin(t*.6)):0))*Math.min(1,t*3,(d.T-t)*4)}
  // filtro final: nada agudo
  const al=1-Math.exp(-2*Math.PI*1500/F),y=[0,0,0,0];let pico=0;for(let i=0;i<N;i++){let x=Math.tanh(o[i]+amb[i]);for(let j=0;j<4;j++)x=y[j]+=al*(x-y[j]);o[i]=x;pico=Math.max(pico,Math.abs(o[i]))}const g=Math.min(1.7,.9/(pico||1)); // mismo volumen en todos los clips
  const b=Buffer.alloc(44+N*2);b.write('RIFF',0);b.writeUInt32LE(36+N*2,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(F,24);b.writeUInt32LE(F*2,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(N*2,40);for(let i=0;i<N;i++)b.writeInt16LE(Math.round(o[i]*g*32767),44+i*2);fs.writeFileSync(salida,b);
}
