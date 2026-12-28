// Banco de acciones. Un clip es una lista: {"hace":"camina","dura":4,"hasta":1}. Van una detrás de otra.
// camina · asoma · salta · saluda · celebra · mira · baila · espera
import {cl,sm,mix} from './util.js';
export const SALTO0=1.35,SALTO1=2.55; // lo que hay que saltar en los 3 lugares
const FRENTE=.05,LADO=.98,bump=(a,b,x)=>Math.sin(Math.PI*cl((x-a)/(b-a)));
export const nombres=['camina','asoma','salta','saluda','celebra','mira','baila','espera'];
const MINIMO={camina:1,asoma:1,salta:1.9,saluda:1.4,celebra:1.6,mira:1.4,baila:1.5,espera:.3};
export function prepara(clip,alto){
  let t=0,x=clip.empieza??-2.6,giro=clip.acciones[0]?.hace==='camina'?LADO:FRENTE,dir=1;const L=[],ev=[],avisos=[];
  for(const a of clip.acciones){
    if(!nombres.includes(a.hace))throw Error(`No conozco la acción «${a.hace}». Usa: ${nombres.join(', ')}`);
    const d=Math.max(a.dura??2,MINIMO[a.hace]);if((a.dura??2)<MINIMO[a.hace])avisos.push(`${a.hace} necesita al menos ${MINIMO[a.hace]} s`);
    const o={...a,t0:t,t1:t+d,d,x0:x,x1:x,g0:giro};
    if(a.hace==='camina'){o.x1=a.hasta??x+2.5;if(o.x1<x)dir=-1;else dir=1;if((x<SALTO0&&o.x1>SALTO0)||(x>SALTO1&&o.x1<SALTO1))avisos.push(`camina cruza el obstáculo (${SALTO0} a ${SALTO1}): ahí va un salta`);
      o.pasos=Math.max(2,Math.round(Math.abs(o.x1-x)/.29));if(Math.abs(o.x1-x)/d>1.5)avisos.push('camina va muy rápido: dale más segundos');giro=dir*LADO;}
    if(a.hace==='salta'){const cerca=x>SALTO0-1&&x<SALTO0&&dir>0;o.x1=a.hasta??(cerca?SALTO1+.42:x);o.alto=a.alto??(Math.abs(o.x1-x)>.5?1.0:.55);o.sal=t+.86;o.cae=o.sal+.42+.22*o.alto;giro=Math.abs(o.x1-x)>.1?dir*LADO:giro;
      ev.push({que:'agacha',t:t+.1},{que:'salta',t:o.sal,x},{que:'cae',t:o.cae,x:o.x1})}
    if(['saluda','celebra','mira','baila'].includes(a.hace))giro=FRENTE;
    if(a.hace==='saluda')ev.push({que:'mano',t:t+.42});
    if(a.hace==='celebra'){o.n=Math.max(1,Math.floor((d-.4)/.62));for(let i=0;i<o.n;i++)ev.push({que:'salta',t:t+.42+i*.62,x,chico:1},{que:'cae',t:t+.80+i*.62,x,chico:1})}
    if(a.hace==='baila')for(let s=.526;s<d-.2;s+=.526)ev.push({que:'paso',t:t+s,x,baile:1});
    o.g1=giro;L.push(o);t+=d;x=o.x1}
  const T=t,av=(a,t)=>{const u=cl((t-a.t0)/a.d),r=.12,k=1/(1-r);return u<r?k*u*u/(2*r):u>1-r?1-k*(1-u)**2/(2*r):k*(u-r/2)};
  for(const a of L)if(a.hace==='camina')for(let k=1,t=a.t0;t<a.t1&&k<=a.pasos;t+=.002)if(av(a,t)*a.pasos>=k-.02){ev.push({que:'paso',t:+t.toFixed(3),x:mix(a.x0,a.x1,av(a,t))});k++}
  ev.sort((a,b)=>a.t-b.t);
  const parpadeos=[];for(let t=1.3,i=0;t<T;t+=1.9+1.1*Math.abs(Math.sin(++i*2.3)))parpadeos.push(t);
  function pose(t,suelo){
    t=cl(t,0,T-1e-4);const a=L.find(a=>t<a.t1)||L.at(-1),k=t-a.t0,f=a.t1-t,p={x:a.x0,y:0,z:0,giro:mix(a.g0,a.g1,sm(0,.42,k)),paso:0,amp:0,sq:1,pata:1,incl:0,lado:0,torso:0,bL:.22,bR:.22,vaL:.12,vaR:0,ojoX:0,ojoY:0,parp:1};
    const cambio=Math.abs(a.g1-a.g0)>.3?bump(.05,.40,k):0;p.sq-=.05*cambio;let aire=0,v=0;
    if(a.hace==='camina'){const u=av(a,t),F=u*a.pasos*Math.PI;v=cl((av(a,t+.02)-av(a,t-.02))/.04*a.d);p.x=mix(a.x0,a.x1,u);p.paso=F;p.amp=.60*v;p.y=.050*Math.abs(Math.sin(F))*v;p.sq*=1+.040*v*Math.cos(2*F);p.lado=.065*Math.sin(F)*v;p.incl=.09*v+.13*sm(a.d-.3,a.d,k)*0;p.vaL=.12+.30*Math.sin(F)*v;p.vaR=-.55*Math.sin(F)*v;p.bL+=.06*v;p.bR+=.10*v}
    if(a.hace==='asoma'){const w=sm(.05,.42,k)*sm(0,.30,f);p.incl+=.34*w+.02*Math.sin(k*5)*w;p.bL+=.30*w;p.bR+=.45*w;p.vaR-=.6*w;p.ojoY-=.55*w;p.sq*=1-.05*bump(0,.25,k)}
    if(a.hace==='salta'){const g=sm(.08,.46,k)*(t<a.sal?1:0);p.sq*=1-.25*g;p.pata=1-.50*g;p.incl+=.15*g;p.bL+=.15*g;p.vaL-=.35*g;p.vaR-=.85*g;p.bR+=.1*g;p.ojoY+=.3*g;
      if(t>=a.sal){const u=cl((t-a.sal)/(a.cae-a.sal)),s=Math.sin(Math.PI*u);p.x=mix(a.x0,a.x1,u);
        if(u<1){aire=1;p.y=a.alto*4*u*(1-u);p.sq=1+.18*Math.max(0,Math.cos(Math.PI*u))**.8*sm(0,.12,u)+.08*u*u;p.pata=1-.22*s;p.incl=mix(-.20,.18,u)*(a.x0===a.x1?.3:1);p.bL=.22+1.35*s;p.bR=.22+1.75*s;p.patasX=[-.75*s,.45*s]}
        else{const q=t-a.cae,e=Math.exp(-q*7.5);p.sq=1-.33*e*Math.cos(q*15)*sm(-.01,.045,q);p.pata=1-.48*Math.exp(-q*9)*Math.max(0,Math.cos(q*13));p.incl=.20*Math.exp(-q*5)*Math.cos(q*8);p.bL=.22+.5*e;p.bR=.22+.6*e;if(q<.2)p.parp=.15}}}
    if(a.hace==='saluda'){const w=sm(.18,.58,k)*sm(0,.32,f);p.sq*=1-.06*bump(.08,.34,k)+.05*bump(.3,.7,k);p.bR=mix(p.bR,2.55,w)+.34*Math.sin((k-.45)*11)*w;p.lado+=-.09*w+.02*Math.sin((k-.45)*11)*w;p.ojoY+=.12*w}
    if(a.hace==='celebra'){const w=sm(.1,.4,k)*sm(0,.25,f);p.bL=mix(p.bL,2.2,w);p.bR=mix(p.bR,2.5,w);for(let i=0;i<a.n;i++){const s=.42+i*.62,u=(k-s)/.38;p.sq*=1-.16*bump(s-.20,s,k)-.14*bump(s+.38,s+.56,k)+.09*bump(s,s+.25,k);if(u>0&&u<1){aire=1;p.y=.36*4*u*(1-u)}}p.lado+=.06*Math.sin(k*10)*w}
    if(a.hace==='mira'){const u=k/a.d,w=sm(.10,.24,u)-2*sm(.46,.60,u)+sm(.84,.97,u);p.torso=-.42*w;p.ojoX=-.75*w;p.lado+=.03*w}
    if(a.hace==='baila'){const w=sm(0,.35,k)*sm(0,.35,f),b=k*Math.PI*2*.95;p.lado+=.17*Math.sin(b)*w;p.sq*=1-.07*Math.abs(Math.cos(b))*w;p.bL+=(.75+.5*Math.sin(b))*w;p.bR+=(.75-.5*Math.sin(b))*w;p.torso=.22*Math.sin(b)*w;const l=Math.sin(b);p.y=.085*Math.abs(l)*w;p.patasX=[l>0?-.55*l*w:0,l<0?.55*l*w:0];p.giro+=.38*Math.sin(b/2)*w;p.bR+=.7*Math.max(0,l)*w;p.bL+=.7*Math.max(0,-l)*w}
    // al frenar, el cuerpo se pasa un poco y vuelve
    const ant=L[L.indexOf(a)-1];if(ant?.hace==='camina')p.incl+=.13*Math.exp(-k*7)*Math.cos(k*13)*sm(0,.05,k);
    const silencio=a.hace==='salta'&&t<a.sal?1:0;p.sq*=1+Math.sin(t*2.6)*.010*(1-v)*(1-silencio);
    if(!aire)for(const c of parpadeos)if(t>c&&t<c+.17)p.parp=Math.min(p.parp,Math.max(.08,Math.abs((t-c)/.085-1)));
    p.y+=aire&&a.x0!==a.x1?mix(suelo(a.x0),suelo(a.x1),cl((t-a.sal)/(a.cae-a.sal))):suelo(p.x);p.accion=a.hace;p.aire=aire;return p}
  return{T,L,ev,avisos,pose};
}
