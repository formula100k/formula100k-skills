// ANATOMIA: estilizada — caricatura de línea plana, dibujada como dibujo animado
const c=document.querySelector('canvas');let x=c.getContext('2d');const W=c.width,H=c.height;
const h1=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const rui=(t,s=0)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return(h1(i+s*57.3)*(1-u)+h1(i+1+s*57.3)*u)*2-1};
let SEM=1;const sem=()=>SEM++;
const P=p=>typeof p!=='string'?p:p.trim().split(/\s+/).map(q=>{const e=q.endsWith('!');const[a,b]=q.replace('!','').split(',').map(Number);return{x:a,y:b,e}});
const mezcla=(a,b,k)=>{a=P(a);b=P(b);return a.map((q,i)=>({x:q.x+(b[i].x-q.x)*k,y:q.y+(b[i].y-q.y)*k,e:q.e}))};
// tension <.5 = más anguloso (mano que traza de a tramos)
function curva(p,cerr,ten=.5){p=P(p);const n=p.length,o=[],N=cerr?n:n-1;for(let i=0;i<N;i++){const b=p[i],d=p[(i+1)%n],a=b.e?b:(cerr?p[(i-1+n)%n]:p[i-1]||b),e=d.e?d:(cerr?p[(i+2)%n]:p[i+2]||d),L=Math.hypot(d.x-b.x,d.y-b.y),k=Math.max(2,Math.ceil(L/3));
  const lim=(mx,my)=>{const l=Math.hypot(mx,my)||1,q=Math.min(1,1.1*L/l);return[mx*q,my*q]},[ax,ay]=lim((d.x-a.x)*ten,(d.y-a.y)*ten),[bx,by]=lim((e.x-b.x)*ten,(e.y-b.y)*ten);
  for(let j=0;j<k;j++){const t=j/k,t2=t*t,t3=t2*t,A=2*t3-3*t2+1,B=t3-2*t2+t,C=3*t2-2*t3,D=t3-t2;o.push([A*b.x+B*ax+C*d.x+D*bx,A*b.y+B*ay+C*d.y+D*by])}}
  if(!cerr)o.push([p[n-1].x,p[n-1].y]);return o}
const ruta=q=>{x.beginPath();q.forEach((a,i)=>i?x.lineTo(a[0],a[1]):x.moveTo(a[0],a[1]))};
// deforma el relleno igual que la línea, así el borde no sale perfecto
function tiembla(q,s,am){let L=0;return q.map((a,i)=>{if(i)L+=Math.hypot(a[0]-q[i-1][0],a[1]-q[i-1][1]);return[a[0]+am*(rui(L/70,s+3)+.45*rui(L/17,s+7)),a[1]+am*(rui(L/70,s+5)+.45*rui(L/17,s+8))]})}
// pluma: presión que sube y baja, puntas afinadas, cortes
function pluma(q,{w=4.5,col='#35211f',s=0,am=1.8,afina=1,cortes=0,var:va=.42}={}){let L=0,T=0;for(let i=1;i<q.length;i++)T+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);q=tiembla(q,s,am);
  x.fillStyle=col;x.beginPath();for(let i=1;i<q.length;i++){const a=q[i-1],b=q[i],d=Math.hypot(b[0]-a[0],b[1]-a[1]),m=Math.max(1,Math.ceil(d/.9));
    for(let j=0;j<m;j++){const u=j/m;L+=d/m;if(cortes&&rui(L/46,s+31)>1-cortes)continue;let k=1+va*rui(L/85,s)+va*.4*rui(L/11,s+9);if(afina){const g=Math.min(L,T-L);k*=Math.min(1,.22+g/Math.min(60,T*.3))}
      const r=Math.max(.55,w/2*k),X=a[0]+(b[0]-a[0])*u,Y=a[1]+(b[1]-a[1])*u;x.moveTo(X+r,Y);x.arc(X,Y,r,0,7)}}x.fill()}
function forma(p,f,o={}){const s=o.s??sem(),q=curva(p,true,o.ten);if(f){ruta(tiembla(q,s,o.am??1.8));x.closePath();x.fillStyle=f;x.fill();if(o.dentro){x.save();x.clip();o.dentro();x.restore()}}if(o.w!==0)pluma([...q,q[0],q[1]],{w:o.w??4.5,col:o.col,s,am:o.am,afina:0,cortes:o.cortes,var:o.var})}
const linea=(p,o={})=>pluma(curva(p,false,o.ten),{s:sem(),...o});
const elip=(cx,cy,rx,ry,g=0,n=10)=>Array.from({length:n},(_,i)=>{const t=i/n*6.2832,X=Math.cos(t)*rx,Y=Math.sin(t)*ry;return{x:cx+X*Math.cos(g)-Y*Math.sin(g),y:cy+X*Math.sin(g)+Y*Math.cos(g)}});
// ---- pinceles y papel hechos por código: máscara alfa que se tiñe
const carga=u=>new Promise((r,e)=>{const i=new Image;i.onload=()=>r(i);i.onerror=()=>e(new Error(u));i.src=u});
const tela=(w,h)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k};
function mascara(im,sx,sy,sw,sh){const k=tela(sw,sh),g=k.getContext('2d',{willReadFrequently:true});g.drawImage(im,sx,sy,sw,sh,0,0,sw,sh);const d=g.getImageData(0,0,sw,sh);for(let i=0;i<d.data.length;i+=4){const l=(d.data[i]+d.data[i+1]+d.data[i+2])/765;d.data[i+3]*=1-l;d.data[i]=d.data[i+1]=d.data[i+2]=0}g.putImageData(d,0,0);return k}
const TR={};
function pinceles(){for(const[n,den,cor]of[['seco',.62,.5],['gordo',.95,.22],['pluma',.85,.75]]){TR[n]=[];for(let k=0;k<13;k++){const w=544,h=70,t=tela(w,h),g=t.getContext('2d'),d=g.createImageData(w,h),s=k*31+n.length*7;
  for(let j=0;j<h;j++){const v=j/h*2-1,cerda=h1(j*1.7+s),a0=.03+.08*h1(j*3.1+s),a1=1-.03-cor*.35*h1(j*5.3+s);for(let i=0;i<w;i++){const u=i/w;let a=Math.min(1,Math.max(0,(u-a0)/.05))*Math.min(1,Math.max(0,(a1-u)/(.06+cor*.3)))*Math.min(1,(1-Math.abs(v))*(n==='pluma'?1.6:6));
    const seca=.5+.5*rui(u*26+j*.13,s+Math.floor(j/2));a*=seca+cerda*.5>1.15-den?1:.25*den;d.data[(j*w+i)*4+3]=255*a}}g.putImageData(d,0,0);const o=tela(w,h),q=o.getContext('2d');q.filter='blur(.8px)';q.drawImage(t,0,0);TR[n].push(o)}}
  const p=tela(1024,1024),g=p.getContext('2d'),d=g.createImageData(1024,1024);for(let i=0;i<1048576;i++){const v=236+19*h1(i*.731+3);d.data.set([v,v,v-3,255],i*4)}g.putImageData(d,0,0);const o=tela(1024,1024),q=o.getContext('2d');q.filter='blur(1.1px)';q.drawImage(p,0,0);TR.papel=o}
const tinte=new Map();function tenida(n,i,col){const k=n+i+col;if(!tinte.has(k)){const m=TR[n][i],t=tela(m.width,m.height),g=t.getContext('2d');g.drawImage(m,0,0);g.globalCompositeOperation='source-in';g.fillStyle=col;g.fillRect(0,0,t.width,t.height);tinte.set(k,t)}return tinte.get(k)}
function brocha(n,X,Y,L,G,ang,col,al,s){x.save();x.translate(X,Y);x.rotate(ang);x.globalAlpha=al;if(h1(s+4)>.5)x.scale(-1,1);x.drawImage(tenida(n,Math.floor(h1(s)*13),col),-L/2,-G/2,L,G);x.restore()}
function region(p,base,f,ten=0){ruta(tiembla(curva(p,true,ten),sem(),2.2));x.closePath();x.fillStyle=base;x.fill();if(f){x.save();x.clip();f();x.restore()}}
function papel(al=.5){x.save();x.globalCompositeOperation='multiply';x.globalAlpha=al;for(let i=0;i<W;i+=1024)for(let j=0;j<H;j+=1024)x.drawImage(TR.papel,i,j,1024,1024);x.restore()}
