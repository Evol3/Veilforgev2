// Paints every place: node tools/places/places.mjs [names]     Writes art/places/<name>.jpg and dist/art/p-<name>.js
import{createRequire}from'module';import fs from'node:fs';import{execFileSync}from'node:child_process';const{chromium}=createRequire(process.env.PLAYWRIGHT_DIR||import.meta.url)('playwright');
const R=new URL('../../',import.meta.url).pathname,b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.setContent('<body></body>');await p.addScriptTag({content:fs.readFileSync(new URL('paint.js',import.meta.url),'utf8')+';window.go=k=>paint(PLACES[k]).toDataURL("image/jpeg",.93);window.names=Object.keys(PLACES)'});
for(const k of process.argv[2]?process.argv[2].split(','):await p.evaluate(()=>names)){const u=await p.evaluate(k=>go(k),k),f=R+'art/places/'+k+'.jpg';fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));execFileSync('python3',['-c',`import sys,io,base64
from PIL import Image
im=Image.open(sys.argv[1]);b=io.BytesIO();im.resize((1280,672),Image.LANCZOS).save(b,'WEBP',quality=74,method=5);open(sys.argv[2],'w').write('ART.p.${k}="data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+'"');print(sys.argv[3],len(b.getvalue())//1024,'KB')`,f,R+'dist/art/p-'+k+'.js',k],{stdio:'inherit'})}
await b.close();
