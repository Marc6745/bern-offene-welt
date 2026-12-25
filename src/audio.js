import {clamp,lerp} from './util.js';
export class Audio{constructor(){this.on=false;this.vol=.8;this.st=0}
  start(){if(this.on)return;const A=window.AudioContext||window.webkitAudioContext;if(!A)return;const c=this.c=new A();this.on=true;this.m=c.createGain();this.m.gain.value=this.vol;const k=c.createDynamicsCompressor();this.m.connect(k);k.connect(c.destination);const n=c.sampleRate*2,b=this.nb=c.createBuffer(1,n,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1;
    const loop=(type,f,q=1)=>{const s=c.createBufferSource();s.buffer=b;s.loop=true;const fl=c.createBiquadFilter();fl.type=type;fl.frequency.value=f;fl.Q.value=q;const g=c.createGain();g.gain.value=0;s.connect(fl);fl.connect(g);g.connect(this.m);s.start();return{g:g.gain,f:fl.frequency}};
    this.wind=loop('bandpass',420,.6);this.city=loop('lowpass',170);this.rain=loop('highpass',2400,.3);this.jet=loop('bandpass',900,.7);this.tire=loop('bandpass',1500,3);
    const e=this.e={o:[],g:c.createGain(),f:c.createBiquadFilter()};e.f.type='lowpass';e.f.frequency.value=500;e.g.gain.value=0;for(const[t,k]of[['sawtooth',1],['square',.5],['sawtooth',2.01]]){const o=c.createOscillator(),g=c.createGain();o.type=t;g.gain.value=k===1?.5:.25;o.connect(g);g.connect(e.f);o.start();e.o.push([o,k])}e.f.connect(e.g);e.g.connect(this.m);
    const s=this.s={o:c.createOscillator(),g:c.createGain()};s.o.type='triangle';s.g.gain.value=0;s.o.connect(s.g);s.g.connect(this.m);s.o.start();this.rg=c.createGain();this.rg.gain.value=.32;this.rg.connect(this.m);this.nt=c.currentTime;this.stp=0}
  resume(){this.c?.resume()}
  setVol(v){this.vol=v;if(this.on)this.m.gain.value=v}
  burst(f,dur,vol,type='lowpass',f2=f*.2,q=1){if(!this.on||vol<.004)return;const c=this.c,t=c.currentTime,s=c.createBufferSource();s.buffer=this.nb;const fl=c.createBiquadFilter(),g=c.createGain();fl.type=type;fl.Q.value=q;fl.frequency.setValueAtTime(f,t);fl.frequency.exponentialRampToValueAtTime(Math.max(30,f2),t+dur);g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0008,t+dur);s.connect(fl);fl.connect(g);g.connect(this.m);s.start(t,Math.random());s.stop(t+dur)}
  tone(f,dur,vol,type='sine',f2=f,at=0,out=this.m){if(!this.on||vol<.003)return;const c=this.c,t=at||c.currentTime,o=c.createOscillator(),g=c.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f2!==f)o.frequency.exponentialRampToValueAtTime(f2,t+dur);g.gain.setValueAtTime(0.0001,t);g.gain.linearRampToValueAtTime(vol,t+Math.min(.02,dur*.2));g.gain.exponentialRampToValueAtTime(.0006,t+dur);o.connect(g);g.connect(out);o.start(t);o.stop(t+dur+.02)}
  shot(k,d=0){const v=1/(1+d/35);({pistole:()=>{this.burst(3800,.16,.7*v);this.tone(190,.09,.4*v,'square',60)},mp:()=>this.burst(4200,.1,.5*v),sturm:()=>{this.burst(3200,.2,.75*v);this.tone(130,.1,.4*v,'square',45)},schrot:()=>{this.burst(2200,.42,1*v);this.tone(90,.2,.6*v,'square',35)},sniper:()=>{this.burst(2600,.8,1.1*v);this.tone(80,.3,.6*v,'square',30)},rakete:()=>this.burst(900,1,.8*v,'bandpass',300),faust:()=>this.burst(500,.09,.35*v)}[k]||(()=>{}))()}
  boom(d=0){const v=1/(1+d/90);this.burst(900,1.9,1.4*v,'lowpass',40);this.tone(70,1,1*v,'sine',24)}
  crash(v){this.burst(2400,.35,clamp(v,.05,.8),'bandpass',400,.7);this.tone(120,.14,clamp(v*.6,0,.5),'square',50)}
  ui(ok=1){this.tone(ok?660:240,.09,.12,'sine',ok?880:180)}
  cash(){this.tone(990,.09,.15);setTimeout(()=>this.tone(1320,.2,.15),80)}
  win(){[523,659,784,1047].forEach((f,i)=>setTimeout(()=>this.tone(f,.5,.16,'triangle'),i*130))}
  bell(v){for(const[k,g]of[[1,.5],[2.02,.3],[2.76,.2],[5.4,.08]])this.tone(196*k,4.5/k**.3,g*v)}
  step(run){this.burst(run?520:380,.07,run?.13:.07,'bandpass',200)}
  set(p,v,t=.08){p.setTargetAtTime(v,this.c.currentTime,t)}
  frame(s){if(!this.on)return;const S=(p,v,t)=>this.set(p,v,t);S(this.wind.g,clamp(s.wind,0,.5));S(this.wind.f,300+s.wind*1400);S(this.city.g,s.city);S(this.rain.g,s.rain*.12);S(this.jet.g,s.jet||0);S(this.jet.f,500+(s.jet||0)*2600);S(this.tire.g,s.tire||0);for(const[o,k]of this.e.o)S(o.frequency,s.eng*k,.05);S(this.e.g.gain,s.engV||0);S(this.e.f.frequency,250+s.eng*5);const t=performance.now()/1000;S(this.s.o.frequency,s.siren?(t%1.1<.55?435:580):435,.01);S(this.s.g.gain,s.siren||0,.05);
    if(Math.random()<s.birds*.02)for(let i=0;i<3;i++)setTimeout(()=>this.tone(2600+Math.random()*1800,.09,.02,'sine',3000+Math.random()*1500),i*110);this.radio(s.radio||0)}
  // Radio: kleine generative Musik, alles selbst erzeugt
  radio(st){if(!st){this.nt=this.c.currentTime+.05;return}const B=[0,122,84,96][st],q=60/B/4;while(this.nt<this.c.currentTime+.18){const n=this.stp++,b=n%16,bar=(n>>4)%4,t=this.nt,R=this.rg;const f=(s)=>220*Math.pow(2,s/12);
      const nz=(fr,d,v)=>{const c=this.c,s=c.createBufferSource(),fl=c.createBiquadFilter(),g=c.createGain();s.buffer=this.nb;fl.type='highpass';fl.frequency.value=fr;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(fl);fl.connect(g);g.connect(R);s.start(t,Math.random());s.stop(t+d)};
      if(st===1){if(b%4===0)this.tone(150,.22,.9,'sine',42,t,R);if(b%4===2)nz(7000,.05,.25);if(b===4||b===12)nz(1800,.14,.35);const c=[0,-4,3,-2][bar];if([0,3,6,10,14].includes(b))this.tone(f(c-24),.17,.35,'sawtooth',f(c-24),t,R);if(b%2===0)this.tone(f(c+[0,7,12,15,12,7,3,7][b/2]),.13,.11,'square',f(c),t,R)}
      if(st===2){if(b===0||b===7)this.tone(120,.25,.7,'sine',45,t,R);if(b===4||b===12)nz(1500,.18,.28);if(b%2===0)nz(8000,.04,.1);const C=[[0,3,7,10],[5,8,12,15],[-2,2,5,9],[3,7,10,14]][bar];if(b===0||b===10)C.forEach(s=>this.tone(f(s),1.1,.09,'triangle',f(s),t,R));if(b%4===0)this.tone(f(C[0]-24),.35,.32,'sine',f(C[0]-24),t,R)}
      if(st===3){const c=[0,5,7,0][bar];if(b%8===0)this.tone(f(c-24),.3,.4,'triangle',f(c-24),t,R);if(b%8===4)[0,4,7].forEach(s=>this.tone(f(c+s),.16,.11,'sawtooth',f(c+s),t,R));const m=[12,16,19,16,14,17,21,19];if(b%2===0&&(n*7)%5!==0)this.tone(f(c+m[(b/2+bar*3)%8]),.24,.13,'sawtooth',f(c+m[(b/2+bar*3)%8]),t,R)}
      this.nt+=q}}
}
export const STATIONS=['Radio aus','Radio Aare Beat','Lauben Lo-Fi','Ländler Express'];
