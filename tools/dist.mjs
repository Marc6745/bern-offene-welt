// Baut die fertige Web-Fassung nach dist/ (für Capacitor und zum Hochladen)
import {execSync} from 'node:child_process';import fs from 'node:fs';
execSync('node build.mjs',{stdio:'inherit'});fs.rmSync('dist',{recursive:true,force:true});fs.mkdirSync('dist');
for(const f of['app.js','worker.js','index.html'])fs.copyFileSync('www/'+f,'dist/'+f);fs.cpSync('data','dist/data',{recursive:true});console.log('dist/ ist fertig');
