import * as THREE from 'three';import {World} from './world.js';import {Sky} from './sky.js';import {U} from './materials.js';
export const QS={
 niedrig:{sat:2048,px:1,shadow:1024,shadowR:70,workers:1,aniso:2,trees:90,near:70,build:1200,full:520,paint:1024,bill:1400,cell:2200,forest:17,tiles:9000,lod:1.0,rain:900,peds:14,cars:9,park:4},
 mittel:{sat:4096,px:1.5,shadow:2048,shadowR:110,workers:2,aniso:4,trees:170,near:90,build:2600,full:1000,paint:2048,bill:2200,cell:3200,forest:14,tiles:13000,lod:1.3,rain:1600,peds:26,cars:15,park:8},
 hoch:{sat:4096,px:2,shadow:4096,shadowR:190,workers:2,aniso:8,trees:340,near:125,build:5200,full:1500,paint:4096,bill:3800,cell:5000,forest:12,tiles:17000,lod:1.7,rain:2600,peds:40,cars:24,park:14}};
export class Engine{
  constructor(el,q,base){const Q=this.Q=QS[q];const R=this.R=new THREE.WebGLRenderer({antialias:true,powerPreference:'high-performance',stencil:false});R.setPixelRatio(Math.min(devicePixelRatio,Q.px));R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.92;R.autoClear=false;R.info.autoReset=false;el.appendChild(R.domElement);
    this.scene=new THREE.Scene();this.world=new World(R,Q,base);this.scene.add(this.world.g);this.cam=new THREE.PerspectiveCamera(62,1,.25,400);this.world.g.add(this.cam);this.sky=new Sky(R,this.scene,this.world.g,Q);U.near.value=Q.near;this.fr=0;this.size();addEventListener('resize',()=>this.size())}
  size(){const w=innerWidth,h=innerHeight;this.R.setSize(w,h);this.cam.aspect=w/h;this.cam.updateProjectionMatrix()}
  origin(p){const o=this.world.org;if(Math.hypot(p.x-o.x,p.z-o.z)>1500||this.fr===0){o.set(Math.round(p.x/1024)*1024,0,Math.round(p.z/1024)*1024);this.world.g.position.set(-o.x,0,-o.z)}}
  render(){const{R,cam,scene}=this;this.fr++;R.info.reset();R.clear();cam.near=300;cam.far=300000;cam.updateProjectionMatrix();R.shadowMap.autoUpdate=true;this.sky.m.visible=true;const rv=this.sky.rain.visible;this.sky.rain.visible=false;R.render(scene,cam);
    R.clearDepth();R.shadowMap.autoUpdate=false;this.sky.m.visible=false;this.sky.rain.visible=rv;cam.near=this.near||.2;cam.far=330;cam.updateProjectionMatrix();R.render(scene,cam);this.sky.m.visible=true}
}
