import * as THREE from 'three';import {Engine} from './engine.js';import {U} from './materials.js';
const q=new URLSearchParams(location.search);
const E=new Engine(document.body,q.get('q')||'mittel','data/');window.E=E;
(async()=>{const W=E.world;await W.init(()=>{});W.reg={bern:{x:1000,z:300,r:6000}};E.ready=true;
const P=(q.get('p')||'0,650,900').split(',').map(Number),L=(q.get('l')||'0,540,0').split(',').map(Number);E.sky.time=+(q.get('t')||10.5);if(q.get('w')){E.sky.set(q.get('w'));E.sky.w={...E.sky.tw};U.snow.value=E.sky.w.snow;U.wet.value=E.sky.w.rain}
const p=new THREE.Vector3(...P);let n=0;const loop=()=>{E.origin(p);U.time.value+=.03;E.cam.position.copy(p);E.cam.up.set(0,1,0);E.world.g.updateMatrixWorld(true);E.cam.lookAt(new THREE.Vector3(...L).add(W.g.position));E.world.g.updateMatrixWorld(true);W.force=n<4;W.update(p,n++);E.sky.update(.01,p,E.cam);
if(q.get('fast')&&n%25&&!(W.queue.length===0&&n>120))W.pump();else E.render();window.S={n,q:W.queue.length,pend:W.pend.size,tris:E.R.info.render.triangles,calls:E.R.info.render.calls,ready:W.ready(p)};setTimeout(loop,8)};loop()})();
