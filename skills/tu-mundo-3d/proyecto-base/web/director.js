// Junta todo y dibuja el cuadro del segundo t. Los clips (clips/*.json) dicen qué pasa.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
import {Actor,inercia} from './actor.js';import {hazLugar} from './lugar.js';import {prepara} from './acciones.js';import {cl,sm,mix,rng} from './util.js';
const Q=new URLSearchParams(location.search),W=+Q.get('w')||1080,H=Math.round(W*16/9);
const [M,clip]=await Promise.all(['/mundo.json','/clip.json'].map(u=>fetch(u).then(r=>r.json())));if(clip.hora)M.hora=clip.hora;
const ren=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});ren.setSize(W,H);document.body.append(ren.domElement);
ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;ren.toneMapping=THREE.ACESFilmicToneMapping;
const esc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(30,W/H,.05,900),L=new GLTFLoader(),[gp,gl]=await Promise.all(['personaje','lugar'].map(n=>L.loadAsync(`/modelos/${n}.glb?${Date.now()}`)));
const lug=hazLugar(gl,M,esc,ren,W,H),h=lug.h,luz={...clip.luz};ren.toneMappingExposure=h.exp*(luz.brillo??1);
const C=new Actor(gp,.6*(luz.farol??1)*Math.max(.25,h.lamp));esc.add(C.r);
const A=prepara(clip,C.alto),T=A.T,suelo=x=>lug.alto(x,0),piso=x=>{const u=sm(1.0,2.95,x);return x<1||x>2.95?suelo(x):mix(suelo(1),suelo(2.95),u)}/* sin el hueco del arroyo: la cámara no se hunde */,pose=t=>A.pose(t,suelo),S=inercia(pose,T,lug.interior?.25:clip.viento??1);
// polvo de pisadas y caídas
const R=rng(5),polvo=[],nace=(t,x,n,f)=>{for(let i=0;i<n;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:lug.suave,transparent:true,depthWrite:false,color:lug.polvo})),a=R()*6.28,v=f*(.35+R()*.9);s.userData={t,x:x+(R()-.5)*.2,vx:Math.cos(a)*v,vz:Math.sin(a)*v*.7,vy:.12+R()*.42*f,l:.55+R()*.7,s:(.06+R()*.16)*(.6+f*.6)};esc.add(s);polvo.push(s)}};
const k=lug.interior?.35:1;for(const e of A.ev){if(e.que==='paso')nace(e.t,e.x-.05,Math.ceil(3*k),.22);if(e.que==='salta')nace(e.t,e.x,Math.ceil((e.chico?5:12)*k),.5);if(e.que==='cae')nace(e.t,e.x,Math.ceil((e.chico?8:40)*k),e.chico?.5:1.1)}
const mp=new Float32Array(240*3);for(let i=0;i<240;i++)mp.set([-6+R()*14,R()*3-.1,-2.2+R()*5],i*3);const mg=new THREE.BufferGeometry();mg.setAttribute('position',new THREE.BufferAttribute(mp,3));
const motas=new THREE.Points(mg,new THREE.PointsMaterial({color:h.estrellas>.5?0xffc98a:0xfff0cf,size:.014,map:lug.suave,transparent:true,opacity:.5,depthWrite:false,blending:THREE.AdditiveBlending}));esc.add(motas);
// ── CÁMARAS. Cada plano: {"desde":0,"plano":"sigue"} y si quieres cambia: "distancia","altura","lado","acerca" (cuánto entra), "mira" (altura a la que apunta)
const e=C.alto/.95,PLANOS={general:{f:34,distancia:7.6,altura:1.1,mira:1.30,lado:.5,acerca:.9},sigue:{f:34,distancia:6.3,altura:.80,mira:1.02,lado:.65,acerca:.8},medio:{f:32,distancia:4.7,altura:.75,mira:.80,lado:.35,acerca:.5},cerca:{f:28,distancia:2.75,altura:.74,mira:.70,lado:.16,acerca:.3},bajo:{f:36,distancia:4.4,altura:.20,mira:.95,lado:.5,acerca:.4},fijo:{f:35,distancia:7.0,altura:.70,mira:1.10,lado:.1,acerca:.7}};
const planos=(clip.planos?.length?clip.planos:[{desde:0,plano:'sigue'}]).map(p=>{if(!PLANOS[p.plano])throw Error(`No conozco el plano «${p.plano}». Usa: ${Object.keys(PLANOS).join(', ')}`);return{...PLANOS[p.plano],...p}}).sort((a,b)=>a.desde-b.desde);planos[0].desde=0;
const xs=(t,a)=>{let s=0;for(let i=-6;i<=6;i++)s+=pose(cl(t+i*a/6,0,T)).x;return s/13};
export function camara(t){const i=planos.findLastIndex(p=>t>=p.desde-1e-6),c=planos[i],fin=planos[i+1]?.desde??T,u=(t-c.desde)/(fin-c.desde),s=1-(1-u)**2,p=pose(t);let x;
  if(c.plano==='fijo'){const m=c.x??(pose(c.desde).x+pose(fin-.02).x)/2;x=mix(m,xs(cl(t,c.desde,fin),.5),.78)}else x=xs(cl(t,c.desde,fin),c.plano==='cerca'?.25:.45);
  const y=.28*Math.max(0,p.y-piso(p.x))*(c.plano==='cerca'?2:1),d=(c.distancia-c.acerca*s)*mix(1,e,.7)*(c.plano==='cerca'?Math.max(1,C.ancho/.31):1);return{p:[x+c.lado*Math.sign(Math.sin(p.giro)+.001),c.altura*e+y*.4+piso(x)*.6,d],m:[x+(c.plano==='sigue'?.22*Math.sin(p.giro):0),c.mira*e+y+piso(x)*.6,0],f:c.f}}
const comp=new EffectComposer(ren,new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4}));comp.setSize(W,H);comp.addPass(new RenderPass(esc,cam));
const bl=new UnrealBloomPass(new THREE.Vector2(W,H),h.bloom*(lug.interior?.6:1),.65,1.0);comp.addPass(bl);
const gr=new ShaderPass({uniforms:{tDiffuse:{value:null},t:{value:0},vin:{value:h.estrellas>.5?.55:.34},sat:{value:luz.color??1.12}},vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`uniform sampler2D tDiffuse;uniform float t,vin,sat;varying vec2 v;float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 void main(){vec3 c=texture2D(tDiffuse,v).rgb;float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,sat);vec2 q=(v-vec2(.5,.45))*vec2(.95,.85);c*=1.-smoothstep(.28,.78,length(q))*vin;c+=(h(floor(v*vec2(540.,960.))+fract(t)*91.)-.5)*.014*(.3+sqrt(max(l,0.)));gl_FragColor=vec4(max(c,0.),1.);}`});comp.addPass(gr);comp.addPass(new OutputPass());
window.cuadro=t=>{const p=pose(t),c=camara(t);C.poner(p,S(t));lug.mover(t);if(C.luz)C.luz.intensity=.6*(luz.farol??1)*Math.max(.25,h.lamp)*(1+.05*Math.sin(t*9)+.03*Math.sin(t*23.7));
  lug.llave.position.set(p.x+cl(c.p[0]-2.2-p.x,-1.6,.9),3.1,p.z+3.8);lug.llave.target.position.set(p.x+.1,.4+.8*Math.max(0,p.y),p.z);const cx=Math.round(c.m[0]*50)/50;lug.sol.target.position.set(cx,0,0);lug.sol.position.set(cx,0,0).addScaledVector(lug.dir,1.6);
  cam.fov=c.f;cam.position.set(...c.p);cam.lookAt(...c.m);cam.updateProjectionMatrix();
  for(const s of polvo){const u=s.userData,k=t-u.t;s.visible=k>0&&k<u.l;if(!s.visible)continue;const e=1-Math.exp(-k*3.2);s.position.set(u.x+u.vx*e*.6,.05+u.vy*e*.5+suelo(u.x),u.vz*e*.6);s.scale.setScalar(u.s*(1+2.4*e));s.material.opacity=.32*(1-k/u.l)**1.4}
  motas.position.set(.15*t,.05*Math.sin(t*.7),0);gr.uniforms.t.value=t;comp.render()};
window.jpg=async t=>{cuadro(t);const b=await new Promise(r=>ren.domElement.toBlob(r,'image/jpeg',.96)),u=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)};
const gx=ren.getContext(),di=gx.getExtension('WEBGL_debug_renderer_info');
window.datos={T,ev:A.ev,avisos:A.avisos,acciones:A.L.map(a=>({hace:a.hace,t0:a.t0,t1:a.t1})),lugar:M.lugar.tipo,hora:M.hora,tarjeta:di?gx.getParameter(di.UNMASKED_RENDERER_WEBGL):'',sonido:clip.sonido||{}};
if(Q.has('ver')){document.body.className='ver';const t0=performance.now();(function a(){cuadro(((performance.now()-t0)/1000)%T);requestAnimationFrame(a)})()}
window.listo=true;
