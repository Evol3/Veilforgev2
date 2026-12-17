"""The five armies. No letter in front is the Ashen Legion, r Rimeguard, t Thornwild, o Onikage Host, v Voidsworn.
Soldiers: art/grunts/<id>-sheet.png (4 x 4 clear cells: idle, walk, attack, hurt and fall) and <id>.png (the design).
Run: python tools/sheets/grunts.py      Writes dist/art/s-<id>.js (battle sprite) and t-<id>.js (portrait)."""
import os,io,base64,json,cv2,numpy as np
from PIL import Image
import grid as G
A=G.H+'/../../art/grunts/';O=G.H+'/../../dist/art/'
TALL=dict(foot=140,pike=148,wall=142,bolt=136,acol=138,skulk=134,brute=160,serg=152) # how tall each stands
IDS={p+k:h for p in('','r','t','o','v') for k,h in TALL.items()}
GLOW={'':(60,10,18),'r':(120,88,40),'t':(30,84,38),'o':(24,74,104),'v':(120,30,78)} # the light behind each army's portraits, blue green red
MAP=dict(idle=0,walk=[10,11,12,13],atk=[20,20,21,22,22,23,0],s1=[20,20,21,22,23,0],s2=[20,20,21,22,23,0],ult=[20,21,20,21,22,22,23,0],hurt=31,ko=33)
def poses(k):
  im=cv2.imread(A+k+'-sheet.png',cv2.IMREAD_UNCHANGED).astype(np.float32)
  if k=='pike':  # the pointed helm is steel in the design, not white cloth
    v=im[...,:3];l=v.mean(-1);f=np.clip((l-120)/110,0,1)[...,None]*((v.max(-1)-v.min(-1))<50)[...,None];yy=np.arange(im.shape[0])%201;top=((yy<105)|(np.arange(im.shape[0])>603))[:,None,None];im[...,:3]=np.where(top,v*(1-f*.5),v)
  im[...,:3]*=im[...,3:]/255;first=im[:201,:298];ys=np.nonzero(first[...,3].max(1)>40)[0];s=IDS[k]/(ys[-1]-ys[0]);return{r*10+c:(im[r*201:r*201+201,c*298:c*298+298],149,197,s) for r in range(4) for c in range(4)}
def uri(im,q):b=io.BytesIO();im.save(b,'WEBP',quality=q,method=5);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
if __name__=='__main__':
  import sys;IDS={k:h for k,h in IDS.items() if not sys.argv[1:] or k in sys.argv[1:]};D=Image.new('RGB',(2048,768*-(-len(IDS)//2)),(78,74,108));T=Image.new('RGB',(8*160,240*-(-len(IDS)//8)))
  THUMB={}
  for i,k in enumerate(IDS):
    P=poses(k);G.M[k]=MAP;G.poses=lambda _k,extra=0:P;_,S,n=G.make(k);q=S.resize((1024,768),Image.LANCZOS);D.paste(q,(i%2*1024,i//2*768),q)
    im=cv2.imread(A+k+'.png')[...,:3];im=cv2.resize(im,(480,640),interpolation=cv2.INTER_AREA);m=np.zeros(im.shape[:2],np.uint8);L=im.astype(np.int16);plain=((L.max(-1)-L.min(-1)<14)&(L.min(-1)>172)).astype(np.uint8);plain=cv2.morphologyEx(plain,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));n_,l,st,_=cv2.connectedComponentsWithStats(plain);edge=set(np.unique(np.r_[l[0],l[:,0],l[:,-1],l[-1]]))-{0};bg=np.isin(l,[j for j in range(1,n_) if j in edge or st[j,4]>900]);
    if k[0]=='r' and k not in TALL: # white fur on a white page: grow the cut from the edges of the drawing instead of by colour
      e=set(np.unique(np.r_[l[0],l[:,0],l[:,-1],l[-1]]))-{0};out=np.isin(l,list(e));gm=np.where(out,2,3).astype(np.uint8);gm[cv2.erode(out.astype(np.uint8),np.ones((25,25)))>0]=0;gm[cv2.erode((~out).astype(np.uint8),np.ones((9,9)))>0]=1;yy,xx=np.mgrid[0:640,0:480];gm[(abs(xx-240)<55)&(yy>215)&(yy<500)]=1
      cv2.grabCut(im,gm,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);f=((gm==1)|(gm==3)).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));bg=f==0
    a=cv2.GaussianBlur(cv2.erode((~bg).astype(np.float32),np.ones((3,3))),(0,0),.8)[...,None]
    yy,xx=np.mgrid[0:480,0:320].astype(np.float32);g=np.exp(-(((xx-160)/150)**2+((yy-170)/190)**2));c0=(60,16,120) if len(k)==len(k.lstrip('rtov')) else GLOW[k[0]];B=np.dstack([20+c0[0]*g*.8,14+c0[1]*g*.8,22+c0[2]*g*.8]) if k not in TALL else np.dstack([22+26*g,14+16*g,26+120*g]);x0=80 if 'brute' not in k else 70;c=im[:440,x0:x0+320].astype(np.float32);al=a[:440,x0:x0+320];B[40:480]=B[40:480]*(1-al)+c*al;B=np.clip(B,0,255).astype(np.uint8)
    p=Image.fromarray(B[...,::-1]);THUMB[k]=uri(p,80);T.paste(p.resize((160,240)),(i%8*160,i//8*240))
  # one portrait file for each army. Run for a whole army at a time
  for a in('','r','t','o','v'):
    l=[a+j for j in TALL if a+j in THUMB]
    if len(l)==8:open(O+'t-army'+a+'.js','w').write(''.join(f'ART.t.{k}={json.dumps(THUMB[k])};' for k in l))
  import tempfile;D.save(tempfile.gettempdir()+'/grunts.png');T.save(tempfile.gettempdir()+'/grunts-t.png')
