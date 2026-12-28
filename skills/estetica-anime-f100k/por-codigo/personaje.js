// TU PERSONAJE. Cambia solo este archivo; el motor está en vendaval.html.
// PAL = colores de cada escena. piel/som = piel y su sombra · pelo/pelo2/borde/luz = pelo · saco/top = ropa · perla/centro = adorno
const PAL={
 cielo:{piel:'#a86a48',som:'#6b3a3c',ln:'#231312',pelo:'#7c2f22',pelo2:'#93402b',borde:'#c4704a',luz:'#f0a873',boca:'#43171f',lab:'#8e3f42',len:'#a04e50',dien:'#f0ead9',ojo:'#f3eee0',iris:'#3f5a34',saco:'#1f6a68',top:'#efdfc0',perla:'#ffd35c',centro:'#8a4a1c',lag:'#dcecf5'},
 rojo:{piel:'#a5623f',som:'#7a3a35',ln:'#2a0f22',pelo:'#5e1730',pelo2:'#76223a',borde:'#a8404a',luz:'#e2674f',boca:'#4d1230',lab:'#8c3340',len:'#e07a74',dien:'#fff4e2',ojo:'#fffaf0',iris:'#3f5a34',saco:'#12504f',top:'#f6e6c6',perla:'#fff1d0',centro:'#8a4a1c',lag:'#fff4e2'},
 tinta:{piel:'#fff',som:'#fff',ln:'#000',pelo:'#000',luz:'#000',boca:'#000',lab:'#fff',len:'#fff',dien:'#fff',ojo:'#fff',iris:'#000',saco:'#000',top:'#fff',perla:'#fff',centro:'#000',lag:'#fff'},
 viento_:{piel:'#a2604c',som:'#542f5c',ln:'#1a0f30',pelo:'#6a1838',pelo2:'#842543',borde:'#c04a56',luz:'#ff9a6a',boca:'#3a1038',lab:'#8f3a4e',len:'#e07a78',dien:'#fdeedb',ojo:'#fff4e2',iris:'#3a4a3a',saco:'#17305a',top:'#f3e2c4',perla:'#ffd98a',centro:'#5a2a3a',lag:'#d8f0ea'}};
const LUNARES=[];   // lunares o pecas: [[x,y],...] desde el centro de la cara; x negativa = lado izquierdo de la pantalla
const LARGO=.42;    // largo del pelo: 1 = largo, .4 = a la mandíbula
const IRIS=30;      // tamaño del iris: tiene que tocar los dos párpados
// Rasgos: cada fila lleva 4 dibujos (calma · pena · aprieta · grito) con la MISMA cantidad de puntos. Lo que no pongas usa el rasgo del motor.
const RASGOS={
 cara:['0,-372 112,-345 180,-240 196,-130 194,-60 206,20 197,112 176,204 116,296 58,332 0,337','0,-372 112,-345 180,-240 196,-130 194,-60 206,24 198,120 176,220 116,314 58,350 0,355','0,-360 112,-335 182,-230 197,-125 196,-55 214,24 210,118 190,208 118,286 60,316 0,319','0,-345 118,-322 192,-225 214,-120 212,-50 238,60 234,240 212,426 136,566 64,610 0,615'],
 ojo:['50,3 70,-30 104,-45 140,-36 164,-8! 138,10 106,17 74,14','50,3 68,-34 102,-49 138,-38 160,0! 136,18 104,24 72,17','52,-2 74,-12 104,-14 136,-10 160,-2! 134,4 104,5 74,3','40,-128 58,-172 104,-192 152,-174 174,-128 152,-88 106,-70 60,-88'],
 ceja:['36,-88 42,-114 116,-132 190,-104! 114,-106','32,-126 44,-146 114,-130 184,-86! 108,-102','24,-48! 32,-86 108,-98 188,-90! 104,-66','26,-222 38,-258 120,-272 194,-212! 114,-238'],
 parp:['60,-50 106,-64 154,-45','60,-57 104,-69 152,-49','66,-36 104,-42 150,-32','36,-196 100,-222 168,-198'],
 nariz:['32,106 44,122 31,137 10,131','34,106 46,121 33,136 10,131','36,90 46,104 34,117 10,111','18,-82 28,-98 38,-84 36,-68'],
 labA:['0,184 24,174 60,190 86,214!','0,175 38,166 80,189 107,246!','0,182 48,175 98,181 127,216!','0,-38 66,-26 121,52 149,220!'],
 labB:['84,214! 64,246 32,261 0,262','101,244! 77,270 38,272 0,272','121,216! 99,263 50,274 0,272','149,220! 131,400 76,512 0,540']};
// Adorno: se ve en la calma, se rompe en el grito y sus piezas rodean la luna del final
const petalo=(X,Y,L,G,a)=>[[-.5,0],[-.1,.5],[.42,.34],[.5,0],[.42,-.34],[-.1,-.5]].map(([u,v])=>({x:X+u*L*Math.cos(a)-v*G*Math.sin(a),y:Y+u*L*Math.sin(a)+v*G*Math.cos(a)}));
const ADORNO={delante:true, // delante = encima del pelo
 dibuja(o){const c=E.c,p=WR({x:-198,y:-176}),g=.06*Math.sin(o.t*1.1);for(let i=0;i<6;i++){const a=i*1.0472+.3+g;fo(petalo(p.x+Math.cos(a)*42,p.y+Math.sin(a)*42,66,46,a),c.perla,.7,{am:.4})}fo(elip(p.x,p.y,19,19,0,9),c.centro,.7,{am:.4})},
 origen:i=>[-330+60*Math.cos(i*2.4),-400+60*Math.sin(i*2.4)], // de dónde salen las piezas; sin esta línea salen del cuello
 suelta(X,Y,z,i,t){fo(petalo(X,Y,44*z,26*z,i*1.3+t*7*(i%2?1:-1)),E.c.perla,.8,{am:.5})},
 orbita(X,Y,z,a,i,n){forma(petalo(X,Y,z*3.1,z*1.9,a*1.6+i),'#ffd98a',{w:3,col:n,am:.6,s:i})}};
