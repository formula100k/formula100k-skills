// EJEMPLO INVENTADO (una panadería). Cambia el elenco, las cosas, las poses y los planos por los de TU historia.
// ---- 1 · ELENCO: quién habla. lado 'izq' o 'der' = su puesto en el sofá. Sin lado, solo sale donde lo dibujes.
const ELENCO={
 a:{lado:'der',piel:'#c98a5e',ropa:'#e9b53a',pant:'#2b4272',pelo:'mono',cpelo:'#3a1f18',pest:1,labio:'#c8505a'},
 b:{lado:'izq',piel:'#efbd92',ropa:'#5b7f8a',pant:'#4a4550',pelo:'corto',cpelo:'#7a4a2a',lentes:1,zap:'#fbf7ee',delantal:'#fbf7ee'}
};
// ---- 2 · COSAS de esta historia, dibujadas en 0,0 con forma() y linea()
const pan=()=>{forma('-120,40 -128,-10 -80,-58 0,-72 80,-58 128,-10 120,40 0,56','#d98f45',8);[-60,0,60].forEach(a=>linea(`${a-22},-38 ${a+4},-14 ${a+16},22`,9,{col:'#f4cf8e'}));linea('-96,-6 -70,-36 -30,-52',5,{col:'#f4cf8e'})};
const frasco=(f,o={})=>{const s=Math.sin(f/9)*6;forma('-70,-70! 70,-70! 78,90 60,104 -60,104 -78,90','#dcecef',8);forma(`-68,${-10+s} -30,${-26-s} 10,${-8+s} 40,${-24-s} 68,${-8+s} 72,88 56,98 -56,98 -72,88`,'#f6e6c4',5);
  ojo(-24,26,17,19,{mx:o.mx||0,my:o.my||0,piel:'#f6e6c4',r:9,cerr:parp(f,9)});ojo(24,26,17,19,{mx:o.mx||0,my:o.my||0,piel:'#f6e6c4',r:9,cerr:parp(f,9)});linea('-12,60 0,66 14,58',5);if(!o.sinTapa)forma('-80,-104! 80,-104! 80,-68! -80,-68!','#c8402f',7)};
// ---- 3 · POSES: K(quién, cuándo, brazo de adelante, brazo de atrás, cara, extras)
K('a',0,'dedo','rep',{lid:.2,ci:-.2,cd:.8});K('a',at(0,'compran'),'abierta','rep',{lid:.12,ci:.6,cd:.8});K('a',at(0,'adentro'),'pecho','rep',{b:'sonrisa',ci:.7,cd:.7});
K('b',0,'rep','cad',{b:'mueca',my:.3,lid:.3});K('b',at(0,'historia'),'rep','rep',{b:'normal',mx:.8,lid:.02,ci:1.1,cd:1.1});
K('b',ini(1),'hombros','hombros',{ci:1,cd:1,lid:.05});K('b',at(1,'lleva'),'dedo','cad',{lid:.3,ci:-.3,cd:.8});
K('a',ini(1),'rep','rep',{b:'mueca',lid:.38});K('a',ini(2),'alto','rep',{my:-.4,ci:.8,cd:.8});K('a',at(2,'tú'),'dedo','cad',{lid:.2,ci:-.2,cd:1});
K('b',ini(2),'rep','rep',{b:'O',my:-.4,ci:1,cd:1,lid:.02});K('b',at(2,'tú'),'pecho','rep',{b:'mueca',mx:.2,my:.2,lid:.3});
K('b',ini(3),'rep','cad',{mx:.1,my:.3,lid:.34,ci:.3,cd:.3});K('b',at(3,'vez'),'abierta','rep',{ci:.6,cd:.8});
K('a',ini(3),'rep','rep',{b:'sonrisa',lid:.24});K('a',ini(4),'dedo','rep',{ci:.7,cd:.9,lid:.08});K('a',at(4,'antes'),'abierta','rep',{ci:.4,cd:.9,lid:.14});K('a',at(4,'ahora'),'alto','alto',{ci:.9,cd:.9,lid:.05});
K('b',ini(4),'rep','rep',{b:'normal',lid:.06,ci:.8,cd:.8});K('b',at(4,'ninguno'),'pecho','rep',{b:'sonrisa',ci:.7,cd:.7});K('b',ini(5),'abierta','rep',{ci:.2,cd:1});
K('a',ini(5),'rep','cad',{b:'mueca',lid:.42,mx:0,my:0,ci:0,cd:0});K('a',ini(6),'abierta','rep',{ci:.6,cd:.8});K('a',at(6,'termina'),'dedo','rep',{ci:.4,cd:.9});
K('b',ini(6),'rep','rep',{b:'sonrisa',ci:.6,cd:.6});K('b',ini(7),'alto','alto',{b:'RISA',mx:.1,ci:.9,cd:.9,lid:.05});K('a',ini(7),'rep','cad',{b:'sonrisa',mx:0,my:0,lid:.2});
// ---- 4 · PLANOS: con(fondo, zoom, centro x, centro y, dibujo). Cada uno empieza en una palabra.
titulo([['NADIE'],['COMPRA TU',null,.6],['FOTO']],at(0,'compran'));
const espacio=(z,cx,cy,mas)=>con('espacio',z,cx,cy,f=>{const[a,b,r]=flota(f);if(mas)mas(f);grupo(540,1150,a,b+60,.92,r,()=>pareja(f))});
// GANCHO: la acción ya empezó. La foto del pan, enorme, y la gente le pasa de largo. Las dos personas que hablan entran después.
plano(0,con('plaza',1,540,900,f=>{en(560,1090,.94+f*.0006,-.03,()=>celu(430,()=>{x.fillStyle='#fae3d3';x.fillRect(-300,-560,600,1120);en(0,-40,1.45,0,pan);forma('0,250 -44,206 -40,168 -12,164 0,186 12,164 40,168 44,206','#c8402f',7)}));
  [[1,-170,7.5,0],[3,1010,-6.5,1]].forEach(([i,X0,v,q])=>en(X0+v*f,1010+Math.abs(Math.sin(f/4+q))*-16,1.5,0,()=>vecino(i,f,{cara:{b:'mueca',mx:v>0?.9:-.9,my:-.1,lid:.35}})))}));clima(0,'ritmo-suave');suena(0,'swish');suena(.35,'golpe',.4);
plano(at(0,'compran'),espacio(1.6,760,930));
plano(at(0,'historia'),con('espacio',1,540,900,f=>{const k=f-F(at(0,'historia'));en(540,860,2.4*pop(k),Math.sin(f/20)*.05,pan);[[-250,-250],[0,-340],[250,-250]].forEach(([a,b],i)=>{const q=sale(k-4-i*3,9);if(q>0)en(540+a*q,860+b*q,q,0,[()=>gente(0,40,.5,{v:5,pelo:'abuela',ropa:'#8a5fa8'}),()=>frasco(f),()=>libro()][i])})}));suena(at(0,'historia'),'pop');suena(at(0,'historia')+.3,'burbuja',.4);
plano(ini(1)-.05,espacio(1.75,330,930));plano(at(1,'lleva'),espacio(1.05,540,930,f=>{[['harina','#a35a3a',230],['agua','#3f7f95',570],['sal','#5f3f7a',860]].forEach(([p,c,X])=>{const k=f-F(at(1,p));if(k>=0)letra(p.toUpperCase(),X,470,96*pop(k),c,{borde:MUNDO.p,bw:20})})}));['harina','agua','sal'].forEach(p=>suena(at(1,p),'pop',.4));
const T2=ini(2)-.12;clima(T2,'ritmo');suena(T2,'swish');
plano(T2,con('noche',1,540,900,f=>pareja(f,{cerdo:{mx:.4,my:-.3}})));
plano(at(2,'masa'),con('noche',1.05,540,860,f=>{const k=f-F(at(2,'masa'));en(660,1010,2*pop(k),0,()=>frasco(f,{mx:-.6,my:-.3}));if(f/FPS>at(2,'abuela')-.05)gente(300,900,1.35,{v:5,pelo:'abuela',lentes:1,arrugas:1,ropa:'#8a5fa8',pelos:1,cara:{b:'sonrisa',mx:.7,my:.3,cerr:parp(f,4)},bAtras:AT.abierta,bAde:DE.rep})}));suena(at(2,'masa'),'golpe',.45);suena(at(2,'abuela'),'pop');
plano(at(2,'cuarenta'),con('noche',1.5,660,980,f=>{en(660,1010,2,0,()=>frasco(f,{my:-.6}));letra('40 AÑOS',660,690,120*pop(f-F(at(2,'cuarenta'))),'#b0432c',{borde:MUNDO.p,bw:24})}));suena(at(2,'cuarenta'),'golpe',.5);
plano(at(2,'tú'),con('noche',1.6,330,930,f=>pareja(f)));
plano(at(2,'noche'),con('sala',1,540,900,f=>{actor('b',340,820,1.35,f);en(740,1120,1.8,Math.sin(f/5)*.04,()=>{frasco(f,{sinTapa:1,mx:-.6,my:-.5});linea('78,20 130,10 128,-40',9)});cerdo(150,1235,.9,{v:4,mx:.6,my:-.3})}));suena(at(2,'noche'),'pop');suena(at(2,'mascota'),'burbuja');
clima(ini(3)-.1,'silencio');plano(ini(3)-.1,con('sala',1.6,330,930,f=>pareja(f)));
plano(at(3,'vacaciones'),con('alba',1,540,900,(f,k)=>{for(let i=0;i<5;i++){const X=1200-((k*26+i*330)%1500);plu(`${X},1330 ${X+140},1330`,14,'#b96a22')}plu('-260,1250 1340,1250',12,'#b96a22');grupo(540,1100,0,Math.sin(f/2)*5,1,0,()=>{en(500,1000,.8,0,()=>frasco(f,{mx:.6}));en(540,1130,2.1,0,taxi)});if(f/FPS>at(3,'cinturón'))en(800,560,1.9*pop(f-F(at(3,'cinturón'))),0,()=>{forma(elip(0,0,120,120),'#fffdf7',8);en(0,-6,.8,0,()=>{frasco(f,{my:-.3});linea('-76,-60 0,20 74,90',17,{col:'#3a3640',afina:false})})})}));suena(at(3,'vacaciones'),'swish',.6);suena(at(3,'cinturón'),'golpe',.5);
const T4=ini(4)-.1;clima(T4,'ritmo-alegre');plano(T4,con('sala',1.5,740,930,f=>pareja(f)));suena(T4,'swish',.4);
plano(at(4,'ahora'),con('alba',1,540,900,f=>{const k=f-F(at(4,'ahora'));[190,890].forEach((X,i)=>en(X,900+i*30,.85,0,()=>{x.globalAlpha=.45;pan();x.globalAlpha=1}));en(540,820,1.9*pop(k),0,pan);en(540,1190,1.3,0,()=>frasco(f,{my:-.8}));cerdo(200,1300,1,{v:4,mx:.6,my:-.6,brazos:'arriba',b:'RISA'})}));suena(at(4,'ahora'),'golpe',.45);
plano(at(4,'parece'),con('sala',1.6,330,930,f=>pareja(f)));
plano(ini(5)-.05,con('sala',1,540,930,f=>pareja(f,{cerdo:{mx:0,my:0,lid:.4}})));
plano(ini(6)-.05,con('sala',1.5,740,930,f=>pareja(f)));
plano(at(6,'esta'),con('noche',1,540,900,f=>{en(540,860,1,-.02,()=>celu(560,()=>{x.fillStyle='#fae3d3';x.fillRect(-300,-560,600,1120);actor('b',-80,-120,1.2,f,{cara:{b:Math.floor(f/3)%2?'A':'E'}});en(150,250,1.15,0,()=>frasco(f,{sinTapa:1,mx:-.5,my:-.4}));x.fillStyle='#d2301f';x.beginPath();x.arc(-210,-470,Math.floor(f/12)%2?16:12,0,7);x.fill()}));cerdo(950,1210,1.0,{v:4,mx:-.6,my:-.5})}));suena(at(6,'esta'),'papel');
plano(at(6,'termina'),con('sala',1.12,540,900,f=>pareja(f,{cerdo:{mx:.5,my:-.2}})));plano(at(6,'hora'),con('alba',1,540,900,f=>{const k=f-F(at(6,'hora'));en(540,800,pop(k),0,()=>{forma(elip(0,0,300,300),'#fffdf7',12);for(let i=0;i<12;i++){const a=i/12*6.283;linea([{x:Math.cos(a)*240,y:Math.sin(a)*240},{x:Math.cos(a)*270,y:Math.sin(a)*270}],10,{afina:false})}linea([{x:0,y:0},{x:Math.cos(k/9-1.57)*200,y:Math.sin(k/9-1.57)*200}],14);linea('0,0 -90,80',18)});en(540,1260,1.5,0,pan)}));suena(at(6,'hora'),'pop');
const T7=ini(7)-.1;window.SIN_SUBS=T7;plano(T7,con('sala',1,540,900,f=>{letra('Escribe',540,320,120,'#7a2a35',{g:-.02});const k=f-F(at(7,'PAN'));if(k>=0)letra('PAN',540,520,300*pop(k),'#c8402f',{borde:'#fff6e6',bw:30});grupo(540,1390,0,60,.95,0,()=>pareja(f,{cerdo:{mx:0,my:-.2,b:'RISA',brazos:'arriba',sobre(){en(0,-96,.55,0,pan)}}}))}));suena(at(7,'PAN'),'golpe',.6);suena(at(7,'guardo'),'pop');
arranca();
