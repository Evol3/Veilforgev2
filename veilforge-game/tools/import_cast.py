"""Turn full-body pictures into fighters.
Put <id>.jpg/.png/.webp in cast/in, add one row per fighter to cast/cast.csv, then run:  python3 tools/import_cast.py
Works with a plain flat background or a transparent PNG. Writes dist/art/<id>.js, dist/art/t-<id>.js and src/core/extra.js."""
import base64,csv,glob,io,json,os,re,sys
import cv2,numpy as np
from PIL import Image
R=['R','SR','SSR','UR','LR'];E=['fire','water','grass','storm','void'];ROLES=['Finisher','Duelist','Marksman','Vanguard','Skirmisher','Warden','Bulwark'];FX=['pillar','waves','petals','bolts','crescent','beam','orbs']
BASE={'R':(800,121,62),'SR':(920,141,76),'SSR':(1060,170,84),'UR':(1300,186,102),'LR':(1330,225,98)}
MUL={'Finisher':(.96,1.08,.92,112),'Duelist':(.98,1.04,.95,113),'Marksman':(.92,1.06,.82,109),'Vanguard':(1.08,.98,1.06,97),'Skirmisher':(.94,1,.86,120),'Warden':(1.08,.9,1.06,100),'Bulwark':(1.22,.94,1.25,84)}
TINT={'fire':(255,90,43),'water':(34,180,255),'grass':(82,224,138),'storm':(255,210,31),'void':(181,131,255)}
def uri(im,q):
  b=io.BytesIO();im.save(b,'WEBP',quality=q,method=4);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def cutout(p):
  im=Image.open(p)
  if im.mode=='RGBA' and np.asarray(im)[...,3].min()<20:
    a=np.asarray(im);return a[...,:3].copy(),a[...,3].copy()
  rgb=np.asarray(im.convert('RGB')).copy();h,w=rgb.shape[:2];lab=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB).astype(np.int16)
  # background model: smooth colour fitted to the border, so a soft gradient is fine
  m=max(8,w//60);ys,xs=np.mgrid[0:h,0:w];bd=np.zeros((h,w),bool);bd[:m]=bd[:,:m]=bd[:,-m:]=True
  A=lambda x,y:np.stack([np.ones_like(x,dtype=np.float64),x/w,y/h,(x/w)**2,(y/h)**2,x*y/w/h],-1)
  s=np.flatnonzero(bd)[::37];X=A(xs.ravel()[s],ys.ravel()[s]);small=A(*np.meshgrid(np.linspace(0,w,64),np.linspace(0,h,96)))
  d=np.zeros((h,w),np.float32)
  for c in range(3):
    v=lab[...,c].ravel()[s];k=np.linalg.lstsq(X,v,rcond=None)[0];r=np.abs(v-X@k);ok=r<np.percentile(r,80)+1;k=np.linalg.lstsq(X[ok],v[ok],rcond=None)[0]
    d+=(lab[...,c]-cv2.resize((small@k).astype(np.float32),(w,h)))**2
  d=cv2.GaussianBlur(np.sqrt(d),(0,0),1);like=(d<9).astype(np.uint8)
  n,l,st,_=cv2.connectedComponentsWithStats(like);edge=np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]);bg=np.zeros(n,bool);bg[edge]=True
  for i in range(1,n):  # enclosed gaps, such as between an arm and the body
    if st[i,4]>w*h*.00008 and d[l==i].mean()<4:bg[i]=True
  bg[0]=False;fg=(~bg[l]).astype(np.uint8)
  n,l,st,_=cv2.connectedComponentsWithStats(fg);fg=(l==1+st[1:,4].argmax()).astype(np.uint8)
  a=cv2.erode(fg*255,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(a,(0,0),1)
  # pull edge colours from inside, so no grey halo is left
  solid=cv2.erode(fg,np.ones((5,5),np.uint8));ring=((a>0)&(solid==0)).astype(np.uint8);b=cv2.blur(rgb.astype(np.float32)*solid[...,None],(9,9));z=cv2.blur(solid.astype(np.float32),(9,9));ok=(ring>0)&(z>.02);rgb[ok]=(b[ok]/z[ok][:,None]).clip(0,255).astype(np.uint8)
  return rgb,a
def run():
  rows=list(csv.DictReader(open('cast/cast.csv',encoding='utf-8-sig')));out=[];bad=[]
  for r in rows:
    i=r['id'].strip();f=[x for x in glob.glob(f'cast/in/{i}.*')]
    why=[x for x,t in((f'id "{i}" must be small letters and numbers',re.fullmatch('[a-z][a-z0-9]*',i)),('no picture in cast/in',f),('rarity',r['rarity'] in R),('element',r['element'] in E),('role',r['role'] in ROLES),('effect',r['effect'] in FX),('pool must be yes or raid',r['pool'] in('yes','raid'))) if not t]
    if why:bad.append(f"{r['name']}: {', '.join(why)}");continue
    rgb,a=cutout(f[0]);y=np.flatnonzero((a>60).any(1));x=np.flatnonzero((a>60).any(0));rgb=rgb[y[0]:y[-1]+1,x[0]:x[-1]+1];a=a[y[0]:y[-1]+1,x[0]:x[-1]+1];h,w=a.shape
    W,H=900,1350;k=min(W*.96/w,H*.97/h);im=Image.fromarray(np.dstack([rgb,a])).resize((int(w*k),int(h*k)),Image.LANCZOS)
    xs=np.flatnonzero((a[int(h*.02):int(h*.1)]>60).sum(0)>h*.03);hx=(xs.mean() if len(xs) else w/2)*k  # head centre
    C=Image.new('RGBA',(W,H));ox=(W-im.width)//2;oy=H-im.height-8;C.paste(im,(ox,oy));face=[round(float((ox+hx)/W*100),1),round(float((oy+im.height*.075)/H*100),1)]
    t=np.array(TINT[r['element']],float);g=np.linspace(0,1,480)[:,None,None];card=Image.fromarray((np.ones((480,320,1))*(t*.5*(1-g)+t*.1*g)+np.array([14,11,24])).clip(0,255).astype(np.uint8))
    z=480/(im.height*.46);b=im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS);card.paste(b,(int(160-hx*z),34),b)
    os.makedirs('dist/art',exist_ok=True);open(f'dist/art/{i}.js','w').write(f'ART.u.{i}='+json.dumps({'cut':uri(C,84)}));open(f'dist/art/t-{i}.js','w').write(f'ART.t.{i}='+json.dumps(uri(card,80)))
    B,M=BASE[r['rarity']],MUL[r['role']];out.append({'id':i,'name':r['name'],'title':r['title'],'rarity':r['rarity'],'el':r['element'],'role':r['role'],'hp':round(B[0]*M[0]),'atk':round(B[1]*M[1]),'def':round(B[2]*M[2]),'spd':M[3],'ult':r['super'],'sig':r['effect'],'face':face,'cf':[50,22],'flip':False,'full':True,'raid':r['pool']=='raid'});print('ok',i,face)
  open('src/core/extra.js','w',encoding='utf-8').write('// Written by tools/import_cast.py from cast/cast.csv. Do not edit by hand.\nexport const EXTRA=[\n'+',\n'.join(json.dumps(o,ensure_ascii=False) for o in out)+'];\n')
  if bad:print('SKIPPED:\n  '+'\n  '.join(bad));return 1
if __name__=='__main__':sys.exit(run())
