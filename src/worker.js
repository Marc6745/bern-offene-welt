import earcut from 'earcut';
import {loadPack,hash,rng,triH,clamp,RW} from './util.js';
const C=512,G=8,R={};
const css=(c,a=1)=>`rgba(${c>>16&255},${c>>8&255},${c&255},${a})`;
let noiseC,cobC,grassC;
function tex(){
  const mk=(n,f)=>{const c=new OffscreenCanvas(n,n),x=c.getContext('2d'),d=x.createImageData(n,n);f(d.data,n);x.putImageData(d,0,0);return c};
  noiseC=mk(256,(d,n)=>{const r=rng(5);for(let i=0;i<n*n;i++){const v=r()*255;d[4*i]=d[4*i+1]=d[4*i+2]=v;d[4*i+3]=26}});
  grassC=mk(256,(d,n)=>{const r=rng(9);for(let i=0;i<n*n;i++){const v=r();d[4*i]=60+v*50;d[4*i+1]=88+v*60;d[4*i+2]=34+v*26;d[4*i+3]=95}});
  cobC=mk(64,(d,n)=>{for(let y=0;y<n;y++)for(let x=0;x<n;x++){const j=y>>2,i=(x+(j&1)*2)>>2,e=(y&3)===0||((x+(j&1)*2)&3)===0,v=e?96:138+hash(i&15,j&15)*44,k=4*(y*n+x);d[k]=v;d[k+1]=v*.985;d[k+2]=v*.95;d[k+3]=255}});
}
async function loadRegion(id,base){
  const r=await loadPack(base+'r/'+id+'.bin'),m=r.meta;r.id=id;
  const sb=await createImageBitmap(await(await fetch(base+'r/'+id+'.webp')).blob());r.sat=sb;
  r.W=m.nx*64+1;r.Hh=m.nz*64+1;r.H=new Float32Array(r.h.length);for(let i=0;i<r.H.length;i++)r.H[i]=r.h[i]/20+400;
  const at=(x,z)=>r.H[clamp(z,0,r.Hh-1)*r.W+clamp(x,0,r.W-1)];r.at=at;r.y=(x,z)=>triH(at,x/G,z/G); // lokale Koordinaten (Region)
  r.level=(x,z)=>{const v=r.w[clamp(z,0,r.Hh-1)*r.W+clamp(x,0,r.W-1)];return v===-32768?null:v/20+400};
  const nc=m.nx*m.nz;const B=()=>Array.from({length:nc},()=>[]);r.cb=B();r.cl=B();r.ca=B();r.ct=B();r.co=B();r.cbr=B();
  const cell=(x,z)=>{const i=Math.floor(x/C),j=Math.floor(z/C);return i>=0&&j>=0&&i<m.nx&&j<m.nz?j*m.nx+i:-1};
  const span=(P,a,b,g,f)=>{let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(let i=a;i<b;i++){const x=P[2*i]/10,z=P[2*i+1]/10;if(x<x0)x0=x;if(x>x1)x1=x;if(z<z0)z0=z;if(z>z1)z1=z}
    const i0=Math.max(0,Math.floor((x0-g)/C)),i1=Math.min(m.nx-1,Math.floor((x1+g)/C)),j0=Math.max(0,Math.floor((z0-g)/C)),j1=Math.min(m.nz-1,Math.floor((z1+g)/C));for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++)f(j*m.nx+i)};
  let o=0,yo=0;r.L=[];for(let i=0;i<r.rn.length;i++){const n=r.rn[i],k=r.rc[i],br=k>>7,l={k:k&127,br,a:o,n,yo:br?yo:-1,nm:r.rm[i]};if(br)yo+=n;r.L.push(l);if(br){const q=o+(n>>1),c=cell(r.rp[2*q]/10,r.rp[2*q+1]/10);if(c>=0)r.cbr[c].push(i)}else span(r.rp,o,o+n,8,c=>r.cl[c].push(i));o+=n}
  o=0;let ri=0;r.B=[];for(let i=0;i<r.br.length;i++){const rings=[];const a=o;for(let k=0;k<r.br[i];k++){rings.push(o);o+=r.bn[ri++]}rings.push(o);r.B.push({a,b:o,rings});const c=cell(r.bv[2*a]/10,r.bv[2*a+1]/10);if(c>=0)r.cb[c].push(i)}
  o=0;let last=null;r.A=[];for(let i=0;i<r.an.length;i++){const n=r.an[i],k=r.ak[i];if(k&128)last.h.push([o,n]);else{last={k:k&127,a:o,n,h:[]};r.A.push(last);const id=r.A.length-1;span(r.ap,o,o+n,2,c=>r.ca[c].push(id))}o+=n}
  for(let i=0;i<r.tp.length/2;i++){const c=cell(r.tp[2*i]/10,r.tp[2*i+1]/10);if(c>=0)r.ct[c].push(i)}
  for(let i=0;i<r.ok.length;i++){const c=cell(r.op[2*i]/10,r.op[2*i+1]/10);if(c>=0)r.co[c].push(i)}
  R[id]=r;
  // Linien für Verkehr/Karte an den Hauptthread
  return{meta:m,h:r.H,w:r.w,rp:r.rp,rn:r.rn,rc:r.rc,rm:r.rm,ry:r.ry,ap:r.ap,an:r.an,ak:r.ak}}
function path(x,P,a,n){x.moveTo(P[2*a]/10,P[2*a+1]/10);for(let i=1;i<n;i++)x.lineTo(P[2*(a+i)]/10,P[2*(a+i)+1]/10)}
function paint(r,ci,cj,S){
  const c=new OffscreenCanvas(S,S),x=c.getContext('2d',{alpha:false}),m=r.meta,X=ci*C,Z=cj*C,s=S/C,id=cj*m.nx+ci;
  x.imageSmoothingQuality='high';const k=r.sat.width/(m.nx*C);x.drawImage(r.sat,X*k,Z*k,C*k,C*k,0,0,S,S);
  x.setTransform(s,0,0,s,-X*s,-Z*s);x.lineJoin='round';x.lineCap='round';
  const pat=(t,sc,al)=>{const p=x.createPattern(t,'repeat');p.setTransform(new DOMMatrix().scale(sc));x.fillStyle=p;x.globalAlpha=al};
  const AC={1:[0x6f8a48,.62],2:[0x6b8747,.5],3:[0x3d4a2a,.75],4:[0x7f9550,.35],6:[0x5d8f45,.85],7:[0xb8a888,.6],8:[0x827d72,.92],9:[0x74757a,.85],10:[0x74823f,.4],11:[0x7c7268,.8],12:[0xb0583c,.85],13:[0x55683a,.6],14:[0x9a6a58,.7],15:[0x8f8f8c,.45],16:[0x8f8b83,.95],20:[0x4f6a5c,1],21:[0x58b9d6,1]};
  for(const i of r.ca[id]){const a=r.A[i],q=AC[a.k];if(!q)continue;x.beginPath();path(x,r.ap,a.a,a.n);for(const[o,n]of a.h)path(x,r.ap,o,n);x.globalAlpha=1;x.fillStyle=css(q[0],q[1]);x.fill('evenodd');
    if([1,2,3,4,6,10,13].includes(a.k)){pat(grassC,.12,.8);x.fill('evenodd')}
    if(a.k===8){pat(cobC,.055,.55);x.fill('evenodd')}
    if(a.k===6){x.globalAlpha=1;x.strokeStyle='rgba(255,255,255,.75)';x.lineWidth=.35;x.stroke()}
    if(a.k===20){x.globalAlpha=1;x.strokeStyle='rgba(150,140,115,.55)';x.lineWidth=3;x.stroke()}
    if(a.k===16){x.globalAlpha=1;x.strokeStyle='#e8e4da';x.lineWidth=.35;x.stroke()}}
  x.globalAlpha=1;
  const L=r.cl[id].map(i=>r.L[i]),st=(l,w,col)=>{x.beginPath();path(x,r.rp,l.a,l.n);x.lineWidth=w;x.strokeStyle=col;x.stroke()};
  for(const l of L)if(l.k===14)st(l,4.6,'#6f665d');
  for(const l of L)if(l.k===12)st(l,1.6,'rgba(150,130,98,.8)');else if(l.k===9)st(l,2.8,'rgba(158,146,122,.85)');else if(l.k===13)st(l,2.2,'#a9a59b');
  for(const l of L)if(l.k===11||l.k===16)st(l,2.4,'#817d74');else if(l.k===10)st(l,2.6,'#8d6f66');
  for(const l of L)if(l.k>=2&&l.k<=6){st(l,RW[l.k]+4.2,'#6f6c66')}
  for(const l of L)if(l.k>=2&&l.k<=6){st(l,RW[l.k]+3.9,'#7d7a74')}
  for(const l of L)if(l.k>=2&&l.k<=6)st(l,RW[l.k]+.5,'#96938b');
  for(const l of L)if(l.k<=1)st(l,RW[l.k]+2.5,'#6d6c6a');
  for(const l of L)if(l.k===8)st(l,6,'#7c776b');
  const asph=['#444341','#464543','#4a4946','#4d4b48','#504e4a','#54524e','#5a5753','#64615b'];
  for(let k=7;k>=0;k--)for(const l of L)if(l.k===k)st(l,RW[k],asph[k]);
  // Altstadt-Pflaster: Fussgängerzonen
  x.lineCap='butt';
  for(const l of L)if(l.k===8){x.beginPath();path(x,r.rp,l.a,l.n);const p=x.createPattern(cobC,'repeat');p.setTransform(new DOMMatrix().scale(.055));x.strokeStyle=p;x.lineWidth=6;x.globalAlpha=.7;x.stroke();x.globalAlpha=1}
  const dash=(l,w,col,d)=>{x.setLineDash(d);st(l,w,col);x.setLineDash([])};
  for(const l of L){if(l.k<=1){st(l,RW[l.k]-.6,'rgba(240,240,235,.9)');st(l,RW[l.k]-1,asph[l.k]);dash(l,.18,'rgba(245,245,240,.9)',[6,12])}else if(l.k<=3)dash(l,.16,'rgba(240,240,235,.8)',[3,3]);else if(l.k===4)dash(l,.13,'rgba(235,235,230,.55)',[1.5,3])}
  for(const l of L)if(l.k===17)dash(l,3.2,'#e8b416',[.55,.55]);
  // Schienen
  const off=(l,o)=>{x.beginPath();const P=r.rp;for(let i=0;i<l.n;i++){const a=l.a+Math.max(0,i-1),b=l.a+Math.min(l.n-1,i+1);let dx=P[2*b]-P[2*a],dz=P[2*b+1]-P[2*a+1];const q=Math.hypot(dx,dz)||1,X=P[2*(l.a+i)]/10-dz/q*o,Z=P[2*(l.a+i)+1]/10+dx/q*o;i?x.lineTo(X,Z):x.moveTo(X,Z)}};
  for(const l of L)if(l.k===14)dash(l,2.5,'#544a42',[.26,.38]);
  for(const l of L)if(l.k===14||l.k===15)for(const o of[-.6,.6]){off(l,o);x.lineWidth=l.k===15?.2:.16;x.strokeStyle='#2f2d2c';x.stroke();x.lineWidth=.08;x.strokeStyle='#b9b4ac';x.stroke()}
  for(const w of m.runways){x.save();x.translate(-m.x0,-m.z0);x.beginPath();w.p.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));const rw=w.c==='runway';x.lineWidth=rw?30:14;x.strokeStyle=rw?'#55565a':'#66676a';x.stroke();if(rw){x.lineWidth=28.6;x.strokeStyle='#eee';x.stroke();x.lineWidth=27.6;x.strokeStyle='#505155';x.stroke();x.setLineDash([30,20]);x.lineWidth=.9;x.strokeStyle='#f2f2ee';x.stroke();x.setLineDash([])}else{x.lineWidth=.3;x.strokeStyle='#d9b020';x.stroke()}x.restore()}
  // Kontaktschatten der Gebäude
  x.fillStyle='rgba(70,66,60,.9)';for(let dj=-1;dj<2;dj++)for(let di=-1;di<2;di++){const i=ci+di,j=cj+dj;if(i<0||j<0||i>=m.nx||j>=m.nz)continue;for(const b of r.cb[j*m.nx+i]){const B=r.B[b];x.beginPath();path(x,r.bv,B.a,B.rings[1]-B.a);x.closePath();x.lineWidth=2.6;x.strokeStyle='rgba(20,18,15,.13)';x.stroke();x.lineWidth=1.2;x.strokeStyle='rgba(20,18,15,.25)';x.stroke();x.fill()}}
  pat(noiseC,.35,1);x.fillRect(X,Z,C,C);pat(noiseC,2.9,.6);x.fillRect(X,Z,C,C);
  return c.transferToImageBitmap()}

class Geo{constructor(){this.p=[];this.n=[];this.u=[];this.c=[];this.i=[]}
  v(x,y,z,nx,ny,nz,u,v,l,c,ao=1){this.p.push(x,y,z);this.n.push(nx*127,ny*127,nz*127,0);this.u.push(u,v,l);this.c.push((c>>16&255)*ao,(c>>8&255)*ao,(c&255)*ao,this.h||0);return this.p.length/3-1}
  quad(a,b,c,d){this.i.push(a,b,c,a,c,d)}
  out(){return{p:new Float32Array(this.p),n:new Int8Array(this.n),u:new Float32Array(this.u),c:new Uint8ClampedArray(this.c),i:new Uint32Array(this.i)}}}
const STY=[ // Wandlagen: [Obergeschoss, EG, Fensterachse m, Geschoss m]
 [1,2,2.7,3.05],[3,4,2.9,3.1],[5,6,3.4,2.75],[7,8,3.6,2.85],[9,10,3,3.4],[11,12,5,4.5],[17,17,3,3],[15,0,5,8]];
const WALL=[[0xb9b39c,0xaeaa94,0xc2bca6,0xb4ad92,0xbfb8a3,0xa9a690,0xc9c1a9],[0xe6dcc4,0xe9e3d4,0xdccfae,0xd9d4c8,0xe3cfa6,0xd8c4b0,0xc9cbb8,0xefe9dc],[0xf0ece2,0xe8e0cc,0xf2efe8,0xe4d6b8,0xd8d2c4,0xb08a64],[0xdedcd6,0xcfcdc8,0xe8e6e0,0xc8c0b4,0xd6cfc0],[0xc4c8cc,0xb4b9be,0xd8dadc,0x9aa0a6],[0xc8cacb,0xb6babd,0xd6d4ce,0x9fb0bc],[0x8a6a4c,0xb8b4aa,0x9a8468,0xcfcac0],[0xd8d2c0,0xc8c0aa,0xe6e2d6]];
const ROOF=[0x8f5a48,0x7f4d3f,0x9a6450,0x74483c,0x86604f,0x684840,0x93604c];
function clip(P,a,b,c){const o=[];for(let i=0,n=P.length;i<n;i++){const p=P[i],q=P[(i+1)%n],d=a*p[0]+b*p[1]+c,e=a*q[0]+b*q[1]+c;if(d>=0)o.push(p);if((d>0&&e<0)||(d<0&&e>0)){const t=d/(d-e);o.push([p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t])}}return o}
function tri(P){return earcut(P.flat())}
function obb(P){let best=1e18,B;for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(l<1.2)continue;const ux=(b[0]-a[0])/l,uz=(b[1]-a[1])/l;let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=p[0]*ux+p[1]*uz,v=-p[0]*uz+p[1]*ux;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}const A=(u1-u0)*(v1-v0);if(A<best){best=A;B={ux,uz,u:(u0+u1)/2,v:(v0+v1)/2,hu:(u1-u0)/2,hv:(v1-v0)/2,A}}}return B}
function building(r,id,g,X,Z,col){
  const B=r.B[id],st=r.bs[id];let rf=r.bf[id];const y0=r.b0[id]/10,y1=r.b1[id]/10,hh=r.bh[id]/10,mh=r.bm[id]/10,hs=r.bx[id];
  const rings=[];for(let k=0;k<B.rings.length-1;k++){const q=[];for(let i=B.rings[k];i<B.rings[k+1];i++)q.push([r.bv[2*i]/10-X,r.bv[2*i+1]/10-Z]);rings.push(q)}
  const P=rings[0];if(P.length<3)return;let ar=0;P.forEach((p,i)=>{const q=P[(i+1)%P.length];ar+=p[0]*q[1]-q[0]*p[1]});ar=Math.abs(ar)/2;
  const O=obb(P);if(!O)return;let{ux,uz}=O,u0=O.u,v0=O.v,hu=O.hu,hv=O.hv;const fill=ar/O.A;if(rings.length>1||fill<.55)rf=rf&&st===0?1:0;
  // First: Altstadt parallel zur Gasse (Ost–West), sonst entlang der Längsachse
  if(st===0&&rf?Math.abs(ux)<Math.abs(uz):hv>hu){[ux,uz]=[-uz,ux];const t=u0;u0=v0;v0=-t;[hu,hv]=[hv,hu]}
  const sl=st===0?.82:st===2?.62:st===5?.22:.7;let rh=rf===0?0:Math.min(hv*(rf===2?Math.min(sl,.75):sl),st===7?14:7.5);const slope=rh/hv;
  const top=y1+hh,eave=rf?Math.max(top-rh*(st===2||st===0?.55:.35),y1+2.4):top;const wc=r.bc[id]>=0&&(r.bc[id]>>8&255)>60?r.bc[id]:WALL[st][hs%WALL[st].length];
  const flatC=[0x8f8d88,0xa19e97,0x77787a,0x8a9078][hs%4],sat=c=>{const a=[c>>16&255,c>>8&255,c&255],M=Math.max(...a);return M?(M-Math.min(...a))/M:0},rc=r.bd[id]>=0&&sat(r.bd[id])<.62?r.bd[id]:rf?(st===5?0x8c8f92:ROOF[hs%ROOF.length]):flatC;g.h=hs&255;
  const uv=(x,z)=>[x*ux+z*uz-u0,-x*uz+z*ux-v0];
  const hf=(x,z)=>{if(!rf)return 0;const[u,v]=uv(x,z);if(rf===1)return(hv-Math.abs(v))*slope;const d=Math.min(hv-Math.abs(v),hu-Math.abs(u));if(rf===3){const t=Math.min(1.6,hv*.35);return d<t?d*1.7:t*1.7+(d-t)*.32}return d*(rf===4?slope*1.6:slope)};
  const[lu,lg,bay,fh]=STY[st],gh=st===5?4.5:st===4?4:st===6||st===7?0:3.5;
  // Wände
  for(let k=0;k<rings.length;k++){const Q=rings[k];for(let i=0;i<Q.length;i++){const a=Q[i],b=Q[(i+1)%Q.length],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz);if(l<.05)continue;const nx=dz/l,nz=-dx/l;
    col.push(a[0]+X,a[1]+Z,b[0]+X,b[1]+Z,y0+mh-1,eave);
    // Stützpunkte am First
    const pts=[0];if(rf===1){const va=uv(...a)[1],vb=uv(...b)[1];if(va*vb<0)pts.push(va/(va-vb))}pts.push(1);
    const nb=Math.max(1,Math.round(l/bay)),win=l>1.7&&(ar>45||st===6),u=(t)=>win?t*nb/4:t*l/4,yb=mh>0?y1+mh:y0-.6;
    const strip=(ya,yb2,layer,f0,ao0,ao1,sc=2*fh)=>{const y=(t,e)=>e==null?eave+Math.max(-.2,hf(a[0]+dx*t,a[1]+dz*t)):e;for(let s=0;s<pts.length-1;s++){const t0=pts[s],t1=pts[s+1],q=[[t0,ya,ao0],[t1,ya,ao0],[t1,yb2,ao1],[t0,yb2,ao1]].map(([t,e,ao])=>{const Y=y(t,e);return g.v(a[0]+dx*t,Y,a[1]+dz*t,nx,0,nz,u(t),(Y-f0)/sc,layer,wc,ao)});g.quad(q[0],q[3],q[2],q[1])}};
    const ly=Math.min(y1,Math.max(y0,r.y(a[0]+X+nx*.7,a[1]+Z+nz*.7),r.y(b[0]+X+nx*.7,b[1]+Z+nz*.7),r.y((a[0]+b[0])/2+X+nx*.7,(a[1]+b[1])/2+Z+nz*.7))),base=ly+gh;
    if(gh&&eave>base+1&&!mh){if(ly>yb+.05)strip(yb,ly,0,ly,.6,.68);strip(ly,base,win?lg:0,ly-gh,.68,.95,2*gh);strip(base,eave,win?lu:0,base,.95,1);if(rf)strip(eave,null,0,base,1,1)}
    else{strip(yb,eave,win&&st!==6?lu:st===6?17:0,y1,.65,1);if(rf)strip(eave,null,st===6?17:0,y1,1,1)}}}
  // Dach
  const ov=rf&&st!==0&&fill>.7&&rings.length===1?(st===2?.75:.45):st===0?.35:0;let E=P;
  if(ov){E=P.map((p,i)=>{const a=P[(i+P.length-1)%P.length],b=P[(i+1)%P.length];let e1=[p[0]-a[0],p[1]-a[1]],e2=[b[0]-p[0],b[1]-p[1]];const l1=Math.hypot(...e1)||1,l2=Math.hypot(...e2)||1;const n1=[e1[1]/l1,-e1[0]/l1],n2=[e2[1]/l2,-e2[0]/l2];const d=1+n1[0]*n2[0]+n1[1]*n2[1];const k=ov/Math.max(.5,d);return[p[0]+(n1[0]+n2[0])*k,p[1]+(n1[1]+n2[1])*k]})}
  const lay=rf?(st===5||st===4?16:13):14;
  const face=(Q,grad)=>{if(Q.length<3)return;const n=Math.hypot(grad[0],1,grad[1]),ids=Q.map(p=>{const[pu,pv]=uv(p[0],p[1]),gl=Math.hypot(...grad),al=gl>.01?(-p[0]*grad[1]+p[1]*grad[0])/gl:pu,dn=gl>.01?(p[0]*grad[0]+p[1]*grad[1])/gl*Math.hypot(1,gl):pv;return g.v(p[0],eave+hf(p[0],p[1])+(rf?.02:0),p[1],-grad[0]/n,1/n,-grad[1]/n,al/4,dn/4,lay,rc)});const t=tri(Q);for(let i=0;i<t.length;i+=3){const[a,b,c]=[Q[t[i]],Q[t[i+1]],Q[t[i+2]]],s=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);s>0?g.i.push(ids[t[i]],ids[t[i+2]],ids[t[i+1]]):g.i.push(ids[t[i]],ids[t[i+1]],ids[t[i+2]])}};
  // Halbebenen in lokalen u/v → a*x+b*z+c
  const HP=(a,b,c)=>[a*ux-b*uz,a*uz+b*ux,c-a*u0-b*v0];
  const grad=(gu,gv)=>[gu*ux-gv*uz,gu*uz+gv*ux];
  if(!rf){const all=rings.flat(),holes=[];let n=0;for(let k=0;k<rings.length;k++){if(k)holes.push(n);n+=rings[k].length}const ids=all.map(p=>g.v(p[0],eave-.35,p[1],0,1,0,p[0]/6,p[1]/6,14,rc)),t=earcut(all.flat(),holes);for(let i=0;i<t.length;i+=3){const a=all[t[i]],b=all[t[i+1]],c=all[t[i+2]],s=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);s>0?g.i.push(ids[t[i]],ids[t[i+2]],ids[t[i+1]]):g.i.push(ids[t[i]],ids[t[i+1]],ids[t[i+2]])}
    if(ar>250&&st!==0)for(let k=0;k<Math.min(5,ar/300);k++){const p=[u0+(hash(hs,k)-.5)*hu*1.1,v0+(hash(hs,k+9)-.5)*hv*1.1],w=1+hash(hs,k+3)*2.5;box(g,p[0]*ux-p[1]*uz,eave-.35,p[0]*uz+p[1]*ux,w,1.2+hash(k,hs)*1.6,w*.7,ux,uz,0,0xb8bab9)}}
  else if(rf===1)for(const s of[1,-1])face(clip(E,...HP(0,s,0)),grad(0,-s*slope));
  else{const k0=rf===4?slope*1.6:slope,t=Math.min(1.6,hv*.35),lim=Math.max(0,hu-hv);
    for(const s of[1,-1]){const A=clip(clip(clip(E,...HP(0,s,0)),...HP(1,s,lim+0)),...HP(-1,s,lim+0)),D=clip(clip(clip(E,...HP(s,0,0)),...HP(s,-1,-lim)),...HP(s,1,-lim));
      if(rf!==3){face(A,grad(0,-s*k0));face(D,grad(-s*k0,0))}
      else{face(clip(A,...HP(0,s,-(hv-t))),grad(0,-s*1.7));face(clip(A,...HP(0,-s,hv-t)),grad(0,-s*.32));face(clip(D,...HP(s,0,-(hu-t))),grad(-s*1.7,0));face(clip(D,...HP(-s,0,hu-t)),grad(-s*.32,0))}}}
  // Kamine + Lukarnen
  if(rf&&st<=2&&fill>.72&&hu>3){const n=st===2?1:1+(hs%2);for(let k=0;k<n;k++){const u=(hash(hs,k+20)-.5)*hu*1.2,v=(hash(hs,k+30)-.5)*hv*.5,x=(u0+u)*ux-(v0+v)*uz,z=(u0+u)*uz+(v0+v)*ux,y=eave+hf(x,z);box(g,x,y-.6,z,.55,2,.75,ux,uz,0,0xa89888);box(g,x,y+1.4,z,.75,.14,.95,ux,uz,16,0x6a6662)}
    if(st<2&&hv>3.6&&rf!==4)for(const s of[1,-1]){const m=Math.floor((hu*2-(rf===1?1:hv*1.4))/(3.2+hs%3*.6));for(let k=0;k<m;k++){const u=(k-(m-1)/2)*(3.2+hs%3*.6),v=s*(rf===3?hv-1:hv*.62),x=(u0+u)*ux-(v0+v)*uz,z=(u0+u)*uz+(v0+v)*ux,y=eave+hf(x,z);dormer(g,x,y,z,s,ux,uz,rc)}}}
  return{P:P.map(p=>[p[0]+X,p[1]+Z]),top:rf?eave+rh*.4:eave-.35}}
function box(g,x,y,z,w,h,d,ux,uz,l,c){const F=[[1,0],[0,1],[-1,0],[0,-1]];const pt=(a,b)=>[x+a*w/2*ux-b*d/2*uz,z+a*w/2*uz+b*d/2*ux];
  for(const[a,b]of F){const p=pt(a-b,b+a),q=pt(a+b,b-a),nx=a*ux-b*uz,nz=a*uz+b*ux,W=a?d:w;const i=[g.v(p[0],y,p[1],nx,0,nz,0,0,l,c,.8),g.v(q[0],y,q[1],nx,0,nz,W/4,0,l,c,.8),g.v(q[0],y+h,q[1],nx,0,nz,W/4,h/4,l,c),g.v(p[0],y+h,p[1],nx,0,nz,0,h/4,l,c)];g.quad(...i)}
  const t=[[1,1],[1,-1],[-1,-1],[-1,1]].map(([a,b])=>{const p=pt(a,b);return g.v(p[0],y+h,p[1],0,1,0,a/4,b/4,l,c)});g.quad(...t)}
function dormer(g,x,y,z,s,ux,uz,rc){const w=1.5,h=1.45,d=2.6;const pt=(a,b)=>[x+a*ux-b*s*uz,z+a*uz+b*s*ux];const nx=-s*uz,nz=s*ux;
  const a=pt(-w/2,.7),b=pt(w/2,.7),c=pt(w/2,.7-d),e=pt(-w/2,.7-d),y0=y-.55,y1=y0+h+.3;const V=(p,Y,n,u,v,l,col)=>g.v(p[0],Y,p[1],n[0],n[1],n[2],u,v,l,col);
  g.quad(V(a,y0,[nx,0,nz],0,0,18,0xe8e2d4),V(b,y0,[nx,0,nz],1,0,18,0xe8e2d4),V(b,y1,[nx,0,nz],1,1,18,0xe8e2d4),V(a,y1,[nx,0,nz],0,1,18,0xe8e2d4));
  for(const[p,q,k]of[[a,e,-1],[b,c,1]])g.quad(V(p,y0,[k*ux,0,k*uz],0,0,13,rc),V(q,y0,[k*ux,0,k*uz],.6,0,13,rc),V(q,y1,[k*ux,0,k*uz],.6,.4,13,rc),V(p,y1,[k*ux,0,k*uz],0,.4,13,rc));
  const A=pt(-w/2-.2,.95),D=pt(w/2+.2,.95),E=pt(w/2+.2,.7-d),F=pt(-w/2-.2,.7-d);g.quad(V(A,y1-.02,[0,1,0],0,0,13,rc),V(D,y1-.02,[0,1,0],.5,0,13,rc),V(E,y1+.35,[0,1,0],.5,.7,13,rc),V(F,y1+.35,[0,1,0],0,.7,13,rc))}
function bridge(r,l,g,X,Z,dk){const n=l.n,P=[];for(let i=0;i<n;i++)P.push([r.rp[2*(l.a+i)]/10-X,r.ry[l.yo+i]/10,r.rp[2*(l.a+i)+1]/10-Z]);
  // verdichten
  const Q=[P[0]];for(let i=1;i<n;i++){const a=P[i-1],b=P[i],d=Math.hypot(b[0]-a[0],b[2]-a[2]),m=Math.max(1,Math.ceil(d/10));for(let k=1;k<=m;k++)Q.push(a.map((v,j)=>v+(b[j]-v)*k/m))}
  const car=l.k<=7,rail=l.k>=14&&l.k<=15,w=RW[l.k]+(car&&l.k>1&&l.k<7?4:car?1.6:rail?1.6:.6),hw=w/2,rw=RW[l.k]/2;let s=0;const F=[];
  for(let i=0;i<Q.length;i++){const a=Q[Math.max(0,i-1)],b=Q[Math.min(Q.length-1,i+1)];let dx=b[0]-a[0],dz=b[2]-a[2];const q=Math.hypot(dx,dz)||1;dx/=q;dz/=q;if(i)s+=Math.hypot(Q[i][0]-Q[i-1][0],Q[i][2]-Q[i-1][2]);F.push({p:Q[i],nx:-dz,nz:dx,s})}
  const cD=rail?0x756b61:car?0x5c5d5f:0xa09c92,cS=0xaaa79e,cW=0xb0a890,at=(f,o,h)=>[f.p[0]+f.nx*o,f.p[1]+h,f.p[2]+f.nz*o];
  const band=(o0,h0,o1,h1,c,nf,lay=0)=>{for(let i=0;i<F.length-1;i++){const A=F[i],B=F[i+1],p=[at(A,o0,h0),at(A,o1,h1),at(B,o1,h1),at(B,o0,h0)],nn=nf(A);const e=p.map((v,k)=>g.v(v[0],v[1],v[2],...nn,(k>1?B.s:A.s)/4,(k===1||k===2?1:0)*.25,lay,c));g.quad(...e)}};
  const up=()=>[0,1,0],Lf=A=>[A.nx,0,A.nz],Rt=A=>[-A.nx,0,-A.nz],dn=()=>[0,-1,0];const th=car||rail?1.3:.45;
  band(-hw,.1,hw,.1,cS,up);if(car||rail)band(-rw,.13,rw,.13,cD,up);
  if(car&&l.k<5)for(let i=0;i<F.length-1;i++)if(i%2===0){const A=F[i],B={...F[i+1]},t=.5,m={p:A.p.map((v,j)=>v+(B.p[j]-v)*t),nx:A.nx,nz:A.nz};const p=[at(A,-.08,.16),at(A,.08,.16),at(m,.08,.16),at(m,-.08,.16)];g.quad(...p.map(v=>g.v(v[0],v[1],v[2],0,1,0,0,0,0,0xf0f0ea)))}
  if(rail)for(const o of[-.6,.6])band(o-.06,.2,o+.06,.2,0xb9b4ac,up);
  band(hw,.1,hw,-th,cW,Lf);band(-hw,-th,-hw,.1,cW,Rt);band(hw,-th,-hw,-th,0x8d8878,dn);
  // Geländer
  for(const sgn of[1,-1]){const o=sgn*(hw-.12);band(o-.04,1.15,o+.04,1.15,0x3c4a44,up);band(o,1.02,o,1.15,0x3c4a44,Lf);for(let i=0;i<F.length-1;i++){const A=F[i],B=F[i+1],d=B.s-A.s,m=Math.max(1,Math.round(d/1.6));for(let k=0;k<m;k++){const t=k/m,q={p:A.p.map((v,j)=>v+(B.p[j]-v)*t),nx:A.nx,nz:A.nz},p=at(q,o,0),tx=A.nz*.035,tz=-A.nx*.035;g.quad(g.v(p[0]-tx,p[1]+.1,p[2]-tz,A.nx,0,A.nz,0,0,0,0x3c4a44),g.v(p[0]+tx,p[1]+.1,p[2]+tz,A.nx,0,A.nz,0,0,0,0x3c4a44),g.v(p[0]+tx,p[1]+1.12,p[2]+tz,A.nx,0,A.nz,0,0,0,0x3c4a44),g.v(p[0]-tx,p[1]+1.12,p[2]-tz,A.nx,0,A.nz,0,0,0,0x3c4a44))}}}
  // Pfeiler
  if(car||rail||l.k===8){let next=14;for(const f of F){if(f.s<next)continue;next=f.s+(s>120?32:22);const gy=r.y(f.p[0]+X,f.p[2]+Z);if(f.p[1]-gy>4.5&&s-f.s>8)box(g,f.p[0],gy-2,f.p[2],Math.min(w*.75,9),f.p[1]-gy+2-th,1.8,f.nx,f.nz,0,cW)}}
  for(let i=0;i<F.length-1;i++){const a=F[i],b=F[i+1];dk.push(a.p[0]+X,a.p[1]+.13,a.p[2]+Z,b.p[0]+X,b.p[1]+.13,b.p[2]+Z,hw)}}
function chunk(r,ci,cj,full){
  const m=r.meta,X=ci*C,Z=cj*C,id=cj*m.nx+ci,g=new Geo(),out={},T=[];
  // Gelände
  const st=full?1:4,n=64/st+1,NV=n*n+4*n,p=new Float32Array(NV*3),nn=new Int8Array(NV*4),ix=[];let k=0;const put=(i,j,dy)=>{const gx=ci*64+i*st,gz=cj*64+j*st,y=r.at(gx,gz),ax=r.at(gx-1,gz)-r.at(gx+1,gz),az=r.at(gx,gz-1)-r.at(gx,gz+1),l=Math.hypot(ax,16,az);p[3*k]=i*st*G;p[3*k+1]=y-dy;p[3*k+2]=j*st*G;nn[4*k]=ax/l*127;nn[4*k+1]=16/l*127;nn[4*k+2]=az/l*127;return k++};
  for(let j=0;j<n;j++)for(let i=0;i<n;i++)put(i,j,0);
  for(let j=0;j<n-1;j++)for(let i=0;i<n-1;i++){const a=j*n+i;ix.push(a,a+n,a+1,a+1,a+n,a+n+1)}
  const sk=(f)=>{const s=k;for(let i=0;i<n;i++)put(...f(i),full?3:14);for(let i=0;i<n-1;i++){const[a0,b0]=f(i),[a1,b1]=f(i+1),A=b0*n+a0,B=b1*n+a1;ix.push(A,B,s+i,B,s+i+1,s+i,A,s+i,B,B,s+i,s+i+1)}};
  sk(i=>[i,0]);sk(i=>[i,n-1]);sk(i=>[0,i]);sk(i=>[n-1,i]);out.t={p,n:nn,i:new Uint16Array(ix)};
  // Gebäude
  const col=[],top=[];for(const b of r.cb[id]){const q=building(r,b,g,X,Z,col);if(q)top.push(q.top,q.P.length,...q.P.flat())}
  const dk=[];for(const b of r.cbr[id])bridge(r,r.L[b],g,X,Z,dk);
  out.b=g.out();out.col=new Float32Array(col);out.top=new Float32Array(top);out.dk=new Float32Array(dk);
  // Wasser
  const wp=[],wi=[],wm=new Map();const wv=(i,j)=>{const q=j*65+i;if(wm.has(q))return wm.get(q);let y=r.level(ci*64+i,cj*64+j);if(y==null){let s=0,c=0;for(let b=-1;b<2;b++)for(let a=-1;a<2;a++){const v=r.level(ci*64+i+a,cj*64+j+b);if(v!=null){s+=v;c++}}y=c?s/c:null}if(y==null)return-1;const e=wp.length/3;wp.push(i*G,y,j*G);wm.set(q,e);return e};
  for(let j=0;j<64;j++)for(let i=0;i<64;i++){let any=0;for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]])if(r.level(ci*64+i+a,cj*64+j+b)!=null)any++;if(any<2)continue;const q=[wv(i,j),wv(i+1,j),wv(i,j+1),wv(i+1,j+1)];if(q.includes(-1))continue;wi.push(q[0],q[2],q[1],q[1],q[2],q[3])}
  if(wi.length)out.w={p:new Float32Array(wp),i:new Uint16Array(wi)};
  // Bäume: Kataster + Waldflächen
  const blocked=(x,z)=>{for(const i of r.cl[id]){const l=r.L[i],w=RW[l.k]/2+1.2;for(let q=l.a;q<l.a+l.n-1;q++){const ax=r.rp[2*q]/10,az=r.rp[2*q+1]/10,bx=r.rp[2*q+2]/10,bz=r.rp[2*q+3]/10,dx=bx-ax,dz=bz-az,t=clamp(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz||1),0,1);if(Math.hypot(ax+dx*t-x,az+dz*t-z)<w)return true}}return false};
  for(const i of r.ct[id]){const x=r.tp[2*i]/10,z=r.tp[2*i+1]/10,h=hash(i,7);T.push(x-X,r.y(x,z),z-Z,7+h*8,h>.93?1:0,hash(i,3)*6.28)}
  const F=r.ca[id].map(i=>r.A[i]).filter(a=>a.k===3||a.k===13);if(F.length){const S=128,c=new OffscreenCanvas(S,S),x=c.getContext('2d',{willReadFrequently:true});x.setTransform(S/C,0,0,S/C,-X*S/C,-Z*S/C);x.fillStyle='#fff';for(const a of F){x.beginPath();path(x,r.ap,a.a,a.n);for(const[o,q]of a.h)path(x,r.ap,o,q);x.fill('evenodd')}const d=x.getImageData(0,0,S,S).data,sp=8.5;for(let z=sp/2;z<C;z+=sp)for(let q=sp/2;q<C;q+=sp){const hx=(X+q)*10|0,hz=(Z+z)*10|0,a=q+(hash(hx,hz)-.5)*7,b=z+(hash(hz,hx)-.5)*7;if(a<0||b<0||a>=C||b>=C||!d[4*((b*S/C|0)*S+(a*S/C|0))])continue;if(r.level(Math.round((X+a)/G),Math.round((Z+b)/G))!=null)continue;if(full&&blocked(X+a,Z+b))continue;const h=hash(hx+5,hz+9);T.push(a,r.y(X+a,Z+b),b,13+h*13,hash(hx>>9,hz>>9)*.5+h*.5>.52?1:0,h*77)}}
  out.tr=new Float32Array(T);
  const O=[];for(const i of r.co[id]){const x=r.op[2*i]/10,z=r.op[2*i+1]/10;let a=0;// zur nächsten Strasse ausrichten
    if(r.ok[i]!==5&&r.ok[i]!==6){let bd=1e9;for(const li of r.cl[id]){const l=r.L[li];if(l.k>8&&l.k!==11&&l.k!==16)continue;for(let q=l.a;q<l.a+l.n-1;q++){const ax=r.rp[2*q]/10,az=r.rp[2*q+1]/10,dx=r.rp[2*q+2]/10-ax,dz=r.rp[2*q+3]/10-az,t=clamp(((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz||1),0,1),ex=ax+dx*t-x,ez=az+dz*t-z,d=Math.hypot(ex,ez);if(d<bd){bd=d;a=Math.atan2(ex,ez)}}}}
    O.push(r.ok[i],x-X,r.y(x,z),z-Z,a)}
  out.ob=new Float32Array(O);return out}
const xfer=o=>{const s=new Set();const f=v=>{if(!v)return;if(ArrayBuffer.isView(v))s.add(v.buffer);else if(typeof v==='object'&&!(v instanceof ImageBitmap)&&v.constructor===Object)Object.values(v).forEach(f);else if(v instanceof ImageBitmap)s.add(v)};f(o);return[...s]};
onmessage=async e=>{const d=e.data;try{if(!noiseC)tex();let o;
  if(d.t==='region'){o=await loadRegion(d.id,d.base);postMessage({q:d.q,o});return}
  if(d.t==='drop'){delete R[d.id];o=1;postMessage({q:d.q,o});return}
  if(d.t==='chunk')o=chunk(R[d.id],d.i,d.j,d.full);
  if(d.t==='paint')o={im:paint(R[d.id],d.i,d.j,d.s)};
  postMessage({q:d.q,o},xfer(o))}catch(x){postMessage({q:d.q,err:String(x&&x.stack||x)})}};
