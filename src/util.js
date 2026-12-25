export const clamp=(x,a,b)=>x<a?a:x>b?b:x, lerp=(a,b,t)=>a+(b-a)*t, smooth=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};
export const TAU=Math.PI*2;
export const angDiff=(a,b)=>{let d=(b-a)%TAU;if(d>Math.PI)d-=TAU;if(d<-Math.PI)d+=TAU;return d};
export const hash=(x,y=0)=>{let h=(Math.imul(x|0,374761393)+Math.imul(y|0,668265263))|0;h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296};
export function rng(s){s=s|0;return()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296}}
const T={u1:Uint8Array,i2:Int16Array,u2:Uint16Array,i4:Int32Array,u4:Uint32Array,f4:Float32Array};
export async function loadPack(url){
  const r=await fetch(url);if(!r.ok)throw new Error(url+' '+r.status);
  let buf=await r.arrayBuffer();const h=new Uint8Array(buf,0,2);
  if(h[0]===0x1f&&h[1]===0x8b)buf=await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const n=new DataView(buf).getUint32(4,true),J=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,8,n))),o={meta:J.meta};
  for(const a of J.arrays){const C=T[a.t];let d;
    if(C.BYTES_PER_ELEMENT===2){const s=new Uint8Array(buf,8+n+a.o,a.l*2),q=new Uint8Array(a.l*2);for(let i=0;i<a.l;i++){q[2*i]=s[i];q[2*i+1]=s[a.l+i]}d=new C(q.buffer)}
    else d=new C(buf.slice(8+n+a.o,8+n+a.o+a.l*C.BYTES_PER_ELEMENT));
    if(a.e==='d')for(let i=1;i<a.l;i++)d[i]+=d[i-1];
    if(a.e==='x')for(let i=2;i<a.l;i++)d[i]+=d[i-2];
    if(a.e==='g'){const[H,W]=a.s;for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;d[i]+=x?(y?d[i-1]+d[i-W]-d[i-W-1]:d[i-1]):(y?d[i-W]:0)}o[a.n+'S']=a.s}
    o[a.n]=d}
  return o}
// Höhe auf dem Dreiecksgitter (gleiche Diagonale wie die Meshes)
export function triH(get,fx,fz){const x=Math.floor(fx),z=Math.floor(fz),u=fx-x,v=fz-z,a=get(x,z),b=get(x+1,z),c=get(x,z+1),d=get(x+1,z+1);return u+v<=1?a+(b-a)*u+(c-a)*v:d+(c-d)*(1-u)+(b-d)*(1-v)}
export const RW=[11,9,8.5,7.5,7,6,5,3.6,6,2.8,2.5,2,1.5,2,3,3,2,3];
