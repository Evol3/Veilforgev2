"""The fighters painted four to a picture in art/women/sheet-1.jpg to sheet-4.jpg (320 x 720 each).
Run: python tools/portraits/women.py      Writes <id>.js (cut-out and painting), t-<id>.js (card) and f-<id>.js (the whole tall painting).
When a bigger solo painting arrives, save it as art/portraits/<id>.jpg (2 wide to 3 tall) and it is used instead."""
import cv2,numpy as np,io,base64,json,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/../../';O=H+'dist/art/'
# place in the sheets, and the eye line in % of the top 2:3 of the painting. These match `face` in src/core/data.js
W=dict(suzume=(0,54,24),hinata=(1,53,25),emiri=(2,57,23),shirase=(3,52,22),mao=(4,59,24.5),kotone=(5,55,23),yoru=(6,53,22),himari=(7,49,26),shizuku=(8,58,24.5),hotaru=(9,54,25),renka=(10,56,20),mio=(12,53,23.5),beniko=(13,52,22.5),sora=(14,54,24.5))
# the same for Grok's mages, knives, beast-folk and elves in art/variety
VAR=['mages','assassins','cat-and-dog-ladies','elves-and-wolf-ladies']
W.update(reika=(100,51,23.5),kagari=(101,51,26),asahi=(102,52,24.5),yomi=(103,49,23.5),rin=(104,55,22),akemi=(105,52,23),toki=(106,44,24),sayo=(107,47,23),mikan=(108,53,28.5),suzuha=(109,53,26.5),kohana=(110,50,26.5),mugi=(111,45,28.5),iori=(112,55,24.5),tsurara=(113,51,26.5),ginka=(114,38,28),kaede=(115,46,24))
import sys
if sys.argv[1:]:W={k:v for k,v in W.items() if k in sys.argv[1:]}
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def big(im,w,h):
  """enlarge a small painting: clean the JPEG noise, enlarge in two steps, then bring the line work back"""
  im=cv2.bilateralFilter(im,5,16,2)
  while im.shape[1]<w:
    s=min(2,w/im.shape[1]);im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.5);im=cv2.addWeighted(im,1.75,b,-.75,0);im=cv2.bilateralFilter(im,5,20,2)
  return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
def cut(im,fx,fy):
  im=cv2.resize(im,(640,960));h,w=im.shape[:2];x,y=int(fx/100*w),int(fy/100*h);s=np.zeros((h,w),np.uint8);cv2.ellipse(s,(x,y-10),(62,86),0,0,360,1,-1);cv2.fillPoly(s,[np.array([[x-30,y+60],[x+30,y+60],[x+90,y+170],[x+80,y+420],[x+110,h],[x-130,h],[x-90,y+420],[x-100,y+170]],np.int32)],1)
  m=np.full((h,w),cv2.GC_PR_BGD,np.uint8);m[s>0]=cv2.GC_FGD;m[cv2.dilate(s,el(120))==0]=cv2.GC_BGD;m[:max(0,y-190)]=cv2.GC_BGD;cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
  a=((m==1)|(m==3)).astype(np.uint8)*255;a=cv2.morphologyEx(a,cv2.MORPH_OPEN,el(3));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,el(9));_,l,_,_=cv2.connectedComponentsWithStats(a);a=np.where(l==l[y,x],255,0).astype(np.uint8);return cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),1.3)
def uri(a,q):b=io.BytesIO();Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB)).save(b,'WEBP',quality=q,method=5);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
tot=0
for k,(i,fx,fy) in W.items():
  solo=H+f'art/portraits/{k}.jpg';p=cv2.imread(H+(f'art/variety/{VAR[i//4-25]}.jpg' if i>99 else f'art/women/sheet-{i//4+1}.jpg'))[:,i%4*320+2:i%4*320+318]
  tall=big(p,800,1800);full=cv2.resize(cv2.imread(solo),(800,1200),interpolation=cv2.INTER_AREA) if os.path.exists(solo) else tall[:1200]
  c=cv2.resize(full,(640,960),interpolation=cv2.INTER_AREA);c=np.dstack([c,cut(full,fx,fy)]);d=dict(cut=uri(c,82),full=uri(full,82));t=uri(cv2.resize(full,(320,480),interpolation=cv2.INTER_AREA),80);f=uri(tall,78)
  open(O+k+'.js','w').write(f'ART.u.{k}='+json.dumps(d));open(H+f'art/cards/t-{k}.js','w').write(f'ART.t.{k}='+json.dumps(t));open(O+f'f-{k}.js','w').write(f'ART.f.{k}='+json.dumps(f));tot+=sum(map(len,d.values()))+len(t)+len(f)
print(tot//1024,'KB')
