import * as THREE from 'three';import {Engine,QS} from './engine.js';import {U} from './materials.js';import {Input} from './input.js';import {Game} from './game.js';import {UI} from './ui.js';import {Missions,MISSIONS} from './missions.js';import {Audio} from './audio.js';import {loadHumans,PEDS} from './humans.js';import {buildLandmarks,streetFurniture} from './landmarks.js';import {carMats} from './carmodels.js';import {clamp} from './util.js';
const $=s=>document.querySelector(s);const q=new URLSearchParams(location.search);
const T=(E,N)=>{const f=Math.PI/180;return[E,N]};
const REG={bern:[-3584,-3584,19,19,430,425],luzern:[64000,-13312,7,8],zermatt:[23040,101888,4,6],genf:[-101888,79872,9,8],basel:[9216,-69632,8,9],zuerich:[80896,-49664,9,10],interlaken:[30720,28160,7,6],lausanne:[-64000,45568,8,8],lugano:[115712,101888,6,8],thun:[12800,20480,7,6]};
const C={zuerich:[83250,-47350],basel:[11290,-67330],luzern:[66130,-11620],genf:[-99750,82100],lausanne:[-61960,47350],interlaken:[31850,29500],zermatt:[24050,103300],lugano:[117150,104200],thun:[14600,22100]};
async function main(){
  let opt={};try{opt=JSON.parse(localStorage.getItem('bern.opt')||'{}')}catch{}
  const mob=matchMedia('(pointer:coarse)').matches;opt=Object.assign({q:mob?'niedrig':'mittel',vol:.8,sens:1},opt);if(q.get('q'))opt.q=q.get('q');if(!QS[opt.q])opt.q='mittel';
  const prog=p=>{$('#bar i').style.width=p*100+'%'};let E;try{E=new Engine($('#view'),opt.q,'data/')}catch(e){$('#msg').textContent='Dein Gerät unterstützt die nötige 3D-Grafik (WebGL 2) nicht.';throw e}
  const W=E.world;W.reg={};for(const k in REG){const[x,z,a,b,cx,cz]=REG[k];W.reg[k]={x:x+a*256,z:z+b*256,r:Math.max(a,b)*256*1.15,cx:cx??C[k][0],cz:cz??C[k][1]}}
  const audio=new Audio();audio.vol=opt.vol;E.inp=new Input(E.R.domElement);E.inp.sens=opt.sens;const G=new Game(E,audio);const ui=new UI(E,G,opt);const mis=ui.mis=new Missions(G,ui);
  await W.init(p=>prog(p*.45));await loadHumans('data/',['player','heldin','polizei',...PEDS]);prog(.6);
  streetFurniture(W);await W.loadRegion('bern');{const p=new THREE.Vector3(1050,560,330),br=W.regs.get('bern');let k=0;while(!br.full){E.origin(p);W.force=true;W.update(p,++k);prog(.6+.3*(br.prog||0));await new Promise(r=>setTimeout(r,16))}W.force=false}const lm=buildLandmarks(W);G.init();G.cam=new THREE.Vector3(716,560,346);
  if(G.s.weather)E.sky.set(G.s.weather);E.sky.w={...E.sky.w,...E.sky.tw};E.sky.time=G.s.time??10.4;E.sky.onThunder=()=>setTimeout(()=>audio.boom(260+Math.random()*300),900);
  const spot=new THREE.SpotLight(0xfff0d8,0,70,.55,.6,1.3);W.g.add(spot,spot.target);const PL=[0,1,2].map(()=>{const l=new THREE.PointLight(0xffc27a,0,26,1.6);W.g.add(l);return l});let lampT=0;
  // Startszene: Kameraflug über der Altstadt
  let state='title',t0=performance.now(),last=performance.now(),fr=0,acc=0,an=0,drs=1;const eye=new THREE.Vector3(),P=new THREE.Vector3();
  const look=(x,y,z,a,b,c)=>{E.cam.position.set(x,y,z);const m=new THREE.Matrix4().lookAt(new THREE.Vector3(x,y,z),new THREE.Vector3(a,b,c),new THREE.Vector3(0,1,0));E.cam.quaternion.setFromRotationMatrix(m);E.cam.fov=52};
  const step=dt=>{U.time.value+=dt;fr++;E.inp.poll();
    if(state==='title'){const t=(performance.now()-t0)/1000,a=t*.016+2.2;P.set(1050,W.height(1050,330)+20,330);look(1050+Math.cos(a)*720,760+Math.sin(t*.05)*20,330+Math.sin(a)*720,980,545,330);G.cam=E.cam.position.clone();P.copy(E.cam.position)}
    else if(!G.freeze){if(E.inp.took('KeyM'))ui.toggle(!ui.open,'karte');if(E.inp.took('Escape'))ui.toggle(true);if(!ui.open){G.update(dt);ui.frame(dt)}P.copy(G.me.car?G.me.car.p:G.me.p)}
    if(!G.freeze){E.origin(P);W.g.updateMatrixWorld(true);W.update(P,fr)}
    E.sky.update(dt,P,E.cam,G.s.stop||state==='title'||ui.open?0:.6);G.fx.update(dt,W.org,innerHeight*E.R.getPixelRatio()/2/Math.tan(E.cam.fov*Math.PI/360));lm.tick(E.sky.time%12,U.time.value);const N=U.night.value;W.lampGlow.opacity=N*.9;W.lampPool.opacity=N*.34;W.lampPool.visible=N>.02;E.R.toneMappingExposure=.92+N*.75;if(N>.05&&--lampT<0){lampT=12;const L=[];for(const r of W.regs.values())if(r.full)for(const c of r.ch.values())if(c.lamps&&c.d<250){const X=r.x0+c.i*512-P.x,Z=r.z0+c.j*512-P.z;for(let i=0;i<c.lamps.length;i+=3){const d=Math.hypot(c.lamps[i]+X,c.lamps[i+2]+Z);if(d<45)L.push([d,c.lamps[i]+X+P.x,c.lamps[i+1],c.lamps[i+2]+Z+P.z])}}L.sort((a,b)=>a[0]-b[0]);PL.forEach((l,i)=>{if(L[i]){l.position.set(L[i][1],L[i][2]-.4,L[i][3]);l.userData.on=1}else l.userData.on=0})}for(const l of PL)l.intensity=N*(l.userData.on?95:0);const cm=carMats();if(cm.head)cm.head.emissiveIntensity=.15+N*5;if(cm.tail)cm.tail.emissiveIntensity=.25+N*2.2;
    const v=G.me&&G.me.car;if(v&&v.kind==='car'&&N>.3){const s=Math.sin(v.yaw),c=Math.cos(v.yaw);spot.intensity=260*N;spot.position.set(v.p.x+s*v.S.L*.5,v.p.y+.75,v.p.z+c*v.S.L*.5);spot.target.position.set(v.p.x+s*22,v.p.y-.6,v.p.z+c*22)}else spot.intensity=0;
    const h=E.sky.time|0;if(state==='play'&&h!==step.h){if(step.h!=null&&G.pos){const d=Math.hypot(G.pos.x-700,G.pos.z-347);if(d<900)for(let i=0;i<(h%12||12);i++)setTimeout(()=>audio.on&&audio.bell(.35/(1+d/90)),i*1500)}step.h=h}
    E.near=G.fp?.06:.2;W.g.updateMatrixWorld(true);if(!window.NR)E.render();E.inp.end()};
  const loop=()=>{requestAnimationFrame(loop);const n=performance.now(),dt=clamp((n-last)/1000,.001,.05);const raw=n-last;last=n;if(document.hidden||window.PAUSE)return;step(dt);
    acc+=Math.min(raw,120);if(++an===50){const ms=acc/50;acc=an=0;if(state==='play'&&!opt.fix){const o=drs;if(ms>27)drs=Math.max(.55,drs*.88);else if(ms<17.5)drs=Math.min(1,drs*1.05);if(Math.abs(o-drs)>.01){E.R.setPixelRatio(Math.min(devicePixelRatio,E.Q.px)*drs)}}window.FPS=1000/ms}};
  window.D={MI:MISSIONS,E,G,W,ui,mis,U,THREE,step,opt,get state(){return state}};
  // Vorladen bis Startbild steht
  const w0=performance.now();await new Promise(r=>{const f=()=>{P.set(1050,560,330);E.origin(P);W.force=true;W.update(P,++fr);prog(.9+.1*clamp((performance.now()-w0)/9000,0,1));if(W.ready(P)&&fr>12||performance.now()-w0>30000)r();else setTimeout(f,16)};f()});W.force=false;
  prog(1);$('#boot').classList.add('ready');if(!q.has('manual'))loop();
  const start=async cont=>{audio.start();audio.setVol(opt.vol);audio.resume();$('#boot').classList.add('gone');setTimeout(()=>$('#boot').remove(),700);const s=G.s.pos;await G.teleport(cont&&s?s[0]:724,cont&&s?s[1]:352,{snap:true});G.cy=G.me.yaw=cont&&s?0:-1.45;state='play';document.body.classList.add('play');ui.live=true;ui.stars();ui.gun();E.inp.on=true;if(!E.inp.touch)E.inp.reqLock();mis.markers();G.bearsInit();if(!cont)ui.big('Bern','Grüessech! Die ganze Schweiz gehört dir.');setTimeout(()=>ui.toast(E.inp.touch?'Links laufen, rechts umsehen. Karte oben links antippen.':'WASD laufen, Maus umsehen, F einsteigen, M Karte, Esc Menü',7),cont?300:4300)};
  G.setWay=(x,z,m)=>{G.way=x==null?null:{x,z,m};if(G.way)ui.reroute()};
  $('#go').onclick=()=>{G.s.pos=null;start(false)};if(G.s.pos){$('#cont').hidden=false;$('#cont').onclick=()=>start(true)}window.START=start;
  E.inp.onUnlock=()=>{if(state==='play'&&!ui.open&&!G.freeze)ui.toggle(true)};E.R.domElement.addEventListener('click',()=>{if(state==='play'&&!ui.open&&!E.inp.touch&&!E.inp.lock)E.inp.reqLock()});
  addEventListener('keydown',e=>{if(ui.open&&(e.code==='KeyM'||e.code==='Escape')&&!e.repeat){e.preventDefault();e.stopImmediatePropagation();setTimeout(()=>ui.toggle(false),0)}},true);
  setInterval(()=>state==='play'&&!G.freeze&&!G.dead&&G.save(),15000);document.addEventListener('visibilitychange',()=>{if(document.hidden){if(state==='play'){G.save();ui.toggle(true)}audio.c?.suspend?.()}else audio.resume()});
}
main().catch(e=>{console.error(e);const m=$('#msg');if(m&&!m.textContent)m.textContent='Laden fehlgeschlagen: '+(e.message||e)});
