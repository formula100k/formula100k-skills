// Cuerpo del personaje: recibe una pose y la inercia de lo que cuelga. No hace falta tocarlo.
import * as THREE from 'three';
import {cl} from './util.js';
const CADERA=.24,BRAZO=.185;
export class Actor{
  constructor(gltf,fuerzaMano){
    const r=gltf.scene.getObjectByName('personaje'),n=k=>r.getObjectByName(k);this.r=new THREE.Group();
    this.t=n('cuerpo');this.ojos=n('ojos');this.bL=n('brazoL');this.bR=n('brazoR');this.patas=[0,1,2,3].map(i=>n('pata'+i)).filter(Boolean);
    this.alto=n('medida_alto').position.y;this.ancho=n('medida_ancho').position.y;this.ojoX=this.ojos.position.x;this.ojoY=this.ojos.position.y;this.mano=null;this.sueltos=[];
    r.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true;const m=/^(pendulo|resorte_corto|resorte|mano)(_(.*))?$/.exec(o.name);if(!m)return;
      if(/mano/.test(o.name))this.mano=o;if(m[1]!=='mano')this.sueltos.push({o,tipo:m[1],lado:/orejaL$/.test(o.name)?-1:/orejaR$/.test(o.name)?1:0})});
    this.r.add(this.t,...this.patas);if(this.mano){this.r.add(this.mano);const f=this.mano.getObjectByName('foco_mano');
      if(f){this.mano.traverse(o=>o.castShadow=false);const l=this.luz=new THREE.PointLight(0xffb566,fuerzaMano,12,1.8);l.position.copy(f.position);l.castShadow=true;l.shadow.mapSize.set(1024,1024);l.shadow.bias=-.004;l.shadow.normalBias=.02;l.shadow.radius=5;l.shadow.camera.near=.05;this.mano.add(l)}}
  }
  poner(p,s){
    this.r.position.set(p.x,p.y,p.z);this.r.rotation.y=p.giro;const q=p.sq;
    this.t.scale.set(1/Math.sqrt(q),q,1/Math.sqrt(q));this.t.position.y=CADERA*p.pata;this.t.rotation.set(p.incl,p.torso||0,p.lado,'YXZ');
    const n=this.patas.length;this.patas.forEach((o,i)=>{const par=n===2?i:(i+(i>1?1:0))%2,f=p.paso+par*Math.PI;o.rotation.x=-Math.sin(f)*p.amp+(p.patasX?p.patasX[par]:0);o.position.y=CADERA*p.pata+Math.max(0,Math.cos(f))*p.amp*.10;o.scale.y=p.pata});
    // brazos: abre = separarse del cuerpo (1.57 = en cruz, 2.6 = arriba) · va = balanceo adelante/atrás
    this.bL.rotation.set(-p.vaL,0,-p.bL,'XYZ');this.bR.rotation.set(-p.vaR,0,p.bR,'XYZ');
    this.ojos.scale.y=p.parp;this.ojos.position.x=this.ojoX+p.ojoX*.05;this.ojos.position.y=this.ojoY+p.ojoY*.04;
    if(this.mano){this.t.updateMatrix();this.bL.updateMatrix();this.mano.position.copy(new THREE.Vector3(0,-BRAZO,.02).applyMatrix4(this.bL.matrix).applyMatrix4(this.t.matrix))}
    for(const {o,tipo,lado} of this.sueltos){const a=s?s[tipo]:[0,0];
      if(tipo==='pendulo'){const cuerpo=o===this.mano?0:p.incl*.8;o.rotation.set(a[0]-cuerpo,0,lado<0?Math.min(.04,a[1]-.05):lado>0?Math.max(-.04,a[1]+.05):a[1])}
      else o.rotation.set(-a[0],0,-a[1]+lado*(-.05))}
  }
}
// Inercia: se simula una sola vez toda la toma a 240 Hz, así cualquier cuadro da siempre lo mismo.
export const CUELGA={pendulo:{w2:40,am:1.6,g:2.4,grav:.8,viento:.5,max:1.1},resorte:{w2:120,am:5,g:2.6,grav:0,viento:1,max:.6},resorte_corto:{w2:240,am:9,g:3,grav:0,viento:.8,max:.35}};
export function inercia(pose,T,viento=1,cfg=CUELGA){
  const H=240,N=Math.ceil(T*H)+2,dt=1/H,out={},P=[];for(let i=-2;i<N+2;i++){const p=pose(Math.max(0,i*dt));P.push([p.x,p.y+p.sq*.5,p.z,p.giro])}
  for(const [k,c] of Object.entries(cfg)){let a=0,va=0,b=0,vb=0;const A=[];
    for(let i=0;i<N;i++){const j=i+2,p=P[j],d=n=>cl((P[Math.min(P.length-1,j+2)][n]-2*p[n]+P[j-2][n])/(4*dt*dt),-30,30),ax=d(0),ay=d(1),az=d(2),g=p[3],af=ax*Math.sin(g)+az*Math.cos(g),as=ax*Math.cos(g)-az*Math.sin(g),w=c.w2*(1+cl(ay/9.8,-1.05,2)*c.grav),v=viento*c.viento*(Math.sin(i*dt*1.7)+.6*Math.sin(i*dt*2.9+1));
      va+=(-w*Math.sin(a)-c.am*va+af*c.g+v)*dt;vb+=(-w*Math.sin(b)-c.am*vb-as*c.g+v*.6)*dt;a=cl(a+va*dt,-c.max,c.max);b=cl(b+vb*dt,-c.max,c.max);A.push([a,b])}out[k]=A}
  return t=>{const i=cl(Math.round(t*H),0,N-1),s={};for(const k in out)s[k]=out[k][i];return s};
}
