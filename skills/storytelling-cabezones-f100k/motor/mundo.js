// Mundo: sofá, cerdo, gente configurable y objetos. Todo se dibuja centrado en 0,0 salvo el sofá.
const semilla=(n,d)=>{const o=SEM;SEM=n;d();SEM=o};
const en=(X,Y,s,r,d)=>{x.save();x.translate(X,Y);x.rotate(r||0);if(Array.isArray(s))x.scale(s[0],s[1]);else x.scale(s,s);d();x.restore()};
const grupo=(px,py,dx,dy,s,r,d)=>{x.save();x.translate(px+dx,py+dy);x.rotate(r);x.scale(s,s);x.translate(-px,-py);d();x.restore()};
const pasa=(k,n=6)=>{const u=Math.max(0,Math.min(1,k/n));return u*u*(3-2*u)};
const sale=(k,n=8)=>{const u=Math.max(0,Math.min(1,k/n));return 1-(1-u)**3};
const pop=k=>k<0?0:k<1?.55:k<3?1.07:1;
// trazo que se va dibujando (p de 0 a 1)
const traza=(p,w,col,g=1,o={})=>{if(g<=0)return;const q=muestrea(p,o.cerr,3);tinta(q.slice(0,Math.max(2,Math.ceil(q.length*g))),{w,col,s:o.s??sem(),afina:false,tosco:1.3})};
// ---------------------------------------------------------------- sofá (asiento en y≈1216, centro 540)
function sofa(col=['#e07f73','#c9625c','#f0a093']){semilla(20000,()=>{
  [[90,1325],[965,1325]].forEach(([a,b])=>forma(`${a},${b} ${a+34},${b} ${a+26},${b+58} ${a+6},${b+58}`,'#6b3b26',6));
  forma('70,1230 58,1050 96,985 200,968 540,960 880,968 984,985 1022,1050 1010,1230',col[0],8);
  linea('540,966 537,1080 540,1200',5);linea('120,1010 300,994 480,992',5,{col:col[2]});linea('600,992 800,996 950,1012',5,{col:col[2]});
  forma('80,1200! 1000,1200! 1006,1335! 74,1335!',col[1],8);
  forma('110,1192 540,1186 545,1254 112,1258',col[0],7);forma('540,1186 970,1192 968,1258 545,1254',col[0],7);
  forma('30,1110 62,1082 108,1098 118,1140 116,1336 36,1336 28,1200',col[0],8);forma('972,1098 1018,1082 1050,1110 1052,1200 1044,1336 964,1336 962,1140',col[0],8);
  linea('52,1130 74,1112 96,1126',5,{col:col[2]});linea('984,1126 1006,1112 1030,1130',5,{col:col[2]})})}
// ---------------------------------------------------------------- cerdo
function cerdo(X,Y,S,o={}){const{mx=0,my=0,b='',cerr=0,casco=0,pie=0,v=0,ang=0,lid=0,tapa=0,brazos='',ore=0}=o;const R='#f2a3a6',R2='#e07f88';
  semilla(21000+v*50,()=>{x.save();x.translate(X,Y);x.scale(S*(o.esp||1),S);x.rotate(ang);
  if(pie){[[-34,150],[34,150]].forEach(([a,d])=>forma(`${a-16},${d-40} ${a+16},${d-40} ${a+17},${d+14} ${a-17},${d+14}`,R,6))}
  tubo('58,96 82,92 84,74 72,72 74,88',9,6,R,{w:5});
  forma('-62,60 -74,108 -50,146 0,154 50,146 74,108 62,60 0,44',R,7,{dentro(){x.fillStyle='#fbd3cf';x.beginPath();x.ellipse(4,112,36,32,0,0,7);x.fill()}});
  if(!pie){[[-32,150,-1],[34,150,1]].forEach(([a,d,e])=>{forma(elip(a,d,24,17),R,6);linea(`${a-5*e},${d-6} ${a-2*e},${d+9}`,4.5)})}
  const br=(p)=>{tubo(p,25,21,R,{w:6,punio:true})};
  if(brazos=='arriba'){br('-52,84 -82,60 -84,26');br('52,84 82,60 84,26')}else if(brazos=='pecho'){br('-54,82 -64,106 -22,112');br('54,82 64,106 24,112')}
  else if(brazos=='selfi'){br('-54,82 -62,108 -40,122');br('52,84 88,66 104,30')}else if(brazos=='cruz'){br('-54,82 -58,104 24,98');br('54,82 60,110 -24,108')}
  else{br('-54,82 -66,106 -58,126');br('54,82 66,106 58,126')}
  const cab=()=>{
    forma(`-54,-38! -74,${-86-ore} -34,-66 -24,-50`,R2,6.5);forma(`54,-38! 74,${-86-ore} 34,-66 24,-50`,R2,6.5);
    forma('-72,-6 -60,-48 0,-64 60,-48 72,-6 58,42 0,58 -58,42',R,7);
    x.fillStyle='#e8737c';x.globalAlpha=.55;[[-50,20],[50,20]].forEach(a=>{x.beginPath();x.ellipse(...a,13,8,0,0,7);x.fill()});x.globalAlpha=1;
    ojo(-28,-18,17,18,{mx,my,lid,piel:R,cerr,r:9,iris:'#4a2620'});ojo(28,-18,17,18,{mx,my,lid,piel:R,cerr,r:9,iris:'#4a2620'});
    forma(elip(2+mx*5,14+my*4,27,19),R2,6);x.fillStyle=TINTA;[-8,10].forEach(a=>{x.beginPath();x.ellipse(a+2+mx*5,14+my*4,4.4,7,0,0,7);x.fill()});
    if(b=='O')forma(elip(2,44,9,10),'#2a0f12',5);else if(b=='RISA')forma('-18,37! 22,37! 14,54 -10,54','#2a0f12',5);else if(b=='triste')linea('-12,48 2,41 16,48',5);else linea('-14,40 2,47 18,39',5);
    if(o.gorro)o.gorro()};
  if(tapa)conTapa(cab,-34,64,60,tapa,o.dentro);else cab();
  if(o.sobre)o.sobre();
  if(casco){x.fillStyle='rgba(190,225,245,.25)';x.beginPath();x.arc(0,-8,100,0,7);x.fill();tinta(muestrea(elip(0,-8,100,100),true),{w:6,cerr:true,s:3});linea('-70,-50 -48,-78 -20,-90',7,{col:'#fff'});forma('-54,80 0,92 54,80 56,96 0,108 -56,96','#cfd5dd',6)}
  x.restore()})}
// cabeza que se abre: corta en yc, bisagra a la derecha
function conTapa(dib,yc,xh,rx,ab,dentro){const S0=SEM;x.save();x.beginPath();x.rect(-500,yc,1000,1200);x.clip();dib();x.restore();
  semilla(23000,()=>{forma(elip(0,yc,rx,rx*.24),'#3a1020',7);if(dentro){x.save();dentro();x.restore()}
    x.save();x.beginPath();x.rect(-500,yc,1000,60);x.clip();tinta(muestrea(elip(0,yc,rx,rx*.24),true),{w:7,cerr:true,s:4});x.restore()});
  SEM=S0;x.save();x.translate(xh,yc);x.rotate(ab*2.0);x.translate(-xh,-yc);x.save();x.beginPath();x.rect(-500,-900,1000,900+yc);x.clip();dib();x.restore();semilla(23500,()=>linea(`${-rx},${yc} 0,${yc+3} ${rx},${yc}`,7,{afina:false}));x.restore()}
// ---------------------------------------------------------------- gente cabezona
const PELOS={
 mono(){forma(elip(6,-164,38,34),this.c||'#5b2d1c',7);forma('-90,-2 -100,-66 -62,-130 6,-142 70,-126 98,-66 90,-2 78,-54 34,-88 -40,-84 -78,-50',this.c||'#5b2d1c',7)},
 fleco(){forma('-88,70! -106,20 -102,-70 -58,-132 6,-144 70,-128 102,-68 104,20 90,74! 80,0 72,-46! -70,-46! -80,0',this.c||'#2c1b16',7);linea('-30,-52 -26,-92',4);linea('24,-52 26,-94',4)},
 cavernicola(){forma('-96,60 -112,-20 -104,-92 -60,-148 -6,-162 54,-150 100,-104 110,-30 96,50 84,-10 78,-58! 50,-84 34,-66! 6,-92 -16,-68! -46,-86 -70,-52! -82,0','#3b2418',7);linea('-88,-60 -64,-116 -20,-138',5,{col:'#6d4730'});linea('20,-136 62,-116 88,-60',5,{col:'#6d4730'})},
 abuela(){forma(elip(0,-168,40,34),'#d9d5d2',7);linea('-18,-172 0,-186 20,-172',4,{col:'#a7a1a0'});forma('-92,0 -100,-66 -62,-132 0,-146 62,-132 98,-66 90,0 78,-50 40,-92 0,-98 -42,-92 -78,-50','#d9d5d2',7);linea('-70,-76 -36,-114 -4,-122',4,{col:'#a7a1a0'})},
 perdido(){forma('-92,-6 -104,-70 -96,-120! -70,-114 -60,-154! -30,-128 -4,-164! 18,-130 52,-156! 60,-118 96,-122! 98,-64 88,-6 78,-56 36,-88 -10,-78 -48,-92 -78,-50','#8a5a2c',7);[['#6f9b45',-60,-116,-.6],['#8fb757',30,-128,.5],['#6f9b45',74,-92,1]].forEach(([c,a,b,g])=>en(a,b,1,g,()=>{forma('-22,0 0,-12 24,0 0,12',c,5);linea('-18,0 18,0',3)}));linea('-6,-120 -20,-176 -4,-206',7);linea('-16,-172 -40,-190',6)},
 platon(){forma('-90,30 -108,-6 -100,-56 -92,-20! -78,-50 -40,-92 0,-98 42,-92 78,-50 88,-18! 100,-56 106,-6 90,30 82,0 -80,0','#f1ede4',7);forma('-90,-40 -100,-90 -60,-126 0,-134 60,-126 100,-90 90,-40 60,-86 0,-98 -60,-86','#f1ede4',7);[-74,-46,-16,16,46,74].forEach((a,i)=>en(a,-92-(3-Math.abs(i-2.5))*8,1,(i-2.5)*.25,()=>forma('-14,4 0,-16 14,4 0,10','#7fa650',4.5)))},
 copa(){forma('-88,-6 -94,-66 88,-66 86,-6 76,-44 -74,-44','#4b3a34',6);forma('-66,-78! -72,-206! 72,-206! 66,-78!','#2b2830',7,{dentro(){x.fillStyle='#b23a35';x.fillRect(-90,-112,180,26)}});forma('-112,-84 0,-94 112,-84 108,-66 0,-72 -108,-66','#2b2830',7)},
 rizos(){[[-70,-80,24],[-46,-110,28],[-8,-126,30],[32,-118,28],[66,-92,24],[84,-62,15],[-86,-56,15],[0,-96,30],[-34,-86,24],[40,-86,24]].map(r=>{x.fillStyle=TINTA;x.beginPath();x.arc(r[0],r[1],r[2]+4,0,7);x.fill();return r}).forEach(r=>{x.fillStyle=this.c||'#221a20';x.beginPath();x.arc(...r,0,7);x.fill()})},
 corto(){forma('-90,-4 -98,-66 -60,-126 6,-138 70,-122 96,-66 88,-4 76,-56 30,-82 -40,-78 -76,-50',this.c||'#4b3a34',7)},
 largo(){forma('-88,120! -108,40 -104,-66 -60,-130 6,-142 70,-126 102,-66 106,40 90,124! 80,10 60,-62 6,-86 -50,-66 -80,0',this.c||'#2c1b16',7)}};
function gente(X,Y,S,o={}){const P=o.piel||'#d99a68',R=o.ropa||'#8b5a34',e=o.cara||{};semilla(24000+(o.v||0)*70,()=>{x.save();x.translate(X,Y);x.scale(S*(o.esp||1),S);if(o.giro)x.rotate(o.giro);const hy=o.hy||0;
  if(o.pelo=='largo')forma(`-90,${-70+hy} -110,60 -106,${186+hy} 0,204 106,${186+hy} 110,60 90,${-70+hy}`,o.cpelo||'#2c1b16',7);
  if(o.sentado){const N=o.pant||'#4a4550',Z=o.zap||'#fbf7ee',z=(a,b)=>en(a,b,1,0,()=>{forma('-16,-14 12,-15 24,-3 46,2 50,14 -17,15',Z,6);linea('-16,8 20,9 49,8',3.4)});z(72,350);z(30,365);tubo('18,246 68,248 86,264 82,332',48,37,N,{punio:true});forma('-46,232 -58,255 -48,276 -16,283 8,286 17,300 18,347! 58,347! 66,274 48,240 10,228',N,6.5);linea('8,270 22,278 24,290',4)}
  else if(!o.sinPies){const cz=o.zap||P;[[-28,-1],[28,1]].forEach(([a,d])=>{if(o.pant)tubo(`${a*.9},250 ${a},300 ${a},346`,46,40,o.pant,{punio:true});else tubo(`${a*.9},280 ${a},320 ${a},348`,30,26,P,{});en(a,356,[d,1],0,()=>forma('-15,-12 10,-14 32,0 38,12 -16,13',cz,6))})}
  const bz=q=>q&&brazo(...q.p,{tela:o.tela||R,piel:P,manga:o.manga??.4,mano:q.m||'puño',ang:q.ang,esp:q.esp??1,a:34,b:26});
  if(!o.sinCuerpo){bz(o.bAtras);
  if(o.traje){forma('-28,132 -58,142 -64,162 -54,200 -56,256 0,264 56,256 53,200 62,160 56,142 28,132 0,142',R,7);forma('-22,132! 0,176! 24,132! 0,142','#fbf7ee',5);forma('-6,148 8,148 6,160 13,204 1,218 -11,204 -4,160',o.corbata||'#c8402f',5)}
  else if(o.sentado||o.pant){forma('-16,96! 18,96! 20,140 -18,140',P,6);forma('-28,132 -56,141 -63,160 -52,200 -53,252 0,262 54,252 51,200 61,160 54,141 28,132 0,144',R,7);if(o.delantal){forma('-30,168! 32,168! 46,256 0,264 -44,256',o.delantal,6);linea('-30,168 -34,138',5);linea('32,168 34,138',5)}}
  else{forma('-30,130 -60,142 -64,168 -56,212 -72,306! -44,296 -24,312! 0,298 26,312! 46,296 72,306! 56,212 62,168 56,142 30,130 0,142',R,7);
    if(o.manchas){[[-30,190],[24,180],[-8,240],[34,256],[-44,268]].forEach(([a,b])=>{x.fillStyle=o.manchas;x.beginPath();x.ellipse(a,b,10,7,.5,0,7);x.fill()});forma('8,124! 60,140 50,176 14,156!',P,5)}
    if(o.pliegue){linea('-40,150 0,220 -30,300',5,{col:o.pliegue});linea('30,146 24,220 40,296',5,{col:o.pliegue})}}
  if(o.medio)o.medio();if(!o.adeSobre)bz(o.bAde)}
  const cab=()=>{const k=o.gordo||1;
    forma('-80,-8 -98,-18 -108,-2 -100,26 -80,30',P,6);
    forma(`${-82*k},-80 ${-86*k},-10 ${-80*k},48 ${-58*k},92 -22,122 24,122 ${58*k},94 ${80*k},48 ${84*k},-10 ${80*k},-80 40,-116 -40,-116`,P,7,{dentro(){x.fillStyle='#a5532f';x.globalAlpha=.28;x.beginPath();x.moveTo(-96,-90);x.quadraticCurveTo(-60,-30,-68,30);x.quadraticCurveTo(-54,92,-6,130);x.lineTo(-100,130);x.fill();x.globalAlpha=.4;x.fillStyle='#e06f55';x.beginPath();x.ellipse(-48,42,15,8,0,0,7);x.ellipse(62,40,12,8,0,0,7);x.fill();x.globalAlpha=1}});
    ojo(-24,-8,28,30,{mx:.4,my:0,lid:.08,...e,piel:P,r:12,iris:o.iris,pest:o.pest?1:0,dir:-1});ojo(46,-9,24,28,{mx:.4,my:0,lid:.08,...e,piel:P,r:12,iris:o.iris,pest:o.pest?1:0});
    if(o.lentes){[[-24,-8,38],[46,-9,33]].forEach(([a,b,r])=>tinta(muestrea(elip(a,b,r,r),true),{w:6,cerr:true}));linea('13,-10 14,-10',6)}
    linea(o.nariz||'14,4 32,26 38,38 24,46 10,42',5.6);
    if(o.arrugas){linea('-62,20 -50,26',3.5);linea('70,18 62,26',3.5);linea('-20,-62 24,-64',3.5)}
    const cj=o.ceja||'#2c1b16',l=e.ci||0,d=e.cd||0;en(-26,-54-l*9,1,(e.gi||0)*.3,()=>forma('-26,2 0,-8 26,0 22,8 -20,9',cj,3));en(48,-55-d*9,1,-(e.gi||0)*.3,()=>forma('-22,0 0,-8 24,2 20,9 -18,8',cj,3));
    const B=o.barba;
    if(B=='larga'){forma('-82,20 -84,70 -64,130 -30,176 6,200! 34,176 66,126 82,66 82,20 62,52 40,58 14,50 -16,60 -56,54','#f1ede4',7);linea('-46,90 -26,136 -8,160',4,{col:'#bdb6a8'});linea('46,90 34,136 18,162',4,{col:'#bdb6a8'})}
    if(B=='tupida'){forma('-84,14 -90,64 -70,112! -56,106 -36,148! -14,128 8,152! 28,128 52,140! 60,104 86,96! 84,14 62,48 38,56 14,50 -14,58 -56,48','#3b2418',7)}
    boca(e.b||'normal',14,B?86:78,o.labio||null);
    if(B=='villano'){linea('14,58 -14,64 -44,54 -54,36 -40,34',10);linea('14,58 42,64 70,54 78,36 64,34',10)}
    if(o.pelo){(PELOS[o.pelo]).call({c:o.cpelo})}
    if(o.sobreCab)o.sobreCab()};x.save();x.translate(0,hy);if(e.ang){x.translate(0,118);x.rotate(e.ang);x.translate(0,-118)}
  if(o.tapa)conTapa(cab,-88,84,84,o.tapa,()=>{x.translate(0,-88);o.dentro&&o.dentro()});else cab();x.restore();if(o.adeSobre)bz(o.bAde);if(o.sobre)o.sobre();x.restore()})}
// ---------------------------------------------------------------- objetos
function tele(w,h,col,fn,o={}){ // centrada en 0,0
  forma(`${-w/2},${-h/2} ${w/2},${-h/2} ${w/2+4},${h/2} ${-w/2-4},${h/2}`,col,7);
  if(!o.sinAnt){linea(`-6,${-h/2} ${-w*.24},${-h/2-w*.26}`,6);linea(`6,${-h/2} ${w*.22},${-h/2-w*.3}`,6)}
  const X=-w*.42,Y=-h*.38,A=w*.64,B=h*.76;x.save();x.beginPath();x.roundRect(X,Y,A,B,w*.07);x.fillStyle=o.pant||'#bfe3da';x.fill();x.clip();x.translate(X+A/2,Y+B/2);if(fn)fn(A,B);x.restore();
  tinta(muestrea([[X+8,Y],[X+A-8,Y],[X+A,Y+10],[X+A,Y+B-10],[X+A-8,Y+B],[X+8,Y+B],[X,Y+B-10],[X,Y+10]].map(([a,b])=>({x:a,y:b})),true),{w:6,cerr:true});
  x.fillStyle=TINTA;[[-.14],[.06]].forEach(([k])=>{x.beginPath();x.arc(w*.36,h*k,w*.045,0,7);x.fill()});[.2,.27].forEach(k=>linea([{x:w*.3,y:h*k},{x:w*.42,y:h*k}],4))}
function celu(w=120,fn,col='#25222b'){const h=w*1.95;forma([[-w/2+12,-h/2],[w/2-12,-h/2],[w/2,-h/2+12],[w/2,h/2-12],[w/2-12,h/2],[-w/2+12,h/2],[-w/2,h/2-12],[-w/2,-h/2+12]].map(([a,b])=>({x:a,y:b})),col,7);
  x.save();x.beginPath();x.roundRect(-w/2+9,-h/2+11,w-18,h-22,11);x.fillStyle='#f6ead8';x.fill();x.clip();if(fn)fn(w-18,h-22);x.restore()}
function micro(col='#9aa3ad'){forma('-13,30 13,30 9,150 -9,150','#3a3640',6);forma(elip(0,-8,38,46),col,7);[-20,-4,12].forEach(a=>linea(`-32,${a} 0,${a+5} 32,${a}`,4));linea('-14,-46 -16,0 -13,34',4);linea('14,-46 16,0 13,34',4);forma('-34,28 34,28 30,42 -30,42','#5b5563',6)}
function fogata(f){const b=Math.floor(f/4)%3;semilla(26000,()=>{x.save();const g=x.createRadialGradient(0,-40,20,0,-40,330);g.addColorStop(0,'rgba(255,170,60,.55)');g.addColorStop(1,'rgba(255,150,50,0)');x.fillStyle=g;x.fillRect(-340,-380,680,680);x.restore();
  const A=['-78,30 -92,-30 -58,-78 -52,-130! -20,-96 2,-190! 34,-110 58,-142! 74,-70 90,-20 74,32','-78,30 -88,-20 -70,-90! -40,-70 -22,-170! 14,-100 34,-176! 52,-88 84,-110! 88,-20 74,32','-78,30 -94,-40 -76,-112! -44,-80 -8,-150! 12,-120 46,-196! 56,-92 86,-60 88,-10 74,32'][b];
  forma(A,'#f07a2c',7);en(0,14,.62,0,()=>forma(A,'#f9b733',0));en(0,24,.32,0,()=>forma(A,'#fff0b8',0));
  forma('-110,44 -104,22 100,44 108,66 96,72 -100,58','#7a4a2a',7);forma('110,40 100,20 -102,46 -110,66 -96,74 104,58','#8d5832',7);linea('-60,48 20,42',4);linea('-20,60 60,50',4)})}
function taxi(o={}){forma('-190,50 -196,0 -160,-22 -110,-30 -78,-92 60,-94 104,-32 170,-20 194,8 188,50','#f5bd2e',8);
  forma('-92,-34! -66,-78 -8,-80 -8,-34!','#bfe3ea',6);forma('8,-34! 8,-80 50,-80 82,-34!','#bfe3ea',6);[-150,-110,-70,-30,10,50,90,130].forEach((a,i)=>{x.fillStyle=i%2?'#fff':TINTA;x.fillRect(a,-6,40,16)});linea('-190,-7 190,-7',4);linea('-190,11 190,11',4);
  forma('-34,-94 -30,-120 26,-120 30,-94','#fff6da',6);letra('TAXI',-2,-106,24,TINTA);[[-108,54],[110,54]].forEach(([a,b])=>{forma(elip(a,b,36,36),'#2b2830',7);forma(elip(a,b,14,14),'#cfd5dd',5)});forma(elip(182,10,9,12),'#fff3b0',5);if(o.chofer)o.chofer()}
function periodico(){forma('-90,-110! 90,-116! 94,112! -86,118!','#f4eeda',7);letra('NOTICIAS',2,-84,40,TINTA);linea('-74,-60 78,-64',5);forma('-72,-44 0,-46 2,24 -70,26','#b9b3a4',5);[-40,-20,0,20].forEach(a=>linea(`16,${a} 76,${a-2}`,4));[46,64,82].forEach(a=>linea(`-70,${a} 76,${a-3}`,4))}
function radio(){forma('-120,-60 -108,-78 108,-78 120,-60 120,74 -120,74','#a3512f',7);linea('70,-78 118,-160',7);forma(elip(-56,2,46,46),'#e8c893',6);[-24,-8,8,24].forEach(a=>linea(`-94,${a+2} -18,${a+2}`,4));forma('12,-46 100,-46 100,-10 12,-10','#fbf0cf',5);linea('54,-42 54,-14',5,{col:'#d2301f'});[[34,34],[82,34]].forEach(([a,b])=>forma(elip(a,b,16,16),'#e8c893',5));}
function libro(col='#a63f3a'){forma('-96,-62 -8,-50 0,-42 8,-50 96,-62 100,58 8,70 0,76 -8,70 -100,58',col,7);forma('-86,-68 -10,-56 0,-46 0,66 -10,58 -88,46','#fdf6e3',5);forma('86,-68 10,-56 0,-46 0,66 10,58 88,46','#fdf6e3',5);[-40,-20,0,20].forEach(a=>{linea(`-74,${a} -16,${a+9}`,4);linea(`16,${a+9} 74,${a}`,4)})}
function lapizRojo(){forma('-150,-20 110,-20 110,20 -150,20','#d2392b',7);linea('-146,-4 106,-4',4,{col:'#f0776a'});forma('110,-20! 162,0! 110,20!','#f0d3a0',6);forma('142,-8! 162,0! 142,8!','#d2392b',4);forma('-176,-20 -150,-20 -150,20 -176,20','#cfd5dd',6)}
function nube(col='#fff'){forma('-130,30 -150,0 -120,-30 -86,-28 -60,-66 -6,-70 30,-44 76,-58 112,-26 146,-10 140,28 100,42 -90,42',col,7)}
function columna(h,col='#efe7d6'){forma(`-52,0! 52,0! 52,28! -52,28!`,col,7);forma(`-38,28 38,28 36,${h} -36,${h}`,col,7);[-18,0,18].forEach(a=>linea(`${a},40 ${a},${h-8}`,4.5,{col:'#bfb298'}));forma(`-54,${h}! 54,${h}! 58,${h+30}! -58,${h+30}!`,col,7)}
function edificio(ojos=1){forma('-80,-130! 80,-130! 80,120! -80,120!','#6d7f96',7);for(let i=0;i<3;i++)for(let j=0;j<2;j++)forma(`${-56+i*42},${10+j*46}! ${-28+i*42},${10+j*46}! ${-28+i*42},${40+j*46}! ${-56+i*42},${40+j*46}!`,'#f6d879',5);
  if(ojos){ojo(-30,-66,24,24,{mx:.2,my:.5,lid:.42,inc:.3,piel:'#6d7f96',r:10});ojo(30,-66,24,24,{mx:-.2,my:.5,lid:.42,inc:-.3,piel:'#6d7f96',r:10});linea('-26,-22 0,-14 30,-28',6)}
  forma('-30,-130 -30,-152 -56,-152 0,-196 56,-152 30,-152 30,-130','#c8402f',6)}
// monigote de pintura rupestre
function rupestre(X,Y,s,g,o={}){const c=o.col||'#6e1f12';en(X,Y,s,0,()=>{const n=(i,k)=>Math.max(0,Math.min(1,g*k-i));
  if(o.cerdo){traza('-70,0 -40,-34 30,-36 70,-14 66,20 20,34 -40,30 -70,0',11,c,n(0,3));traza('-60,-14 -78,-34',10,c,n(1,3));traza('-72,2 -92,6',11,c,n(1,3));[-40,-16,24,48].forEach(a=>traza(`${a},28 ${a-3},62`,11,c,n(1.4,3)));traza('70,-12 86,-22 80,-32 92,-38',7,c,n(2,3));return}
  traza('0,-70 18,-82 0,-98 -18,-82 0,-70',11,c,n(0,3),{cerr:0});traza('0,-68 0,10',12,c,n(.4,3));traza(o.lanza?'-40,-10 0,-46 46,-70':'-38,-8 0,-46 38,-8',10,c,n(1,3));traza('-28,70 0,10 28,70',11,c,n(1.6,3));if(o.lanza)traza('10,-110 80,-30',8,c,n(2,3))})}
