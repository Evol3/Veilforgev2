// Runs the eight parts of run.mjs, three at a time, and prints them in order
import {spawn} from 'node:child_process';import {fileURLToPath} from 'node:url';
const file=fileURLToPath(new URL('run.mjs',import.meta.url)),out={},left=['6','3','5','2','1','7','8','4'];let bad=0;
const run=n=>new Promise(r=>{const c=spawn(process.execPath,[file,n]);out[n]='';for(const s of[c.stdout,c.stderr])s.on('data',d=>out[n]+=d);c.on('close',k=>{if(k)bad=1;r()})});
await Promise.all([0,1,2].map(async()=>{while(left.length)await run(left.shift())}));for(const n in out)console.log(`part ${n}\n${out[n].trimEnd()}`);process.exitCode=bad;
