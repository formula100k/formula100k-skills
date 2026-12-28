// Motor de tinta: trazo irregular, ojos, bocas, manos y brazos de los cabezones (títeres 2D)
const c=document.querySelector('canvas');let x=c.getContext('2d');
const TINTA='#17110f';
const h1=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const rui=(t,s=0)=>{const i=Math.floor(t),f=t-i,u=f*f*(3-2*f);return (h1(i+s*57.3)*(1-u)+h1(i+1+s*57.3)*u)*2-1};
let SEM=1;const sem=()=>SEM++;
// "x,y x,y! x,y"  (! = esquina)
const cacheP=new Map();
function parse(p){if(typeof p!=='string')return p;let r=cacheP.get(p);if(!r){r=p.trim().split(/\s+/).map(q=>{const e=q.endsWith('!');const[a,b]=q.replace('!','').split(',').map(Number);return{x:a,y:b,e}});cacheP.set(p,r)}return r}
function muestrea(p,cerr,paso=2){
  const P=parse(p),n=P.length,o=[];const N=cerr?n:n-1;
  for(let i=0;i<N;i++){const b=P[i],d=P[(i+1)%n];
    const a=b.e?b:(cerr?P[(i-1+n)%n]:(P[i-1]||b)),e=d.e?d:(cerr?P[(i+2)%n]:(P[i+2]||d));
    const L=Math.hypot(d.x-b.x,d.y-b.y),k=Math.max(2,Math.ceil(L/paso));
    const m1x=(d.x-a.x)*.5,m1y=(d.y-a.y)*.5,m2x=(e.x-b.x)*.5,m2y=(e.y-b.y)*.5;
    // tangentes acotadas al largo del tramo: evita bucles
    const lim=(mx,my)=>{const l=Math.hypot(mx,my)||1,q=Math.min(1,1.15*L/l);return[mx*q,my*q]};
    const[ax,ay]=lim(m1x,m1y),[bx,by]=lim(m2x,m2y);
    for(let j=0;j<k;j++){const t=j/k,t2=t*t,t3=t2*t;
      const A=2*t3-3*t2+1,B=t3-2*t2+t,C=-2*t3+3*t2,D=t3-t2;
      o.push([A*b.x+B*ax+C*d.x+D*bx,A*b.y+B*ay+C*d.y+D*by])}}
  if(!cerr)o.push([P[n-1].x,P[n-1].y]);return o}
function tinta(q,{w=6,col=TINTA,cerr=false,afina=true,s=1,tosco=1}={}){
  const n=q.length;x.fillStyle=col;x.beginPath();let L=0;
  for(let i=0;i<n;i++){const a=q[i],b=q[(i+1)%n];if(!cerr&&i==n-1)break;
    const d=Math.hypot(b[0]-a[0],b[1]-a[1]);if(d>60&&!cerr)continue;const m=Math.max(1,Math.ceil(d/1.1));
    for(let j=0;j<m;j++){const u=j/m;L+=d/m;
      let k=1+(tosco===0?.03:.26)*rui(L/34,s)+.13*tosco*rui(L/4.5,s+9);
      if(!cerr&&afina){const g=(i+u)/(n-1);k*=Math.min(1,.28+Math.min(g,1-g)*5)}
      const ox=.9*rui(L/22,s+3),oy=.9*rui(L/22,s+5),r=Math.max(.6,w/2*k);
      const px=a[0]+(b[0]-a[0])*u+ox,py=a[1]+(b[1]-a[1])*u+oy;x.moveTo(px+r,py);x.arc(px,py,r,0,7)}}
  x.fill()}
function rell(q,f){x.fillStyle=f;x.beginPath();q.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fill()}
function forma(p,f,w=6.5,o={}){const s=o.s??sem(),q=muestrea(p,true);if(f)rell(q,f);if(o.dentro){x.save();x.beginPath();q.forEach((a,i)=>i?x.lineTo(...a):x.moveTo(...a));x.closePath();x.clip();o.dentro();x.restore()}if(w)tinta(q,{w,cerr:true,s,col:o.col});return q}
function linea(p,w=4.5,o={}){tinta(muestrea(p,false),{w,s:o.s??sem(),col:o.col,afina:o.afina??true,tosco:o.tosco})}
const elip=(cx,cy,rx,ry,g=0)=>{const a=[];for(let i=0;i<14;i++){const t=i/14*Math.PI*2,X=Math.cos(t)*rx,Y=Math.sin(t)*ry;a.push({x:cx+X*Math.cos(g)-Y*Math.sin(g),y:cy+X*Math.sin(g)+Y*Math.cos(g)})}return a};
// tubo de ancho variable: brazos y piernas
function tubo(p,a,b,f,o={}){const q=muestrea(p,false,4),n=q.length,I=[],D=[];
  for(let i=0;i<n;i++){const u=i/(n-1),A=q[Math.max(0,i-1)],B=q[Math.min(n-1,i+1)],l=Math.hypot(B[0]-A[0],B[1]-A[1])||1,nx=-(B[1]-A[1])/l,ny=(B[0]-A[0])/l,r=(a+(b-a)*u)/2;
    I.push([q[i][0]+nx*r,q[i][1]+ny*r]);D.unshift([q[i][0]-nx*r,q[i][1]-ny*r])}
  const t=[...I,...D];rell(t,f);if(o.dentro){x.save();x.beginPath();t.forEach((z,i)=>i?x.lineTo(...z):x.moveTo(...z));x.clip();o.dentro(q);x.restore()}
  const s=o.s??sem();tinta(I,{w:o.w??6.5,s,afina:false});tinta(D,{w:o.w??6.5,s:s+1,afina:false});
  if(o.punio)tinta([I[n-1],D[0]],{w:o.w??6.5,s:s+2,afina:false})}
function mano(px,py,ang,tipo,piel,esp=1){x.save();x.translate(px,py);x.rotate(ang);x.scale(.92,.92*esp);
  if(tipo=='abierta'){forma('-9,-10 3,-15 5,-31 14,-33 17,-17 27,-20 40,-21 45,-14 35,-8! 47,-8 53,-1 43,4! 49,7 50,14 39,15! 40,21 32,24 18,20 -9,12',piel,6)}
  else if(tipo=='dedo'){forma('-9,-11 6,-17 22,-13 46,-15 52,-8 45,-2 27,0! 32,7 26,13! 25,20 12,20 -9,12',piel,6);linea('10,-2 17,2 26,0',4)}
  else if(tipo=='arriba'){forma('-9,-11 2,-16 2,-33 11,-37 17,-29 16,-14 28,-12 32,-4! 34,4 28,8! 28,17 12,19 -9,12',piel,6);linea('19,-3 29,-3',3.5);linea('18,7 27,7',3.5)}
  else {forma('-9,-11 6,-17 22,-15 30,-6 30,8 20,17 4,17 -9,11',piel,6);linea('18,-5 28,-4',3.5);linea('18,4 28,5',3.5)}
  x.restore()}
function brazo(h,cd,m,{tela,piel,a=30,b=23,manga=1,mano:mt='puño',ang,esp=1,extra}){ // hombro codo mano
  const p=[{x:h[0]*.86,y:h[1]+5},{x:cd[0],y:cd[1]},{x:m[0],y:m[1]}];
  const an=ang??Math.atan2(m[1]-cd[1],m[0]-cd[0]);
  if(manga<1){tubo(p,b+1,b-4,piel,{});mano(m[0],m[1],an,mt,piel,esp);
    const q=muestrea(p,false,4).slice(0,Math.round(muestrea(p,false,4).length*manga)).map(z=>({x:z[0],y:z[1]}));
    tubo([q[0],q[Math.floor(q.length/2)],q[q.length-1]],a,a+3,tela,{punio:true})}
  else{mano(m[0],m[1],an,mt,piel,esp);tubo(p,a,b,tela,{punio:true,dentro:extra})}}
function ojo(cx,cy,rx,ry,{mx=0,my=0,lid=0,inc=0,iris='#5a2f1c',piel,pest=0,dir=1,bajo=0,r=13.5,cerr=false}){
  if(cerr){linea([{x:cx-rx,y:cy+2},{x:cx,y:cy+ry*.34},{x:cx+rx,y:cy+2}],pest?8:6);if(pest)linea([{x:cx+dir*rx*.8,y:cy+4},{x:cx+dir*(rx+13),y:cy-5}],7);return}
  const s=sem();forma(elip(cx,cy,rx,ry),'#fffdf6',0);
  x.save();x.beginPath();x.ellipse(cx,cy,rx,ry,0,0,7);x.clip();
  const ix=cx+mx*(rx-r*.75),iy=cy+my*(ry-r*.75);
  x.fillStyle=iris;x.beginPath();x.ellipse(ix,iy,r,r*1.08,0,0,7);x.fill();
  x.fillStyle=TINTA;x.beginPath();x.arc(ix+mx*2,iy,r*.55,0,7);x.fill();
  x.fillStyle='#fff';x.beginPath();x.arc(ix-r*.35,iy-r*.42,r*.27,0,7);x.fill();
  const pl=(y0,arr)=>{x.fillStyle=piel;x.beginPath();x.moveTo(cx-60,arr?cy-80:cy+80);x.lineTo(cx-60,y0-inc*40);x.lineTo(cx+60,y0+inc*40);x.lineTo(cx+60,arr?cy-80:cy+80);x.fill();
    tinta([[cx-60,y0-inc*40],[cx-20,y0-inc*13],[cx+20,y0+inc*13],[cx+60,y0+inc*40]].flatMap((p,i,a)=>i<3?[p,[(p[0]+a[i+1][0])/2,(p[1]+a[i+1][1])/2]]:[p]),{w:arr&&pest?8:5,s:s+4,afina:false})};
  if(lid>0)pl(cy-ry+ry*2*lid,true);if(bajo>0)pl(cy+ry-ry*2*bajo,false);
  x.restore();tinta(muestrea(elip(cx,cy,rx,ry),true),{w:4.6,cerr:true,s});
  if(pest){const L=Math.max(0,lid-.05);linea([{x:cx-dir*rx*.95,y:cy-ry*.28+L*8},{x:cx-dir*rx*.35,y:cy-ry*.97+L*6},{x:cx+dir*rx*.5,y:cy-ry*.86+L*6},{x:cx+dir*rx*1.0,y:cy-ry*.2},{x:cx+dir*(rx+14),y:cy-ry*.62}],9)}}
const DIENTE='#fffaf0',LENGUA='#d1505a';
function boca(t,cx,cy,labio){ // formas de boca; labio = color o null
  x.save();x.translate(cx,cy);
  const ab=(p,di,le)=>{const s=sem();if(labio){const q=muestrea(p,true);tinta(q,{w:19,cerr:true,s:s+1});tinta(q,{w:10,cerr:true,s:s+1,col:labio,tosco:.4})}
    forma(p,'#2a0f12',labio?3:6,{s,dentro:()=>{if(le){x.fillStyle=LENGUA;x.beginPath();x.ellipse(...le,0,0,7);x.fill()}if(di){x.fillStyle=DIENTE;x.beginPath();x.rect(...di);x.fill();tinta([[di[0],di[1]+di[3]],[di[0]+di[2],di[1]+di[3]]],{w:3,afina:false,s})}}})};
  if(t=='A')ab('-27,-10 -4,-13 25,-14 23,8 6,25 -14,20',[-40,-30,80,22],[4,24,20,11]);
  else if(t=='E')ab('-28,-7 0,-8 27,-11 21,6 2,11 -19,7',[-40,-24,80,20],null);
  else if(t=='O')ab('-10,-13 4,-16 14,-4 10,12 -3,15 -13,4',null,[0,17,12,8]);
  else if(t=='U')ab('-6,-6 3,-8 8,0 3,7 -6,5',null,null);
  else if(t=='GRITO')ab('-24,-18 2,-24 26,-18 28,14 14,44 -10,44 -25,18',[-40,-40,80,28],[2,44,22,14]);
  else if(t=='RISA')ab('-36,-16! -5,-8 34,-20! 28,8 6,25 -20,16',[-45,-34,90,31],[4,24,18,9]);
  else if(labio){ // cerradas con labios
    const y=t=='sonrisa'?-5:t=='mueca'?4:0;const p=`-25,${y} -9,-10 0,-6 9,-11 26,${y-3} 12,11 -8,12`;forma(p,labio,5);linea(`-27,${y} -8,${1-y*.3} 8,${1-y*.3} 29,${y-4}`,4.5)}
  else if(t=='sonrisa')linea('-27,-7 -10,4 10,3 29,-11',6.5);
  else if(t=='mueca')linea('-20,5 -4,-3 12,-1 22,5',6.5);
  else if(t=='mastica'){linea('-17,2 -6,-4 5,3 17,-2',6.5)}
  else linea('-14,0 0,2 15,-1',6.5);
  x.restore()}
