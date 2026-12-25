import {build} from 'esbuild';import fs from 'fs';
const dev=process.argv.includes('--dev');
const o={bundle:true,format:'iife',target:['safari16'],minify:!dev,sourcemap:dev?'inline':false,legalComments:'none'};
fs.mkdirSync('www',{recursive:true});
await build({...o,entryPoints:['src/main.js'],outfile:'www/app.js'});
await build({...o,entryPoints:['src/worker.js'],outfile:'www/worker.js'});
fs.copyFileSync('src/index.html','www/index.html');
