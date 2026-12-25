import * as THREE from 'three';import {rng,hash} from './util.js';
export const U={night:{value:0},time:{value:0},sun:{value:new THREE.Vector3(0,1,0)},wet:{value:0},snow:{value:0},org:{value:new THREE.Vector3()},cam:{value:new THREE.Vector3()},rect:{value:[new THREE.Vector4(0,0,0,0),new THREE.Vector4(0,0,0,0)]},near:{value:110}};
const S=512;
function cv(w=S,h=w){const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d',{willReadFrequently:true})]}
// RGBA-Kodierung: a=255 Wand (einfärbbar) · a=170 fest · a=20 Glas
function layer(draw){const[c,x]=cv(),[a,y]=cv();x.fillStyle='#fff';x.fillRect(0,0,S,S);y.fillStyle='#fff';y.fillRect(0,0,S,S);const r=rng(draw.length*77+layer.n++*131);
  const A=(m,f)=>{y.fillStyle=m;f(y)};const o={x,r,
    noise(n,al,s=3){for(let i=0;i<n;i++){const v=r()*255|0;x.fillStyle=`rgba(${v},${v},${v*.95|0},${al})`;const q=s*(.5+r()*2);x.fillRect(r()*S,r()*S,q*2,q)}},
    rect(X,Y,W,H,col,kind){x.fillStyle=col;x.fillRect(X,Y,W,H);A(kind==='g'?'#141414':kind==='w'?'#fff':'#aaa',q=>q.fillRect(X,Y,W,H))},
    glass(X,Y,W,H,nx=2,ny=3,fr='#f2efe6',cur=true){this.rect(X,Y,W,H,fr);const b=W*.055,cw=(W-b*(nx+1))/nx,ch=(H-b*(ny+1))/ny;for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const gx=X+b+i*(cw+b),gy=Y+b+j*(ch+b);const g=x.createLinearGradient(gx,gy,gx,gy+ch);g.addColorStop(0,'#39424a');g.addColorStop(1,'#1f262b');this.rect(gx,gy,cw,ch,g,'g')}
      if(cur&&r()<.6){x.globalAlpha=.5;x.fillStyle='#d8d2c6';x.fillRect(X+b,Y+b,W*.16,H-2*b);x.fillRect(X+W-b-W*.16,Y+b,W*.16,H-2*b);x.globalAlpha=1}
      x.fillStyle='rgba(0,0,0,.35)';x.fillRect(X,Y,W,H*.05);x.fillRect(X,Y,W*.04,H)},
    shade(X,Y,W,H,al){x.fillStyle=`rgba(0,0,0,${al})`;x.fillRect(X,Y,W,H)}};
  draw(o);const d=x.getImageData(0,0,S,S),e=y.getImageData(0,0,S,S).data;for(let i=0;i<S*S;i++)d.data[4*i+3]=e[4*i];return d.data}
layer.n=0;
const B=128,F=256; // Fensterachse, Geschoss (px)
const each=(f)=>{for(let j=0;j<2;j++)for(let i=0;i<4;i++)f(i*B,j*F,i,j)};
const LAY=[
 o=>{o.noise(2600,.035)}, //0 Putz
 o=>{ // 1 Altstadt: Sandstein-Quader, hohe Fenster, Gesims
  o.noise(5000,.05);o.x.strokeStyle='rgba(60,60,45,.16)';for(let y=0;y<S;y+=32)for(let x=(y/32%2)*32;x<S;x+=64)o.x.strokeRect(x,y,64,32);
  each((X,Y)=>{o.rect(X+28,Y+42,72,166,'#cfc9b4','w');o.shade(X+34,Y+48,60,4,.4);o.glass(X+36,Y+50,56,146,2,4,'#e9e6dc');o.rect(X+24,Y+200,80,11,'#d9d3be','w');o.shade(X+24,Y+211,80,5,.35);o.rect(X+26,Y+34,76,9,'#d5cfba','w');o.shade(X+26,Y+43,76,3,.3);if(o.r()<.5){for(let k=0;k<7;k++){o.x.fillStyle=['#c03a34','#d85a4a','#4f7a36','#3f6a2e'][o.r()*4|0];o.x.beginPath();o.x.arc(X+38+k*9,Y+192+o.r()*6,7,0,7);o.x.fill()}}});
  for(const y of[0,F]){o.rect(0,y+244,S,8,'#dad4c0','w');o.shade(0,y+252,S,4,.3)}},
 o=>{ // 2 Lauben: Arkadenbögen
  o.noise(5000,.05);const x=o.x;for(const Y of[0,F])for(const X of[0,256]){const g=x.createLinearGradient(0,Y+40,0,Y+F);g.addColorStop(0,'#15120e');g.addColorStop(.55,'#3a3024');g.addColorStop(1,'#57493a');const arch=(e,p)=>{p.beginPath();p.moveTo(X+34-e,Y+F);p.lineTo(X+34-e,Y+130);p.quadraticCurveTo(X+38,Y+40-e,X+128,Y+38-e);p.quadraticCurveTo(X+218,Y+40-e,X+222+e,Y+130);p.lineTo(X+222+e,Y+F);p.closePath()};
    arch(12,x);x.fillStyle='#d2ccb6';x.fill();arch(0,x);x.fillStyle=g;x.fill();x.save();arch(0,x);x.clip();x.fillStyle='#ffd98a';x.globalAlpha=.75;x.fillRect(X+62,Y+128,54,78);x.fillRect(X+142,Y+128,54,78);x.globalAlpha=1;x.fillStyle='#241c15';x.fillRect(X+118,Y+110,20,146);x.fillStyle='rgba(0,0,0,.35)';x.fillRect(X+30,Y+36,200,58);x.restore();o.rect(X+62,Y+128,54,78,x.fillStyle='#3c2f20','g');o.rect(X+142,Y+128,54,78,'#3c2f20','g');o.rect(X+118,Y+112,20,144,'#2a2018');o.shade(X+0,Y+F-10,34,10,.25)}},
 o=>{ // 3 Blockrand 1900 mit Läden
  o.noise(2600,.03);each((X,Y,i,j)=>{o.rect(X+30,Y+52,68,146,'#d9d2c2');o.glass(X+36,Y+58,56,132,2,3);for(const s of[4,100]){o.rect(X+s,Y+54,25,140,'#5b6f5a');for(let k=0;k<17;k++)o.shade(X+s+3,Y+58+k*8,19,3,.28)}o.rect(X+26,Y+194,76,9,'#d6d0c2');o.shade(X+26,Y+203,76,5,.3);o.rect(X+28,Y+42,72,10,'#ddd6c6');o.shade(X+30,Y+52,68,4,.35)})},
 o=>{ // 4 EG Laden
  o.noise(2600,.04);for(const Y of[0,F])for(const X of[0,256]){o.rect(X+14,Y+40,140,184,'#33383a');o.glass(X+20,Y+62,128,156,2,1,'#2c3032',false);o.rect(X+14,Y+36,140,22,['#7c2f2a','#2f4f5c','#4c4438','#5a6a4a'][o.r()*4|0]);o.rect(X+178,Y+48,56,208,'#4b3b2d');o.glass(X+184,Y+56,44,90,1,2,'#4b3b2d',false);o.shade(X,Y+248,256,8,.3)}},
 o=>{ // 5 Wohnhaus
  o.noise(2000,.03);each((X,Y,i,j)=>{if((i+j)%4===3)return;o.glass(X+34,Y+66,60,112,2,2);for(const s of[9,96]){o.rect(X+s,Y+64,23,116,'#6d4a38');for(let k=0;k<14;k++)o.shade(X+s+3,Y+68+k*8,17,3,.28)}o.shade(X+30,Y+180,68,6,.3)})},
 o=>{ // 6 Wohnhaus EG
  o.noise(2000,.03);for(const Y of[0,F]){o.rect(24,Y+58,78,198,'#5a4030');o.glass(40,Y+72,46,60,1,2,'#5a4030',false);o.glass(162,Y+66,60,112);o.glass(278,Y+60,112,196,2,1,'#e8e6de');o.glass(424,Y+66,60,112);o.shade(0,Y+246,S,10,.2)}},
 o=>{ // 7 Wohnblock mit Balkon
  o.noise(1800,.025);for(const Y of[0,F]){o.rect(8,Y+40,240,196,'#4a4d4e');o.glass(16,Y+52,224,176,4,1,'#dcdad4');o.shade(8,Y+40,240,46,.45);o.rect(4,Y+150,248,92,'#c9ccca');for(let k=0;k<30;k++)o.shade(8+k*8.2,Y+154,2.5,84,.18);o.rect(2,Y+236,252,12,'#b9b7b0');o.shade(2,Y+248,252,8,.4);o.glass(290,Y+70,84,112,2,1);o.glass(410,Y+70,84,112,2,1)}},
 o=>{o.noise(1800,.03);for(const Y of[0,F]){o.rect(20,Y+40,110,216,'#3d4143');o.glass(28,Y+50,94,206,2,1,'#3d4143',false);o.glass(180,Y+70,120,110,3,1);o.rect(340,Y+60,150,196,'#a9abaa');for(let k=0;k<10;k++)o.shade(340,Y+60+k*20,150,2,.25)}},
 o=>{ // 9 Bürofassade
  o.x.fillStyle='#d6d8d8';o.x.fillRect(0,0,S,S);each((X,Y)=>{o.glass(X+4,Y+34,120,176,2,1,'#8d9295',false);o.rect(X,Y+214,128,8,'#9da1a3');o.shade(X,Y+30,128,5,.35)})},
 o=>{for(const Y of[0,F]){o.rect(0,Y+10,S,246,'#55595b');for(let i=0;i<4;i++)o.glass(i*128+5,Y+30,118,222,2,1,'#6d7274',false);o.shade(0,Y+10,S,18,.4)}},
 o=>{ // 11 Industrie
  for(let k=0;k<64;k++){o.shade(k*8,0,3,S,.12)}for(const Y of[0,F]){o.glass(0,Y+40,S,58,8,1,'#777c80',false)}},
 o=>{for(let k=0;k<64;k++)o.shade(k*8,0,3,S,.12);for(const Y of[0,F]){o.rect(30,Y+36,200,220,'#8f979c');for(let k=0;k<11;k++)o.shade(30,Y+36+k*20,200,3,.3);o.rect(290,Y+90,60,166,'#5c6b74')}},
 o=>{ // 13 Biberschwanzziegel
  const x=o.x,n=20;for(let j=0;j<26;j++)for(let i=-1;i<n;i++){const X=(i+(j%2)*.5)*S/n,Y=j*S/26,v=196+o.r()*59|0,w=v*(.9+o.r()*.1)|0;x.fillStyle=`rgb(${v},${w},${w})`;x.beginPath();x.rect(X,Y,S/n+1,14);x.ellipse(X+S/n/2,Y+14,S/n/2,7,0,0,7);x.fill();x.fillStyle='rgba(0,0,0,.28)';x.fillRect(X,Y,S/n,2.5);x.fillRect(X,Y,1.5,19)}o.noise(700,.05,5)},
 o=>{o.noise(14000,.09,1.6);for(let i=0;i<5;i++)o.shade(o.r()*S,o.r()*S,120,80,.04)}, //14 Kies
 o=>{ // 15 Kirche
  o.noise(5000,.05);const x=o.x;x.strokeStyle='rgba(60,60,45,.14)';for(let y=0;y<S;y+=26)for(let q=(y/26%2)*26;q<S;q+=52)x.strokeRect(q,y,52,26);for(const X of[64,320]){for(const[e,c,k]of[[14,'#d6d0be','w'],[0,'#2b3340','g']]){const p=new Path2D();p.moveTo(X-e,430+e);p.lineTo(X-e,160);p.quadraticCurveTo(X,70-e,X+64,40-e*1.4);p.quadraticCurveTo(X+128,70-e,X+128+e,160);p.lineTo(X+128+e,430+e);p.closePath();x.fillStyle=c;x.fill(p);if(k==='g'){x.strokeStyle='#8a8470';x.lineWidth=7;x.beginPath();x.moveTo(X+64,50);x.lineTo(X+64,430);x.moveTo(X+2,230);x.lineTo(X+126,230);x.stroke()}}}},
 o=>{for(let k=0;k<16;k++){o.shade(k*32,0,4,S,.25);o.x.fillStyle='rgba(255,255,255,.2)';o.x.fillRect(k*32+5,0,3,S)}o.noise(500,.05,6)}, //16 Blech
 o=>{for(let k=0;k<22;k++){const v=.08*o.r();o.shade(k*S/22,0,S/22,S,v);o.shade(k*S/22,0,2,S,.35)}o.noise(2600,.05,2)}, //17 Holz
 o=>{o.rect(0,0,S,S,'#e6e0d2');o.glass(70,70,372,380,2,2)}]; //18 Lukarne
export function facadeArray(aniso){const n=LAY.length,D=new Uint8Array(S*S*4*n);LAY.forEach((f,i)=>{const s=layer(f);for(let y=0;y<S;y++)D.set(s.subarray((S-1-y)*S*4,(S-y)*S*4),(i*S+y)*S*4)});const t=new THREE.DataArrayTexture(D,S,S,n);t.format=THREE.RGBAFormat;t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=aniso;t.needsUpdate=true;return t}
export const SNOISE=`
float h21(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}`;
const FF=`#include <normal_fragment_begin>`,noFlip=s=>s.replace(FF,`vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;`);
// Gebäude (Stadtgebiete)
export function buildingMat(arr,inst){
  const m=new THREE.MeshStandardMaterial({roughness:.9,metalness:0,side:THREE.DoubleSide,envMapIntensity:.9});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{fa:{value:arr},uNight:U.night,uSnow:U.snow});
    s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
attribute vec3 uvl;attribute vec4 col;varying vec3 vU;varying vec4 vC;varying float vUp;
${inst?'attribute vec4 iA;attribute vec4 iB;':''}`).replace('#include <beginnormal_vertex>',inst?`
 float ca=cos(iA.w),sa=sin(iA.w);vec3 objectNormal=normalize(vec3(normal.x*ca+normal.z*sa,normal.y*iB.x*.5/max(.1,iB.w),-normal.x*sa+normal.z*ca));if(abs(normal.y)>.1&&abs(normal.y)<.99){vec3 q=normalize(vec3(0.,iB.y*.5,normal.z*iB.w*1.41));objectNormal=vec3(q.z*sa,q.y,q.z*ca);}`:`vec3 objectNormal=normal;`).replace('#include <begin_vertex>',inst?`
 float roofV=step(1.5,position.y);vec3 transformed=vec3(position.x*iB.x,(position.y<.5?-16.:iB.z)+roofV*(position.y-1.)*iB.w,position.z*iB.y);transformed=vec3(transformed.x*ca+transformed.z*sa,transformed.y,-transformed.x*sa+transformed.z*ca)+iA.xyz;
 float hh=fract(iA.x*.137+iA.z*.713);float big=step(420.,iB.x*iB.y);float wl=abs(normal.x)>.5?iB.y:iB.x;float isR=uvl.z;float st=big>.5?11.:(iB.x*iB.y<42.?17.:(iB.z>8.7?3.:5.));
 vU=isR>.5?vec3(uvl.x*iB.x/4.,uvl.y*iB.y/6.,big>.5?14.:13.):vec3(uvl.x*max(1.,floor(wl/3.2+.5))/4.,(position.y<.5?-16.:transformed.y-iA.y)/6.,st);
 vec3 wc=hh<.3?vec3(.86,.83,.75):hh<.55?vec3(.93,.91,.87):hh<.75?vec3(.80,.74,.62):vec3(.72,.66,.56);if(st>16.)wc=vec3(.5,.38,.27);vec3 rc=mix(vec3(.47,.24,.18),vec3(.60,.34,.26),fract(hh*7.));if(big>.5)rc=vec3(.55);
 vC=vec4(isR>.5?rc:wc,hh);vUp=objectNormal.y;`:`vec3 transformed=position;vU=uvl;vC=col;vUp=objectNormal.y;`);
    s.fragmentShader=noFlip(s.fragmentShader).replace('#include <common>',`#include <common>
precision highp sampler2DArray;uniform sampler2DArray fa;uniform float uNight,uSnow;varying vec3 vU;varying vec4 vC;varying float vUp;float gGlass;vec3 gEm;${SNOISE}`)
    .replace('#include <map_fragment>',`vec4 tx=texture(fa,vec3(vU.xy,floor(vU.z+.5)));${inst?'if(vU.y<0.&&(vU.z<12.5||vU.z>16.5))tx=texture(fa,vec3(vU.xy,0.));':''}float tint=smoothstep(.72,.9,tx.a);gGlass=1.-smoothstep(.12,.5,tx.a);
 vec3 vc=pow(vC.rgb,vec3(2.2));diffuseColor.rgb=tx.rgb*mix(vec3(max(max(vC.r,vC.g),vC.b)>.0?.95:0.),vc,tint);
 float gr=vn(vU.xy*vec2(1.3,.7)+vC.a*40.);diffuseColor.rgb*=.86+.24*gr;
 vec2 cell=floor(vU.xy*vec2(4.,2.));float on=step(.52,h21(cell+floor(vC.a*255.+.5)+floor(vU.z+.5)));vec3 lc=mix(vec3(1.,.72,.38),vec3(.95,.9,.8),h21(cell*1.7+3.));gEm=gGlass*on*uNight*lc*(.55+.6*h21(cell+9.));if(vU.z>1.5&&vU.z<2.5)gEm=gGlass*uNight*vec3(1.,.68,.32)*.9;
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.89,.93),uSnow*smoothstep(.45,.75,vUp)*(.75+.25*gr));`)
    .replace('#include <roughnessmap_fragment>',`float roughnessFactor=mix(roughness,.06,gGlass);`)
    .replace('#include <metalnessmap_fragment>',`float metalnessFactor=gGlass*.55;`)
    .replace('#include <emissivemap_fragment>',`totalEmissiveRadiance+=gEm*1.5;`)};
  m.customProgramCacheKey=()=>'bld'+inst;return m}
// Gelände: map = gemalter Boden bzw. Satellit; Detailrauschen nah
export function groundMat({country,map,far}){
  const m=new THREE.MeshStandardMaterial({roughness:.95,metalness:0,map,side:THREE.FrontSide,envMapIntensity:.55});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uSnow:U.snow,uWet:U.wet,uRect:U.rect,uTime:U.time});
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vL;varying vec3 vN2;varying vec3 vCam;').replace('#include <begin_vertex>','#include <begin_vertex>\nvL=(modelMatrix*vec4(position,1.)).xyz;vCam=vL-cameraPosition;vN2=normal;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vL;varying vec3 vN2;varying vec3 vCam;uniform float uSnow,uWet,uTime;uniform vec4 uRect[2];uniform vec3 uOrg;float gW;${SNOISE}`)
    .replace('#include <map_fragment>',`
 vec2 W=vL.xz+uOrg.xz;${country?`for(int i=0;i<2;i++){vec4 r=uRect[i];if(vL.x>r.x&&vL.x<r.z&&vL.z>r.y&&vL.z<r.w)discard;}`:''}
 vec4 tx=texture2D(map,vMapUv);vec3 c=tx.rgb;float d=length(vCam);gW=0.;
 ${country?`gW=smoothstep(.62,.9,1.-(tx.a-.5)*2.);gW=1.-gW;gW=smoothstep(.55,.8,(tx.a-.5)*2.);`:''}
 vec2 Q=mod(W,1024.),Q2=mod(W,32.);
 float n1=vn(Q*.5),n2=vn(Q*4.),n3=vn(Q*.06);float nr=1.-smoothstep(40.,${country?'1400.':'260.'},d);
 ${country?`float gn=smoothstep(.0,.05,c.g-c.r);float fz=vn(Q*.13)*.6+vn(Q*.4)*.4;c*=mix(1.,.72+.56*fz,nr*(1.-gW));c=mix(c,c*vec3(.92,1.04,.82)*(.7+.6*n2),nr*gn*(1.-smoothstep(10.,120.,d)));
 float rock=smoothstep(.55,.75,1.-vN2.y);c=mix(c,vec3(.30,.285,.265)*(.55+.9*fbm(Q*.11)),rock*.75*(1.-gW)*(1.-smoothstep(9000.,20000.,d)));`:`c*=1.+(n1-.5)*.12*nr+(n2-.5)*.2*(1.-smoothstep(8.,60.,d));c*=.94+.12*n3;
 {float nd=1.-smoothstep(9.,34.,d);if(nd>.0){float rb=c.r/max(c.b,.001),gx=c.g/max(c.r,.001);float gr=smoothstep(1.04,1.18,gx),cob=(1.-gr)*smoothstep(1.1,1.16,rb)*(1.-smoothstep(1.5,1.7,rb))*smoothstep(.1,.16,c.g);
 vec2 q=Q2*vec2(6.8125,8.5);float rw=floor(q.y);q.x+=.5*mod(rw,2.)+vn(Q2*3.)*.5;vec2 id=vec2(floor(q.x),rw),f=abs(fract(q)-.5);float jo=smoothstep(.36,.5,max(f.x,f.y*1.02));float cc=(.82+.36*h21(id))*(1.-.5*jo);
 float gn=vn(Q2*38.)*.5+vn(Q2*90.)*.5;float bl=vn(Q2*vec2(61.,17.))*.4+vn(Q2*vec2(19.,57.))*.4+vn(Q*5.)*.2;float asp=.86+.28*gn;
 c*=mix(1.,mix(mix(asp,cc,cob),.55+.9*bl,gr),nd);}}`}
 float sn=uSnow*smoothstep(.55,.8,vN2.y)*(1.-gW);c=mix(c,vec3(.84,.88,.93)*(.93+.1*n1),sn*${country?'.92':'.8'});
 c*=mix(1.,.62,uWet*(1.-gW));${country?'c=mix(c,c*vec3(.55,.75,.85)+vec3(.0,.012,.018),gW);':''}
 diffuseColor.rgb=c;`)
    .replace('#include <roughnessmap_fragment>',`float roughnessFactor=mix(roughness,.35,uWet*.7);roughnessFactor=mix(roughnessFactor,.12,gW);`)
    .replace('#include <normal_fragment_maps>',`${country?`if(gW>.01){vec2 q=mod(vL.xz+uOrg.xz,2048.);float t=uTime;vec2 g=vec2(vn(q*.35+t*.6)-vn(q*.35+vec2(.6,0.)+t*.6),vn(q*.35+t*.6)-vn(q*.35+vec2(0.,.6)+t*.6))*.35*(1.-smoothstep(200.,3000.,length(vCam)));vec3 wn=normalize(vec3(g.x,1.,g.y));normal=normalize(mix(normal,(viewMatrix*vec4(wn,0.)).xyz,gW));}`:''}`);
    s.uniforms.uOrg=U.org};
  m.customProgramCacheKey=()=>'gnd'+!!country;return m}
export function waterMat(){
  const m=new THREE.MeshStandardMaterial({color:0x2f5a5e,roughness:.09,metalness:.0,transparent:true,opacity:.86,envMapIntensity:1.25});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uTime:U.time,uOrg:U.org});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vL;').replace('#include <begin_vertex>','#include <begin_vertex>\nvL=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nvarying vec3 vL;uniform float uTime;uniform vec3 uOrg;${SNOISE}`).replace('#include <normal_fragment_maps>',`vec2 q=mod(vL.xz+uOrg.xz,2048.);float t=uTime,dd=length(vViewPosition);float f=1.-smoothstep(60.,900.,dd);
#define HH(p) (vn((p)*.45+vec2(t*.5,t*.35))*.6+vn((p)*1.5-vec2(t*.8,-t*.6))*.28+vn((p)*4.+vec2(-t*1.3,t))*.1)
 float e=.25,h0=HH(q);vec3 wn=normalize(vec3((h0-HH(q+vec2(e,0.)))*1.1*f,1.,(h0-HH(q+vec2(0.,e)))*1.1*f));normal=normalize((viewMatrix*vec4(wn,0.)).xyz);diffuseColor.rgb*=.75+.5*vn(q*.03);`)};
  return m}
// Bäume
export function leafTex(kind){const[c,x]=cv(256),r=rng(kind+3);x.clearRect(0,0,256,256);const n=kind?420:300;for(let i=0;i<n;i++){const a=r()*6.283,q=Math.sqrt(r())*112,X=128+Math.cos(a)*q,Y=128+Math.sin(a)*q,v=.55+r()*.6;x.save();x.translate(X,Y);x.rotate(r()*6.283);if(kind){x.fillStyle=`rgb(${38*v|0},${62*v|0},${36*v|0})`;x.fillRect(-1.6,-15,3.2,30)}else{x.fillStyle=`rgb(${82*v|0},${116*v|0},${42*v|0})`;x.beginPath();x.ellipse(0,0,5.4,9.5,0,0,7);x.fill()}x.restore()}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}
export function treeGeo(kind){const r=rng(11+kind),p=[],n=[],u=[],c=[],ix=[];const add=(a,N,uv,col)=>{p.push(...a);n.push(...N);u.push(...uv);c.push(...col);return p.length/3-1};
  const cyl=(x0,y0,z0,x1,y1,z1,r0,r1)=>{const m=6;for(let i=0;i<=m;i++){const a=i/m*6.283,C=Math.cos(a),Z=Math.sin(a);add([x0+C*r0,y0,z0+Z*r0],[C,0,Z],[.5,.5],[.23,.17,.12,0]);add([x1+C*r1,y1,z1+Z*r1],[C,0,Z],[.5,.5],[.26,.2,.14,0])}const b=p.length/3-2*(m+1);for(let i=0;i<m;i++)ix.push(b+2*i,b+2*i+1,b+2*i+2,b+2*i+1,b+2*i+3,b+2*i+2)};
  const card=(X,Y,Z,s,cy,flat)=>{const a=r()*6.283,b=flat?1.1+r()*.35:r()*1.2-.2,C=Math.cos(a),S=Math.sin(a),R=[C,0,S],U_=[-S*Math.sin(b),Math.cos(b),C*Math.sin(b)];const N=new THREE.Vector3(X,(Y-cy)*1.1+.15,Z).normalize(),ao=.55+.45*Math.min(1,Math.hypot(X,Y-cy,Z)/.3);const id=[];for(const[i,j]of[[-1,-1],[1,-1],[1,1],[-1,1]])id.push(add([X+(R[0]*i+U_[0]*j)*s,Y+(U_[1]*j)*s,Z+(R[2]*i+U_[2]*j)*s],[N.x,N.y,N.z],[i*.5+.5,j*.5+.5],[ao,ao,ao,1]));ix.push(id[0],id[1],id[2],id[0],id[2],id[3])};
  if(kind){cyl(0,-.05,0,0,.95,0,.018,.004);for(let k=0;k<62;k++){const t=(k+.5)/62,y=.1+t*.88,R=(1-t)*.2+.012,a=k*2.4;card(Math.cos(a)*R*.62,y-.01,Math.sin(a)*R*.62,.05+R*.42,y-.05,true)}}
  else{cyl(0,-.05,0,.01,.42,0,.026,.015);for(let k=0;k<5;k++){const a=k*1.3;cyl(0,.3+k*.03,0,Math.cos(a)*.2,.58+k*.05,Math.sin(a)*.2,.011,.004)}for(let k=0;k<70;k++){const y=1-2*(k+.5)/70,q=Math.sqrt(1-y*y),a=k*2.4,j=.75+r()*.35;card(Math.cos(a)*q*.3*j,.64+y*.31*j,Math.sin(a)*q*.3*j,.1+r()*.035,.6)}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setAttribute('color',new THREE.Float32BufferAttribute(c,4));g.setIndex(ix);return g}
export function treeMat(map){const m=new THREE.MeshStandardMaterial({map,alphaTest:.42,side:THREE.DoubleSide,roughness:.85,vertexColors:false,envMapIntensity:.7});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uTime:U.time,uSnow:U.snow});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 color;varying vec4 vK;uniform float uTime;varying float vY;').replace('#include <begin_vertex>','#include <begin_vertex>\nvK=color;vY=normal.y;\n#ifdef USE_INSTANCING\nfloat ph=instanceMatrix[3].x*.3+uTime*1.3;transformed.xz+=vec2(sin(ph+position.y*3.),cos(ph*.8))*.006*position.y*position.y*color.a;\n#endif');
    s.fragmentShader=noFlip(s.fragmentShader).replace('#include <common>','#include <common>\nvarying vec4 vK;varying float vY;uniform float uSnow;').replace('#include <map_fragment>','vec4 tx=texture2D(map,vMapUv);if(vK.a>.5){diffuseColor.rgb=tx.rgb*vK.rgb*1.25;diffuseColor.a=tx.a;}else{diffuseColor.rgb=vK.rgb*.6;diffuseColor.a=1.;}diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.8,.84,.88),uSnow*.7*smoothstep(.3,.9,vY));')};return m}
// Impostor-Billboards (Schnappschuss des 3D-Baums)
export function impostor(R,geos,mats){const N=256,rt=new THREE.WebGLRenderTarget(N*2,N,{generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,colorSpace:THREE.SRGBColorSpace});rt.texture.anisotropy=4;const sc=new THREE.Scene();sc.add(new THREE.HemisphereLight(0xffffff,0x9aa08a,3.1));const cam=new THREE.OrthographicCamera(-.5,.5,1.02,-.02,-5,5);const ou=R.getRenderTarget(),oa=R.autoClear,cc=new THREE.Color();R.getClearColor(cc);const ca=R.getClearAlpha();R.setRenderTarget(rt);R.setClearColor(0x3d4f2c,0);R.autoClear=false;R.clear();const tm=R.toneMapping;R.toneMapping=THREE.NoToneMapping;
  geos.forEach((g,i)=>{const m=new THREE.Mesh(g,mats[i]);sc.add(m);rt.viewport.set(i*N,0,N,N);R.setRenderTarget(rt);R.render(sc,cam);sc.remove(m)});R.setRenderTarget(ou);R.autoClear=oa;R.setClearColor(cc,ca);R.toneMapping=tm;return rt.texture}
export function billMat(map){const m=new THREE.MeshLambertMaterial({map,alphaTest:.35,side:THREE.DoubleSide});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,{uNear:U.near,uSnow:U.snow});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 iT;attribute vec2 iK;uniform float uNear;varying vec2 vT;varying float vS;varying float vH;').replace('#include <beginnormal_vertex>','vec3 objectNormal=normalize(vec3(0.,1.,0.));').replace('#include <begin_vertex>',`float cs=cos(iK.y),sn=sin(iK.y);vec3 b=vec3(position.x*cs,position.y,position.x*sn);vec4 wp=modelMatrix*vec4(iT.xyz,1.);float ds=length(wp.xz-cameraPosition.xz);float sz=iT.w;
 // zylindrisch zur Kamera
 vec2 to=normalize(cameraPosition.xz-wp.xz+1e-4);vec3 rt=vec3(to.y,0.,-to.x);float hide=step(ds,uNear);vec3 transformed=iT.xyz+(rt*position.x+vec3(0.,position.y,0.))*sz*(1.-hide);vT=vec2((position.x+.5+iK.x)*.5,position.y);vS=.72+.5*fract(iK.y*3.7);vH=position.y;`);
    s.fragmentShader=noFlip(s.fragmentShader).replace('#include <common>','#include <common>\nvarying vec2 vT;varying float vS;varying float vH;uniform float uSnow;').replace('#include <map_fragment>','vec4 tx=texture2D(map,vT);diffuseColor.rgb=tx.rgb/max(tx.a,.35)*vS*(.55+.6*vH);diffuseColor.a=tx.a;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.8,.84,.88),uSnow*.45*vH);')};return m}
