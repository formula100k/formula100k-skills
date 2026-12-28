// Motor de escenas: tiempos por palabra, fondos, cámara, actuación, sonido, título y subtítulos.
const V=window.VOZ,FPS=24;window.FPS=FPS;const FIN=V[V.length-1].t0+V[V.length-1].d+(window.COLA??1.2);window.FRAMES=Math.round(FIN*FPS);
window.AVISOS=[];window.LISTO=Promise.all([document.fonts.load('90px Tit'),document.fonts.load('60px Sub'),...(window.IMAGENES||[])]);
const F=t=>Math.round(t*FPS);
const nm=s=>s.toLowerCase().normalize('NFC').replace(/[^\p{L}\p{N}]/gu,'');
// con tildes, porque «tu» y «tú» son palabras distintas
// at(2,'abuela') = segundo en que se dice «abuela» en la frase 2 · tercer dato = cuál repetición (0 = primera)
const at=(i,w,n=0)=>{const p=V[i].pal.filter(q=>nm(q[2])==nm(w));if(!p[n])throw new Error(`la frase ${i} no dice «${w}»`+(n?` ${n+1} veces`:'' ));return p[n][0]};
const ini=i=>V[i].t0,fin=i=>V[i].t0+V[i].d;
function letra(t,X,Y,tam,col,o={}){x.save();x.translate(X,Y);x.rotate(o.g||0);x.font=`${tam}px ${o.f||'Tit'}`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';if(o.borde){x.strokeStyle=o.borde;x.lineWidth=o.bw||14;x.strokeText(t,0,0)}x.fillStyle=col;x.fillText(t,0,0);x.restore()}
// ---- papel y fondos
const PAPEL=(()=>{const k=document.createElement('canvas');k.width=1080;k.height=1920;const g=k.getContext('2d'),im=g.createImageData(1080,1920),d=im.data;
  const v2=(X,Y,s)=>{const i=Math.floor(X),j=Math.floor(Y),a=X-i,b=Y-j,u=a*a*(3-2*a),w=b*b*(3-2*b),f=(p,q)=>h1(p*1.7+q*311.3+s);return(f(i,j)*(1-u)+f(i+1,j)*u)*(1-w)+(f(i,j+1)*(1-u)+f(i+1,j+1)*u)*w};
  const al=new Float32Array(1080*1920);for(let Y=0;Y<1920;Y++)for(let X=0;X<1080;X++)al[Y*1080+X]=v2(X/70+Y/160,Y/210,1)*9+v2(X/13,Y/15,2)*2.4+v2(X/4.5,Y/4.5,3)*1.2;
  for(let Y=0;Y<1920;Y++)for(let X=0;X<1080;X++){const i=Y*1080+X,e=(X&&Y?al[i]-al[i-1081]:0)*11+(h1(i*.37)-.5)*7,c=Math.max(205,Math.min(255,247+e));d[i*4]=c;d[i*4+1]=c-1;d[i*4+2]=c-3;d[i*4+3]=255}g.putImageData(im,0,0);return k})();
const plu=(p,w,col,o={})=>tinta(muestrea(p,o.cerr),{w,col,cerr:o.cerr,s:o.s??sem(),afina:false,tosco:.8});
const relleno=(p,f)=>rell(muestrea(p,true),f);
const BL=260,fondos={};
function fondo(n){if(!fondos[n]){const k=document.createElement('canvas'),q=1.25;k.width=(1080+2*BL)*q;k.height=(1920+2*BL)*q;const v=x;x=k.getContext('2d');x.scale(q,q);x.translate(BL,BL);SEM=9000;FONDO[n]();x=v;fondos[n]=k}x.drawImage(fondos[n],-BL,-BL,1080+2*BL,1920+2*BL)}
const lleno=c=>{x.fillStyle=c;x.fillRect(-BL,-BL,1080+2*BL,1920+2*BL)};
const FONDO={
 espacio(){lleno('#2f2759');const L='#55488f';for(let i=0;i<150;i++){const a=-BL+h1(i*3.1)*(1080+2*BL),b=-BL+h1(i*7.7)*(1920+2*BL),r=1.6+h1(i)*3.6;x.fillStyle=i%4?'#8d80c9':'#fff1c9';x.beginPath();x.arc(a,b,r,0,7);x.fill()}
  for(let i=0;i<9;i++){const a=h1(i*9.3)*1080,b=h1(i*4.4)*1900,r=12+h1(i)*10;plu(`${a-r},${b} ${a+r},${b}`,5,'#fff1c9');plu(`${a},${b-r} ${a},${b+r}`,5,'#fff1c9')}
  relleno(elip(930,560,120,120),'#463a80');plu(elip(930,560,120,120),10,L,{cerr:1});plu('760,620 860,630 1010,560 1100,480',12,L);relleno(elip(120,1610,210,210),'#3c3170');plu(elip(120,1610,210,210),11,L,{cerr:1});plu(elip(70,1560,40,34),9,L,{cerr:1});plu(elip(190,1640,28,22),9,L,{cerr:1});plu('-80,420 60,380 210,400 330,360',10,L);plu('700,1700 860,1660 1020,1690 1180,1650',10,L)},
 cueva(){lleno('#c98a5a');const L='#93562f';relleno(`-${BL},-${BL}! 1340,-${BL}! 1340,1500! 1130,1290 1090,900 1010,560 860,330 560,240 250,320 90,560 20,900 -40,1300 -${BL},1500!`,'#8a4d2c');plu('1130,1290 1090,900 1010,560 860,330 560,240 250,320 90,560 20,900 -40,1300',13,'#5f311b');
  relleno(`-${BL},1330! 200,1300 600,1312 1340,1296! 1340,2200! -${BL},2200!`,'#a9683e');plu('-260,1330 200,1300 600,1312 1340,1296',12,L);[[180,560,240,700],[840,470,900,600],[420,360,520,345],[960,900,930,1010],[90,960,130,1080]].forEach(a=>plu(`${a[0]},${a[1]} ${(a[0]+a[2])/2+8},${(a[1]+a[3])/2} ${a[2]},${a[3]}`,9,'#b37548'));
  [[300,-20],[520,40],[760,-10]].forEach(([a,b])=>{relleno(`${a-46},${b+80}! ${a},${b+250}! ${a+46},${b+80}!`,'#8a4d2c');plu(`${a-46},${b+90} ${a},${b+250} ${a+46},${b+90}`,10,'#5f311b')});[[90,1500,30,1600],[700,1580,760,1680],[980,1480,1050,1560]].forEach(a=>plu(`${a[0]},${a[1]} ${a[2]},${a[3]}`,10,L))},
 pared(){lleno('#d29a68');for(let i=0;i<26;i++){const a=-BL+h1(i*5.3)*1600,b=-BL+h1(i*2.9)*2400;relleno(elip(a,b,60+h1(i)*130,40+h1(i+2)*80,h1(i)*3),i%2?'#cb9060':'#d9a475')}for(let i=0;i<16;i++){const a=h1(i*3.7)*1080,b=h1(i*8.1)*1900;plu(`${a},${b} ${a+40*h1(i)},${b+60} ${a+10},${b+130}`,7,'#a96f42')}},
 noche(){lleno('#22335a');for(let i=0;i<110;i++){x.fillStyle=i%5?'#7f93c4':'#ffe9b8';x.beginPath();x.arc(-BL+h1(i*3.3)*1600,-BL+h1(i*6.1)*1300,1.5+h1(i)*3.4,0,7);x.fill()}const L='#3a4f82';relleno(elip(850,420,100,100),'#f3e6bf');relleno(elip(810,396,92,92),'#22335a');
  relleno(`-${BL},1130! 60,950 250,860 420,1000 640,880 860,1010 1010,930 1340,1100! 1340,1400! -${BL},1400!`,'#1b2949');plu('-260,1130 60,950 250,860 420,1000 640,880 860,1010 1010,930 1340,1100',11,L);[[60,1240,150],[960,1230,170],[1090,1250,130],[-60,1250,130]].forEach(([a,b,h])=>{relleno(`${a-60},${b}! ${a},${b-h*1.7}! ${a+60},${b}!`,'#16213c');plu(`${a-60},${b} ${a},${b-h*1.7} ${a+60},${b}`,9,L)});
  relleno(`-${BL},1300! 300,1270 800,1280 1340,1262! 1340,2200! -${BL},2200!`,'#2c3a4f');plu('-260,1300 300,1270 800,1280 1340,1262',12,'#4a5d78');[[150,1480,130,1520],[420,1590,400,1630],[830,1500,850,1545],[1000,1610,1020,1650]].forEach(a=>plu(`${a[0]-20},${a[1]+20} ${a[0]},${a[1]} ${a[2]+30},${a[3]-10}`,8,'#4a5d78'))},
 humo(){lleno('#f0a550');for(let i=0;i<12;i++)relleno(elip(h1(i*3)*1080,h1(i*7)*1900,220,120,.3),i%2?'#f4b365':'#eb9a43');plu('-260,1330 300,1320 800,1326 1340,1318',13,'#b96a22')},
 grecia(){lleno('#9fd0dd');const L='#6ba8ba';[[160,520],[820,430],[540,760],[-60,900],[1120,840]].forEach(([a,b],i)=>en(a,b,1+h1(i)*.5,0,()=>{relleno('-130,30 -150,0 -120,-30 -86,-28 -60,-66 -6,-70 30,-44 76,-58 112,-26 146,-10 140,28 100,42 -90,42','#c4e4ea');plu('-130,30 -150,0 -120,-30 -86,-28 -60,-66 -6,-70 30,-44 76,-58 112,-26 146,-10 140,28 100,42 -90,42',8,L,{cerr:1})}));
  relleno('-260,1330! 200,1240 520,1290 900,1210 1340,1290! 1340,2200! -260,2200!','#d9cfa6');plu('-260,1330 200,1240 520,1290 900,1210 1340,1290',12,'#a89a68');en(880,900,1,0,()=>{relleno('-190,-40! 0,-130! 190,-40!','#d4e9ec');plu('-190,-40! 0,-130! 190,-40!',10,L,{cerr:1});[-150,-75,0,75,150].forEach(a=>plu(`${a},-30 ${a},300`,22,'#b9dbe2'));plu('-200,310 200,310',14,L)})},
 taller(){lleno('#ece2cb');const L='#c2b28a';[-60,150,930,1140].forEach(a=>{relleno(`${a-46},-260! ${a+46},-260! ${a+46},1300! ${a-46},1300!`,'#e0d3b4');plu(`${a-46},-260 ${a-46},1300`,9,L);plu(`${a+46},-260 ${a+46},1300`,9,L);plu(`${a},-260 ${a},1300`,7,L)});plu('-260,1310 400,1300 1340,1306',12,L);relleno('-260,1310! 1340,1306! 1340,2200! -260,2200!','#d8c9a3')},
 teles(){lleno('#17606a');const L='#2c8590';for(let i=0;i<10;i++){const a=h1(i*4.7)*1080,b=300+h1(i*2.3)*600;plu(`${a-60},${b} ${a},${b-14} ${a+60},${b}`,8,'#1f7480')}[[180,640,.9],[560,560,1.1],[900,660,.95],[380,800,.8],[760,820,.85]].forEach(([a,b,s])=>en(a,b,s,h1(a)*.3-.15,()=>{relleno('-110,-80! 110,-80! 110,80! -110,80!','#1c6f7a');plu('-110,-80! 110,-80! 110,80! -110,80!',9,L,{cerr:1});plu('-90,-60! 40,-60! 40,60! -90,60!',7,L,{cerr:1})}))},
 alba(){lleno('#f6b25e');relleno(elip(540,760,330,330),'#fbd27c');plu(elip(540,760,330,330),11,'#f0a044',{cerr:1});for(let i=0;i<14;i++){const a=i/14*6.283;plu(`${540+Math.cos(a)*390},${760+Math.sin(a)*390} ${540+Math.cos(a)*(520+60*(i%2))},${760+Math.sin(a)*(520+60*(i%2))}`,12,'#f0a044')}},
 mente(){lleno('#6d3252');const L='#8f4a6e';for(let i=0;i<9;i++){let p='';for(let j=0;j<9;j++)p+=`${-200+j*190},${120+i*210+(j%2?60:-40)*(h1(i*3+j)+.4)} `;plu(p.trim(),16,i%2?L:'#7f3e61')}},
 dentro(){lleno('#8a3f5c');relleno('-260,1240! 1340,1240! 1340,2200! -260,2200!','#74324c');plu('-260,1240 500,1232 1340,1240',12,'#a85a78');const L='#a85a78';for(let i=0;i<7;i++)plu(`${-100+i*200},120 ${-20+i*200},60 ${60+i*200},150 ${120+i*200},80`,18,L);plu('90,330! 400,320! 404,350! 92,360!',10,L,{cerr:1});plu('700,520! 1010,512! 1012,540! 702,548!',10,L,{cerr:1})},
 sala(){lleno('#fae3d3');const L='#d79d8c',R='#eebfae';plu('-260,1330 300,1336 780,1336 1340,1330',12,L);plu('60,560! 250,545! 262,780! 74,792!',10,L,{cerr:1});plu('92,740 135,660 165,710 200,630 238,735',8,L);plu('905,690! 1010,685! 1048,800! 868,806!',10,L,{cerr:1});plu('956,806 960,900 957,985',12,L);[[90,1480,30,1560],[330,1500,300,1590],[760,1500,790,1590],[985,1470,1050,1550]].forEach(a=>plu(`${a[0]},${a[1]} ${a[2]},${a[3]}`,9,L))}
};
// cámara: (cx,cy) del mundo cae en (540,900); deriva lenta siempre
const camara=(z,cx,cy,k,d,dz=.0007)=>{x.save();x.translate(540,900);const q=z*(1+dz*k);x.scale(q,q);x.translate(-cx,-cy);d();x.restore()};
const fondoCam=(n,z,cx,cy,k)=>{const q=1+(z-1)*.55;camara(q,540+(cx-540)*.6,900+(cy-900)*.6,k,()=>fondo(n),.0004)};
const con=(n,z,cx,cy,d)=>(f,k)=>{fondoCam(n,z,cx,cy,k);camara(z,cx,cy,k,()=>d(f,k))};
const flota=(f,s=1)=>[Math.sin(f/31+s)*14,Math.sin(f/23+s*2)*20,Math.sin(f/37+s)*.045];
const polvo=(k,Y)=>{if(k<12)[-1,1].forEach(q=>[0,1,2].forEach(i=>en(540+q*(300+i*90+k*16),Y-i*16-k*3,(1-k/14)*(.5+i*.12),0,()=>nube('#e3c3a0'))))};
// ---- actuación
const energia=(i,f)=>{const v=V[i],k=f-Math.round(v.t0*FPS);return k>=0&&k<v.env.length?v.env[k]:null};
function bocaDe(q,f,cer){const g=f-f%2;for(let i=0;i<V.length;i++)if(V[i].q==q){const e0=energia(i,g)||energia(i,g+1);if(!e0)continue;let a=0,z=0,n=0;for(const k of[g,g+1]){const e=energia(i,k);if(e){a+=e[0];z+=e[1];n++}}a/=n;z/=n;
  if(a<.022)return[cer,0];const m=Math.floor(g/2)%3;return[z>.2?'E':a<.055?'U':a>.15?(m==1?'E':'A'):(m==0?'O':m==1?'E':'A'),Math.min(9,a*38)]}return[cer,0]}
const parp=(f,s)=>(f+s*31)%73<3||(f+s*31)%211>208;
const golpeK=k=>k>=0&&k<2?.945:k>=2&&k<4?1.03:1;
const conPie=(px,py,k,d)=>{x.save();x.translate(px,py);x.scale(2-k>1?1+(1-k)*.6:1-(k-1)*.6,k);x.translate(-px,-py);d();x.restore()};
const espejo=(X,d)=>{x.save();x.translate(X,0);x.scale(-1,1);x.translate(-X,0);d();x.restore()};
const AT={rep:{p:[[50,160],[66,224],[26,240]],m:'puño'},abierta:{p:[[50,160],[100,212],[148,172]],m:'abierta',ang:-.55},dedo:{p:[[50,160],[96,208],[136,158]],m:'dedo',ang:-1.0},
 hombros:{p:[[50,160],[96,206],[130,146]],m:'abierta',ang:-.95},pecho:{p:[[50,160],[88,216],[16,196]],m:'abierta',ang:3.5,esp:-1},alto:{p:[[50,160],[112,170],[128,72]],m:'abierta',ang:-1.4},sien:{p:[[50,160],[122,158],[92,56]],m:'dedo',ang:-1.9},mic:{p:[[50,160],[96,212],[70,186]],m:'puño',ang:-1.3},cel:{p:[[50,160],[100,210],[92,170]],m:'puño',ang:-1.2},senAbajo:{p:[[50,160],[98,190],[150,206]],m:'dedo',ang:.1}};
const DE={rep:{p:[[-50,160],[-68,222],[-12,240]],m:'puño'},hombros:{p:[[-50,160],[-96,206],[-130,146]],m:'abierta',ang:-2.2,esp:-1},cad:{p:[[-50,160],[-92,206],[-52,238]],m:'puño'},alto:{p:[[-50,160],[-112,170],[-128,72]],m:'abierta',ang:-1.75,esp:-1},pecho:{p:[[-50,160],[-88,216],[-8,204]],m:'abierta',ang:-.2},ruta:{p:[[-50,160],[-70,214],[24,196]],m:'puño',ang:-.4}};
// ---- elenco y poses
const claves={};const K=(q,t,at_='rep',de='rep',cara={},ex={})=>(claves[q]??=[]).push([t,{at:at_,de,cara,...ex}]);
const pose=(q,t)=>{const L=claves[q]||[[0,{at:'rep',de:'rep',cara:{}}]];let r=L[0];for(const k of L){if(k[0]<=t+.001)r=k;else break}return r};
// dibuja a alguien del ELENCO actuando: boca con su voz, parpadeo y pose vigente
function actor(q,X,Y,S,f,o={}){const E=ELENCO[q],n=Object.keys(ELENCO).indexOf(q)+1,[t0,p]=pose(q,f/FPS),[b,e]=bocaDe(q,f,p.cara.b||'normal'),k=f-F(t0);
  const d=()=>gente(X,Y,S,{v:n,...E,sentado:o.sentado,...p,...o,hy:-e,bAtras:AT[p.at],bAde:DE[p.de],cara:{mx:.65,my:-.05,lid:.12,ci:.3,cd:.4,...p.cara,b,cerr:p.cara.cerr||parp(f,n),...(o.cara||{})},sobre(){if(p.cosa)p.cosa(f);if(o.sobre)o.sobre()}});
  conPie(X,Y+520,golpeK(k),()=>E.lado=='der'?espejo(X,d):d())}
const YP=890,SP=1.4,XI=300,XD=780;
// las dos personas del sofá; o[clave] = ajustes de esa persona · o.cerdo = opciones del cerdo sentado al medio
function pareja(f,o={}){sofa(window.SOFA);for(const q in ELENCO)if(ELENCO[q].lado)actor(q,ELENCO[q].lado=='der'?XD:XI,YP,SP,f,{sentado:1,...(o[q]||{})});if(o.cerdo)cerdo(538,1138,.88,{v:1,cerr:parp(f,5),...o.cerdo})}
// globo de pensamiento/diálogo
function globo(cx,cy,rx,ry,cola,k,d){const e=pop(k);if(!e)return;x.save();x.translate(cx,cy);x.scale(e,e);semilla(7000+Math.round(cx),()=>{const q=muestrea(elip(0,0,rx,ry).map((p,i)=>({x:p.x*(1+.03*rui(i,4)),y:p.y*(1+.03*rui(i,8))})),true);const[a,b]=cola,l=Math.hypot(a,b),nx=-b/l,ny=a/l,r=.72*Math.min(rx,ry),C=[[a/l*r+nx*26,b/l*r+ny*26],[a,b],[a/l*r-nx*26,b/l*r-ny*26]];const seg=(p,q)=>{const o=[];for(let i=0;i<=20;i++)o.push([p[0]+(q[0]-p[0])*i/20,p[1]+(q[1]-p[1])*i/20]);return o};
  tinta(q,{w:18,cerr:true,s:3});tinta(seg(C[0],C[1]),{w:18,s:4,afina:false});tinta(seg(C[2],C[1]),{w:18,s:5,afina:false});rell(q,'#fffdf7');rell(C,'#fffdf7');tinta(q,{w:3,cerr:true,s:3,col:'#fffdf7'});d()});x.restore()}
// ---- planos y sonido
const P=[];const plano=(t,d)=>P.push([t,d]);
const SONIDOS=[],CLIMAS=[];const suena=(t,n,vol=.5)=>SONIDOS.push([Math.max(0,t),n,vol]);const clima=(t,n)=>CLIMAS.push([Math.max(0,t),n]);
// ---- texto
let TIT=[],TITF=0;const titulo=(L,hasta)=>{TIT=L;TITF=hasta};
const ancho=(t,tam,f)=>{x.save();x.font=`${tam}px ${f}`;const w=x.measureText(t).width;x.restore();return w};
function dibTitulo(f){const n=Math.min(TIT.length,1+Math.floor(f/3));let y=300;TIT.forEach(([t,c],i)=>{const tam=Math.min(210,Math.floor(150*940/ancho(t,150,'Tit')));if(i<n)letra(t,540,y+tam/2,tam,c,{borde:TINTA,bw:28,g:-.02});y+=tam*.98})}
const SUB=(()=>{const S=[];V.forEach((v,i)=>{let c=[];const cierra=()=>{if(c.length)S.push({q:v.q,a:c[0][0],b:c[c.length-1][1],t:c.map(p=>p[2]).join(' ')});c=[]};v.pal.forEach((p,j)=>{const l=[...c,p].map(q=>q[2]).join(' ').length;if(l>21)cierra();c.push(p);if(/[.,:?…]$/.test(p[2])&&c.map(q=>q[2]).join(' ').length>6)cierra()});cierra()});
  for(let i=0;i<S.length-1;i++)if(S[i+1].a-S[i].b<.35)S[i].b=S[i+1].a;return S})();window.SUB=SUB;

function arranca(){for(const q in claves)claves[q].sort((a,b)=>a[0]-b[0]);P.sort((a,b)=>a[0]-b[0]);
  window.DATOS={frames:FRAMES,planos:P.map(p=>p[0]),poses:Object.values(claves).flat().map(k=>k[0]),sonidos:SONIDOS,climas:CLIMAS.sort((a,b)=>a[0]-b[0])};
  if(!P.length||P[0][0]>0)throw new Error('falta el plano del segundo 0');
  window.LISTO=window.LISTO.then(()=>SUB.forEach(s=>{if(ancho(s.t,74,'Sub')>1000)AVISOS.push('subtítulo muy ancho: '+s.t)}));
  window.draw=f=>{const t=f/FPS;x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';let p=P[0];for(const q of P){if(q[0]<=t+.0001)p=q;else break}SEM=1;p[1](f,f-Math.ceil(p[0]*FPS-.001));
    x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='multiply';x.globalAlpha=.8;x.drawImage(PAPEL,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';
    if(t<TITF)return dibTitulo(f);if(t>=(window.SIN_SUBS??1e9))return;const s=SUB.find(s=>t>=s.a-.02&&t<s.b-.02);if(s)letra(s.t,540,1530,74,ELENCO[s.q]?.sub||'#fffdf7',{f:'Sub',borde:TINTA,bw:22})};
  if(!location.search.includes('render'))window.LISTO.then(()=>{let f=0;setInterval(()=>draw(f++%FRAMES),1000/24)})}
