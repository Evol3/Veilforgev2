// Paints every place: node tools/places/places.mjs [names]     Writes art/places/<name>.jpg and dist/art/p-<name>.js
import{createRequire}from'module';import fs from'node:fs';import{execFileSync}from'node:child_process';const{chromium}=createRequire(process.env.PLAYWRIGHT_DIR||import.meta.url)('playwright');
const R=new URL('../../',import.meta.url).pathname,b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.setContent('<body></body>');await p.addScriptTag({content:fs.readFileSync(new URL('paint.js',import.meta.url),'utf8')+';const STREETS={};'+fs.readFileSync(new URL('street.js',import.meta.url),'utf8')+';window.go=k=>(STREETS[k]?street(STREETS[k]):paint(PLACES[k])).toDataURL("image/jpeg",.93);window.names=Object.keys(PLACES)'});
for(const k of process.argv[2]?process.argv[2].split(','):await p.evaluate(()=>names)){const u=await p.evaluate(k=>go(k),k),f=R+'art/places/'+k+'.jpg';fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));execFileSync('python3',['-c',`import sys,io,base64,cv2,numpy as np
from PIL import Image
im=cv2.imread(sys.argv[1])
if sys.argv[4]=='1':
  l=cv2.cvtColor(im,cv2.COLOR_BGR2LAB);l[...,0]=cv2.createCLAHE(1.7,(6,4)).apply(l[...,0]);t=np.arange(256)/255.;l[...,0]=cv2.LUT(l[...,0],(255*np.clip((t**1.45)*.94,0,1)).astype('uint8'));im=cv2.cvtColor(l,cv2.COLOR_LAB2BGR);h,w=im.shape[:2];y,x=np.mgrid[0:h,0:w];v=1-.5*np.clip(np.hypot((x-w/2)/(w*.62),(y-h*.5)/(h*.8))-.45,0,1);im=(im*v[...,None]).astype('uint8')
im=cv2.filter2D(im,-1,np.array([[0,-.18,0],[-.18,1.72,-.18],[0,-.18,0]]));im=Image.fromarray(im[:,:,::-1]);b=io.BytesIO();im.resize((1440,756),Image.LANCZOS).save(b,'WEBP',quality=80,method=5);open(sys.argv[2],'w').write('ART.p.${k}="data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+'"');print(sys.argv[3],len(b.getvalue())//1024,'KB')`,f,R+'dist/art/p-'+k+'.js',k,await p.evaluate(k=>STREETS[k]?'0':'1',k)],{stdio:'inherit'})}
await b.close();
