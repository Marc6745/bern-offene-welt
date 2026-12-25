// Fasst die Kartendateien zu wenigen Paketen zusammen (für das Hochladen als Webseite): dist/ → web/
import fs from 'node:fs';import path from 'node:path';
fs.rmSync('web',{recursive:true,force:true});fs.mkdirSync('web/p',{recursive:true});const G={};
const add=(g,f)=>(G[g]??=[]).push(f);
for(const d of['ch','r','humans'])for(const f of fs.readdirSync('dist/data/'+d).sort()){const m=f.match(/^t_(\d+)_(\d+)/);add(d==='humans'?'leute':d==='r'?'r_'+f.split('.')[0]:m?`t_${m[1]>>1}_${m[2]>>1}`:'basis',d+'/'+f)}
const M={};for(const g in G){let o=0;const B=[];for(const f of G[g]){const b=fs.readFileSync('dist/data/'+f);M[f]=[g,o,b.length];o+=b.length;B.push(b)}fs.writeFileSync('web/p/'+g+'.bin',Buffer.concat(B))}
const shim=`(()=>{const M=${JSON.stringify(M)},B=new URL('p/',self.document?document.baseURI:location.href).href,F=self.fetch.bind(self),C=new Map();self.fetch=async(i,o)=>{const u=typeof i==='string'?i:i.url||String(i),k=u.split('data/').pop(),m=u.includes('data/')&&M[k];if(!m)return F(i,o);let p=C.get(m[0]);if(!p){p=F(B+m[0]+'.bin').then(r=>{if(!r.ok)throw Error('Laden fehlgeschlagen: '+r.status);return r.blob()});p.catch(()=>C.delete(m[0]));C.set(m[0],p);if(C.size>12)C.delete(C.keys().next().value)}const b=(await p).slice(m[1],m[1]+m[2],k.endsWith('.webp')?'image/webp':k.endsWith('.json')?'application/json':'application/octet-stream');return new Response(b,{status:200,headers:{'content-type':b.type,'content-length':String(m[2])}})}})();\n`;
for(const f of['app.js','worker.js'])fs.writeFileSync('web/'+f,shim+fs.readFileSync('dist/'+f,'utf8'));fs.copyFileSync('dist/index.html','web/index.html');
console.log(Object.keys(G).length,'Pakete');
