// Motor de escenas: tiempos por palabra, fondos, cámara, actuación, sonido, título y subtítulos.
const V=window.VOZ,FPS=24;window.FPS=FPS;const FIN=V[V.length-1].t0+V[V.length-1].d+(window.COLA??1.2);window.FRAMES=Math.round(FIN*FPS);
window.AVISOS=[];window.LISTO=Promise.all(window.IMAGENES||[]);
const F=t=>Math.round(t*FPS);
const nm=s=>s.toLowerCase().normalize('NFC').replace(/[^\p{L}\p{N}]/gu,'');
// con tildes, porque «tu» y «tú» son palabras distintas
// at(2,'abuela') = segundo en que se dice «abuela» en la frase 2 · tercer dato = cuál repetición (0 = primera)
const at=(i,w,n=0)=>{const p=V[i].pal.filter(q=>nm(q[2])==nm(w));if(!p[n])throw new Error(`la frase ${i} no dice «${w}»`+(n?` ${n+1} veces`:'' ));return p[n][0]};
const ini=i=>V[i].t0,fin=i=>V[i].t0+V[i].d;
// ---- papel y fondos
const plu=(p,w,col,o={})=>tinta(muestrea(p,o.cerr),{w:BG?Math.max(w,11):w,col:BG?BG.l:col,cerr:o.cerr,s:o.s??sem(),afina:false,tosco:.8});
const relleno=(p,f)=>rell(muestrea(p,true),BG?BG.t:f);
const BL=260,fondos={};
const lleno=c=>{x.fillStyle=BG?BG.p:c;x.fillRect(-BL,-BL,1080+2*BL,1920+2*BL)};
const FONDO={
 espacio(){en(905,500,1.05,-.3,()=>{ti(elip(0,0,112,112));pl(elip(0,0,112,112),14,{cerr:1});pl('-108,10 -215,30 -190,58 0,52 190,10 214,-34 108,-26',13);pl('-70,-44 0,-54 60,-46',9)});
  ti(elip(70,1690,240,232));pl(elip(70,1690,240,232),15,{cerr:1});[[20,1600,46,36],[170,1700,34,28],[90,1760,50,36]].forEach(([a,b,c,d])=>pl(elip(a,b,c,d),10,{cerr:1}));
  pl(elip(140,300,52,52),12,{cerr:1});pl('92,312 140,328 190,300',8);
  [[330,210,26],[620,150,20],[420,430,18],[80,640,22],[990,800,24],[700,660,18],[960,1500,28],[640,1800,24],[980,1790,18],[60,1160,20],[1010,1180,18],[300,690,14]].forEach(([a,b,r],i)=>{pl(`${a-r},${b} ${a+r},${b-2}`,9);pl(`${a},${b-r} ${a+1},${b+r}`,9);if(i%3==0){pl(`${a-r*.6},${b-r*.6} ${a+r*.6},${b+r*.6}`,7);pl(`${a+r*.6},${b-r*.6} ${a-r*.6},${b+r*.6}`,7)}});
  [[520,290],[240,520],[830,240],[560,560],[1000,1010],[800,1620],[470,1700],[1030,330]].forEach(([a,b])=>relleno(elip(a,b,8,8),MUNDO.l));
  pl('470,1560 560,1520 660,1500',10);pl('480,1600 570,1550 660,1528',8);pl(elip(690,1508,22,22),10,{cerr:1})},
 cueva(){lleno('#c98a5a');const L='#93562f';relleno(`-${BL},-${BL}! 1340,-${BL}! 1340,1500! 1130,1290 1090,900 1010,560 860,330 560,240 250,320 90,560 20,900 -40,1300 -${BL},1500!`,'#8a4d2c');plu('1130,1290 1090,900 1010,560 860,330 560,240 250,320 90,560 20,900 -40,1300',13,'#5f311b');
  relleno(`-${BL},1330! 200,1300 600,1312 1340,1296! 1340,2200! -${BL},2200!`,'#a9683e');plu('-260,1330 200,1300 600,1312 1340,1296',12,L);[[180,560,240,700],[840,470,900,600],[420,360,520,345],[960,900,930,1010],[90,960,130,1080]].forEach(a=>plu(`${a[0]},${a[1]} ${(a[0]+a[2])/2+8},${(a[1]+a[3])/2} ${a[2]},${a[3]}`,9,'#b37548'));
  [[300,-20],[520,40],[760,-10]].forEach(([a,b])=>{relleno(`${a-46},${b+80}! ${a},${b+250}! ${a+46},${b+80}!`,'#8a4d2c');plu(`${a-46},${b+90} ${a},${b+250} ${a+46},${b+90}`,10,'#5f311b')});[[90,1500,30,1600],[700,1580,760,1680],[980,1480,1050,1560]].forEach(a=>plu(`${a[0]},${a[1]} ${a[2]},${a[3]}`,10,L))},
 pared(){lleno('#d29a68');for(let i=0;i<26;i++){const a=-BL+h1(i*5.3)*1600,b=-BL+h1(i*2.9)*2400;relleno(elip(a,b,60+h1(i)*130,40+h1(i+2)*80,h1(i)*3),i%2?'#cb9060':'#d9a475')}for(let i=0;i<16;i++){const a=h1(i*3.7)*1080,b=h1(i*8.1)*1900;plu(`${a},${b} ${a+40*h1(i)},${b+60} ${a+10},${b+130}`,7,'#a96f42')}},
 noche(){ti('900,330 850,360 832,430 866,500 930,520 880,548 800,520 764,440 786,360 850,318');pl('900,330 850,360 832,430 866,500 930,520 880,548 800,520 764,440 786,360 850,318',13,{cerr:1});
  [[130,250,24],[330,180,18],[520,330,22],[640,150,16],[230,520,18],[1000,210,20],[560,600,16],[60,700,20],[1020,680,18]].forEach(([a,b,r])=>{pl(`${a-r},${b} ${a+r},${b-2}`,9);pl(`${a},${b-r} ${a+1},${b+r}`,9)});
  ti('-260,1130! 60,950 250,860 420,1000 640,880 860,1010 1010,930 1340,1100! 1340,1330! -260,1330!');pl('-260,1130 60,950 250,860 420,1000 640,880 860,1010 1010,930 1340,1100',14);[[60,1300,150],[960,1290,170],[1090,1310,130],[-60,1310,130]].forEach(([a,b,h])=>pl(`${a-60},${b}! ${a},${b-h*1.7}! ${a+60},${b}!`,12,{cerr:1}));pl('-260,1330 300,1322 800,1330 1340,1324',15);bgRayas()},
 humo(){lleno('#f0a550');for(let i=0;i<12;i++)relleno(elip(h1(i*3)*1080,h1(i*7)*1900,220,120,.3),i%2?'#f4b365':'#eb9a43');plu('-260,1330 300,1320 800,1326 1340,1318',13,'#b96a22')},
 grecia(){lleno('#9fd0dd');const L='#6ba8ba';[[160,520],[820,430],[540,760],[-60,900],[1120,840]].forEach(([a,b],i)=>en(a,b,1+h1(i)*.5,0,()=>{relleno('-130,30 -150,0 -120,-30 -86,-28 -60,-66 -6,-70 30,-44 76,-58 112,-26 146,-10 140,28 100,42 -90,42','#c4e4ea');plu('-130,30 -150,0 -120,-30 -86,-28 -60,-66 -6,-70 30,-44 76,-58 112,-26 146,-10 140,28 100,42 -90,42',8,L,{cerr:1})}));
  relleno('-260,1330! 200,1240 520,1290 900,1210 1340,1290! 1340,2200! -260,2200!','#d9cfa6');plu('-260,1330 200,1240 520,1290 900,1210 1340,1290',12,'#a89a68');en(880,900,1,0,()=>{relleno('-190,-40! 0,-130! 190,-40!','#d4e9ec');plu('-190,-40! 0,-130! 190,-40!',10,L,{cerr:1});[-150,-75,0,75,150].forEach(a=>plu(`${a},-30 ${a},300`,22,'#b9dbe2'));plu('-200,310 200,310',14,L)})},
 taller(){lleno('#ece2cb');const L='#c2b28a';[-60,150,930,1140].forEach(a=>{relleno(`${a-46},-260! ${a+46},-260! ${a+46},1300! ${a-46},1300!`,'#e0d3b4');plu(`${a-46},-260 ${a-46},1300`,9,L);plu(`${a+46},-260 ${a+46},1300`,9,L);plu(`${a},-260 ${a},1300`,7,L)});plu('-260,1310 400,1300 1340,1306',12,L);relleno('-260,1310! 1340,1306! 1340,2200! -260,2200!','#d8c9a3')},
 teles(){lleno('#17606a');const L='#2c8590';for(let i=0;i<10;i++){const a=h1(i*4.7)*1080,b=300+h1(i*2.3)*600;plu(`${a-60},${b} ${a},${b-14} ${a+60},${b}`,8,'#1f7480')}[[180,640,.9],[560,560,1.1],[900,660,.95],[380,800,.8],[760,820,.85]].forEach(([a,b,s])=>en(a,b,s,h1(a)*.3-.15,()=>{relleno('-110,-80! 110,-80! 110,80! -110,80!','#1c6f7a');plu('-110,-80! 110,-80! 110,80! -110,80!',9,L,{cerr:1});plu('-90,-60! 40,-60! 40,60! -90,60!',7,L,{cerr:1})}))},
 alba(){lleno('#f6b25e');relleno(elip(540,760,330,330),'#fbd27c');plu(elip(540,760,330,330),11,'#f0a044',{cerr:1});for(let i=0;i<14;i++){const a=i/14*6.283;plu(`${540+Math.cos(a)*390},${760+Math.sin(a)*390} ${540+Math.cos(a)*(520+60*(i%2))},${760+Math.sin(a)*(520+60*(i%2))}`,12,'#f0a044')}},
 mente(){lleno('#6d3252');const L='#8f4a6e';for(let i=0;i<9;i++){let p='';for(let j=0;j<9;j++)p+=`${-200+j*190},${120+i*210+(j%2?60:-40)*(h1(i*3+j)+.4)} `;plu(p.trim(),16,i%2?L:'#7f3e61')}},
 dentro(){lleno('#8a3f5c');relleno('-260,1240! 1340,1240! 1340,2200! -260,2200!','#74324c');plu('-260,1240 500,1232 1340,1240',12,'#a85a78');const L='#a85a78';for(let i=0;i<7;i++)plu(`${-100+i*200},120 ${-20+i*200},60 ${60+i*200},150 ${120+i*200},80`,18,L);plu('90,330! 400,320! 404,350! 92,360!',10,L,{cerr:1});plu('700,520! 1010,512! 1012,540! 702,548!',10,L,{cerr:1})},
 sala(){lleno('#fae3d3');const L='#d79d8c',R='#eebfae';plu('-260,1330 300,1336 780,1336 1340,1330',12,L);plu('60,560! 250,545! 262,780! 74,792!',10,L,{cerr:1});plu('92,740 135,660 165,710 200,630 238,735',8,L);plu('905,690! 1010,685! 1048,800! 868,806!',10,L,{cerr:1});plu('956,806 960,900 957,985',12,L);[[90,1480,30,1560],[330,1500,300,1590],[760,1500,790,1590],[985,1470,1050,1550]].forEach(a=>plu(`${a[0]},${a[1]} ${a[2]},${a[3]}`,9,L))},
 lab(){pl('-260,1330 300,1322 800,1330 1340,1324',15);bgRayas();bgVentana(50,330,280,330);
  pl('620,500 1340,492',16);
  const fr=(a,t)=>en(a,494,1.15,0,()=>{if(t){ti('-34,-50 34,-50 50,-8 -50,-8');pl('-18,-128! -16,-80! -52,-8! 52,-8! 16,-80! 18,-128!',11);pl('-28,-130 28,-130',11)}else{ti('-28,-56! 28,-56! 28,-8! -28,-8!');pl('-28,-112! -28,-8! 28,-8! 28,-112!',11);pl('-38,-114 38,-116',11)}});fr(710,1);fr(830,0);fr(940,1);fr(1060,0);
  bgCaja(640,590,330,230);pl('690,770! 690,640!',10);pl('690,770! 920,764!',10);pl('712,740 760,690 810,716 880,648',11);[[1030,650],[1030,690]].forEach(([a,b])=>pl(`${a},${b} ${a+70},${b-4}`,9));
  [[-40,960],[150,1060],[460,980],[330,1180],[960,1010],[820,1170]].forEach(([a,b])=>pl(`${a},${b+70}! ${a},${b}! ${a+130},${b-4}!`,9))},
 cocina(){pl('-260,1330 300,1322 800,1330 1340,1324',15);bgRayas();bgVentana(370,230,340,330);
  pl('300,196 540,186 790,198',16);ti('300,200 380,200 356,380 318,560 296,560');ti('780,200 700,200 724,380 764,560 786,560');pl('386,200 366,370 306,566',12);pl('694,200 716,370 780,566',12);
  [[-70,230],[850,230]].forEach(([a,b])=>{bgCaja(a,b,300,330);pl(`${a+150},${b+6} ${a+148},${b+326}`,11);pl(`${a+122},${b+170} ${a+122},${b+206}`,10);pl(`${a+178},${b+170} ${a+178},${b+206}`,10)});
  ti('-260,906! 1340,900! 1340,956! -260,956!');pl('-260,904 1340,898',15);pl('-260,958 1340,954',11);[-80,190,460,730,1000].forEach(a=>{bgCaja(a,1000,230,280,11);pl(`${a+86},1040 ${a+146},1038`,10)});
  ti('56,810! 226,806! 216,896! 66,898!');pl('56,806! 66,896! 216,894! 226,804!',12);pl('36,806 246,800',13);pl('128,780 146,762 160,780',10);
  pl('816,846 840,892 968,890 996,842',12);[[862,822],[912,800],[956,824]].forEach(([a,b])=>pl(elip(a,b,32,31),10,{cerr:1}))},
 plaza(){pl('-260,1270 300,1262 800,1270 1340,1264',15);[[-150,520,260,746],[150,640,200,626],[720,600,210,666],[970,460,280,806]].forEach(([a,b,w,h],i)=>{if(i%2==0)ti(`${a},${b}! ${a+w},${b}! ${a+w},${b+h}! ${a},${b+h}!`);pl(`${a},${b+h}! ${a+4},${b}! ${a+w},${b-6}! ${a+w-3},${b+h}!`,14);if(i%2)pl(`${a-16},${b+4}! ${a+w/2},${b-90}! ${a+w+16},${b}!`,14);for(let r=0;r<3;r++)for(let k=0;k<2;k++)bgCaja(a+36+k*(w/2-10),b+54+r*170,w*.24,84,9)});
  bgRayas();[[200,330,1],[820,260,1.2]].forEach(([a,b,s])=>en(a,b,s,0,()=>pl('-110,30 -100,-10 -50,-14 -20,-56 40,-46 60,-10 110,0 100,32 -110,32',12)))}
};
// cámara: (cx,cy) del mundo cae en (540,900); deriva lenta siempre
const camara=(z,cx,cy,k,d,dz=.0007)=>{x.save();x.translate(540,900);const q=z*(1+dz*k);x.scale(q,q);x.translate(-cx,-cy);d();x.restore()};
const fondoCam=(n,z,cx,cy,k)=>{const q=1+(z-1)*.55;camara(q,540+(cx-540)*.6,900+(cy-900)*.6,k,()=>fondo(n),.0004);if(TIT.length&&f0/FPS<TITF){x.save();x.setTransform(1,0,0,1,0,0);dibTitulo(f0);x.restore()}};
let f0=0; // cuadro actual: el título va en la capa del fondo, detrás de los personajes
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
function pareja(f,o={}){sofa();for(const q in ELENCO)if(ELENCO[q].lado)actor(q,ELENCO[q].lado=='der'?XD:XI,YP,SP,f,{sentado:1,...(o[q]||{})});if(o.cerdo)cerdo(538,1138,.88,{v:1,cerr:parp(f,5),...o.cerdo})}
// globo de pensamiento/diálogo
function globo(cx,cy,rx,ry,cola,k,d){const e=pop(k);if(!e)return;x.save();x.translate(cx,cy);x.scale(e,e);semilla(7000+Math.round(cx),()=>{const q=muestrea(elip(0,0,rx,ry).map((p,i)=>({x:p.x*(1+.03*rui(i,4)),y:p.y*(1+.03*rui(i,8))})),true);const[a,b]=cola,l=Math.hypot(a,b),nx=-b/l,ny=a/l,r=.72*Math.min(rx,ry),C=[[a/l*r+nx*26,b/l*r+ny*26],[a,b],[a/l*r-nx*26,b/l*r-ny*26]];const seg=(p,q)=>{const o=[];for(let i=0;i<=20;i++)o.push([p[0]+(q[0]-p[0])*i/20,p[1]+(q[1]-p[1])*i/20]);return o};
  tinta(q,{w:18,cerr:true,s:3});tinta(seg(C[0],C[1]),{w:18,s:4,afina:false});tinta(seg(C[2],C[1]),{w:18,s:5,afina:false});rell(q,'#fffdf7');rell(C,'#fffdf7');tinta(q,{w:3,cerr:true,s:3,col:'#fffdf7'});d()});x.restore()}
// ---- planos y sonido
const P=[];const plano=(t,d)=>P.push([t,d]);
const SONIDOS=[],CLIMAS=[];const suena=(t,n,vol=.5)=>SONIDOS.push([Math.max(0,t),n,vol]);const clima=(t,n)=>CLIMAS.push([Math.max(0,t),n]);
// ---- texto
let TIT=[],TITF=0;const titulo=(L,hasta)=>{TIT=L;TITF=hasta};
// cada línea: [texto] o [texto,color] o [texto,null,.55] (más chica)
function dibTitulo(){let y=150;TIT.forEach(([t,c,z=1])=>{const h=Math.min(160*z,900/anchoL(t,1));plumon(t,540,y+h/2,h,c||MUNDO.o,{w:h*.19+2,seco:1,jug:z<1?.7:1.7});y+=h+34})}
const SUB=(()=>{const S=[];V.forEach((v,i)=>{let c=[];const cierra=()=>{if(c.length)S.push({q:v.q,a:c[0][0],b:c[c.length-1][1],t:c.map(p=>p[2]).join(' ')});c=[]};v.pal.forEach((p,j)=>{const l=[...c,p].map(q=>q[2]).join(' ').length;if(l>21)cierra();c.push(p);if(/[.,:?…]$/.test(p[2])&&c.map(q=>q[2]).join(' ').length>6)cierra()});cierra()});
  for(let i=0;i<S.length-1;i++)if(S[i+1].a-S[i].b<.35)S[i].b=S[i+1].a;return S})();window.SUB=SUB;

function arranca(){for(const q in claves)claves[q].sort((a,b)=>a[0]-b[0]);P.sort((a,b)=>a[0]-b[0]);
  window.DATOS={frames:FRAMES,planos:P.map(p=>p[0]),poses:Object.values(claves).flat().map(k=>k[0]),sonidos:SONIDOS,climas:CLIMAS.sort((a,b)=>a[0]-b[0])};
  if(!P.length||P[0][0]>0)throw new Error('falta el plano del segundo 0');
  window.draw=f=>{const t=f/FPS;x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';let p=P[0];for(const q of P){if(q[0]<=t+.0001)p=q;else break}SEM=1;f0=f;p[1](f,f-Math.ceil(p[0]*FPS-.001));
    x.setTransform(1,0,0,1,0,0);if(t<TITF||t>=(window.SIN_SUBS??1e9))return;const s=SUB.find(s=>t>=s.a-.02&&t<s.b-.02);
    if(s){const E=ELENCO[s.q]||{};plumon(s.t,540,1535,Math.min(64,960/anchoL(s.t,1)),E.sub||(E.lado=='izq'?'#b0432c':'#2b1f1d'),{w:11.5,borde:MUNDO.p,bw:22})}};
  if(!location.search.includes('render'))window.LISTO.then(()=>{let f=0;setInterval(()=>draw(f++%FRAMES),1000/24)})}
