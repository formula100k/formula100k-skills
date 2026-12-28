// lib2: línea y color comparten el mismo borde. El temblor es un CAMPO del plano (depende de x,y y del dibujo),
// así un borde usado por dos zonas se mueve igual en las dos y nunca queda hueco ni derrame.
let DIB=1,AMP=1;                       // DIB = número de dibujo (cambia a doses o treses)
const h2=(i,j,s)=>{const v=Math.sin(i*127.1+j*311.7+s*74.7)*43758.5453;return v-Math.floor(v)};
const n2=(X,Y,s)=>{const i=Math.floor(X),j=Math.floor(Y),f=X-i,g=Y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return((h2(i,j,s)*(1-u)+h2(i+1,j,s)*u)*(1-v)+(h2(i,j+1,s)*(1-u)+h2(i+1,j+1,s)*u)*v)*2-1};
const temblor=(X,Y)=>[X+AMP*(2.6*n2(X/64,Y/64,DIB*2)+1.1*n2(X/17,Y/17,DIB*2+50)),Y+AMP*(2.6*n2(X/64,Y/64,DIB*2+1)+1.1*n2(X/17,Y/17,DIB*2+51))];
const inv=q=>[...q].reverse();
// borde: puntos → polilínea ya en el lienzo (map = colocación del personaje). Se calcula UNA vez y se reusa.
const borde=(p,map=(a,b)=>[a,b],ten=.42)=>curva(P(p).map(q=>{const[a,b]=map(q.x,q.y);return{x:a,y:b,e:q.e}}),false,ten).map(q=>temblor(q[0],q[1]));
const cerrado=(p,map=(a,b)=>[a,b],ten=.42)=>{const o=curva(P(p).map(q=>{const[a,b]=map(q.x,q.y);return{x:a,y:b,e:q.e}}),true,ten).map(q=>temblor(q[0],q[1]));o.push(o[0]);return o};
let MODO='todo';                       // 'todo' | 'relleno' | 'tinta' (los dos últimos: prueba de fugas)
function pinta(col,...bs){if(MODO==='tinta')return;ruta(bs.flat());x.closePath();x.fillStyle=col;x.fill()}
// formas que van sin línea a propósito (cejas, barba, iris, dientes): no entran en la prueba de fugas
const suelto=(col,...bs)=>MODO==='relleno'||pinta(col,...bs);
function dentro(bs,f){x.save();ruta(bs.flat());x.closePath();x.clip();f();x.restore()}
function tinta(q,w=3.4,o={}){if(MODO==='relleno')return;pluma(q,{w,am:0,s:Math.floor(q[0][0]+q[0][1]*3)%997,var:.34,col:TINTA,...o})}
let TINTA='#3a2320';
// cuña: sombra negra de forma, sin línea propia
const cuna=(p,map,col=TINTA)=>{if(MODO!=='relleno'){const q=cerrado(p,map,.3);ruta(q);x.closePath();x.fillStyle=col;x.fill()}};
