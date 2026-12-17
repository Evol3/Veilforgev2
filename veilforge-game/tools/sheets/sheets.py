"""Turn a character concept sheet into a moving battle sprite.
Put the picture in tools/sheets/in/<id>.png, add its two poses below (box in the picture, rough outline in 0-774, and keep: parts as dark as the backdrop, such as black hair), then run:  python3 tools/sheets/sheets.py
Writes dist/art/s-<id>.js: 8 x 8 frames of 224 x 168, feet at 92,152. List the id in HI in src/view/sprite.js."""
import cv2,numpy as np,io,base64,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));W_,H_,FX,FY=224,168,92,152
P=dict(wynn=dict(tall=122,poses=[
 dict(box=(264,620,393,749),foot=(375,668),top=72,keep=[(298,112),(330,84),(395,71),(452,86),(490,122),(499,185),(487,240),(498,302),(470,312),(440,290),(345,300),(330,325),(300,335),(290,372),(255,395),(240,420),(205,418),(191,387),(190,345),(230,300),(236,250),(268,215),(280,160)],line=[(285,130),(330,80),(400,66),(470,90),(502,150),(500,255),(520,285),(560,258),(605,262),(618,300),(648,350),(645,460),(600,500),(560,500),(560,560),(520,598),(505,600),(515,640),(480,668),(300,680),(215,610),(212,602),(180,575),(176,520),(225,465),(220,440),(180,400),(185,330),(260,240),(262,170)]),
 dict(box=(264,777,393,907),foot=(400,668),top=72,keep=[(290,112),(330,86),(400,75),(462,92),(497,137),(499,190),(488,218),(520,245),(545,282),(540,310),(562,345),(577,378),(562,405),(540,398),(528,368),(498,352),(470,300),(440,285),(345,290),(320,300),(296,290),(284,230),(282,170)],line=[(284,130),(330,82),(400,70),(470,92),(500,150),(500,200),(560,265),(590,300),(620,300),(620,355),(575,358),(570,405),(530,395),(530,430),(590,440),(640,490),(632,560),(600,562),(575,540),(590,600),(560,638),(500,640),(490,672),(290,672),(230,630),(222,600),(240,565),(215,568),(165,530),(160,470),(195,420),(190,385),(165,378),(130,375),(105,340),(110,230),(160,205),(155,165),(190,145),(230,170),(262,240),(262,170)])]))
def pose(img,q,k):
  a=img.crop([int(v*k) for v in q['box']]).resize((774,774),Image.LANCZOS);a=np.asarray(a).astype(np.int16);m=np.zeros((774,774),np.uint8);cv2.fillPoly(m,[np.array(q['line'])],255)
  bg=np.median(a[40:60,100:700].reshape(-1,3),0);d=np.abs(a-bg).max(-1);like=((d<15)|((a.max(-1)<46)&(a.min(-1)>30)&(np.mgrid[0:774,0:774][0]>636))).astype(np.uint8);out=(m==0).astype(np.uint8)
  for _ in range(60):out|=cv2.dilate(out,np.ones((3,3),np.uint8))&like
  a8=np.where(out>0,0,255).astype(np.uint8)
  n,l,st,_=cv2.connectedComponentsWithStats(((like>0)&(a8>0)).astype(np.uint8))  # closed gaps, such as under an arm
  for i in range(1,n):
    if st[i,4]>420:a8[l==i]=0
  cv2.fillPoly(a8,[np.array(q['keep'])],255);a8=cv2.morphologyEx(a8,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(a8);a8=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8);a8=cv2.GaussianBlur(cv2.erode(a8,np.ones((3,3),np.uint8)),(0,0),1.6)
  return np.dstack([a.astype(np.uint8),a8])
def frame(im,q,s,dx=0,dy=0,sq=0,lean=0,rot=0,wave=0,ph=0):
  """dx, dy move, sq squashes, lean tips the top, rot turns round the feet, wave ripples cloth and hair"""
  yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32);x=xx-FX-dx;y=yy-FY-dy;c,n=np.cos(-rot),np.sin(-rot);x,y=x*c-y*n,x*n+y*c;up=np.clip(-y/120,0,1.2);x=x/(1+sq)-lean*up*up*30;y=y/(1-sq);w=wave*np.sin(ph+up*5)*np.clip((np.abs(x)-12)/34,0,1);x=x+w;y=y+w*.35
  p=im.astype(np.float32);p[...,:3]*=p[...,3:]/255;r=cv2.remap(cv2.GaussianBlur(p,(0,0),1.1),(x/s+q['foot'][0]).astype(np.float32),(y/s+q['foot'][1]).astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0));a=r[...,3:];r[...,:3]=np.where(a>1,r[...,:3]*255/np.maximum(a,1),0);return np.clip(r,0,255).astype(np.uint8)
T=2*np.pi
def rows(A,B):
  return[[A(sq=-.012*np.cos(T*i/6),wave=2.4,ph=T*i/6,lean=.04*np.sin(T*i/6)) for i in range(6)],
  [A(dy=-3*abs(np.sin(T*i/8)),lean=.22+.06*np.sin(T*i/4),sq=.02*np.cos(T*i/4),wave=3.4,ph=T*i/8) for i in range(8)],
  [A(lean=-.2,sq=.03),A(lean=-.3,sq=.05,dx=-3),B(lean=.35,dx=8,sq=-.03),B(lean=.45,dx=12,wave=3,ph=1),B(lean=.3,dx=9,wave=3,ph=2),B(lean=.1,dx=4,wave=2,ph=3),A(sq=.02)],
  [A(sq=.05),B(sq=.04,dy=0),B(sq=-.04,dy=-5,wave=3,ph=1),B(sq=-.03,dy=-7,wave=4,ph=2.2),B(dy=-4,wave=4,ph=3.4),A(sq=.02)],
  [A(sq=.06,lean=-.1),B(sq=.03),B(lean=.2,dy=-3,wave=4,ph=1),B(lean=.25,dy=-4,wave=4,ph=2),B(lean=.1,wave=3,ph=3),A(sq=.02)],
  [A(sq=.07),A(sq=.03,dy=-3,wave=3,ph=1),B(sq=-.02,dy=-10,wave=4,ph=2),B(sq=-.05,dy=-17,wave=5,ph=3),B(sq=-.05,dy=-20,wave=5,ph=4),B(lean=.25,dx=6,dy=-14,wave=5,ph=5),B(lean=.1,dy=-6,wave=4,ph=6),A(sq=.04)],
  [A(lean=-.5,dx=-5),A(lean=-.6,dx=-8,sq=.04),A(lean=-.2,dx=-3)],
  [A(lean=-.5,dx=-4),A(rot=-.35,dx=4),A(rot=-.85,dx=22,dy=-8),A(rot=-1.3,dx=36,dy=-14),A(rot=-1.5,dx=42,dy=-16),A(rot=-1.5,dx=42,dy=-15)]]
for id,c in P.items():
  f=f'{H}/in/{id}.png'
  if not os.path.exists(f):continue
  src=Image.open(f).convert('RGB');k=src.size[0]/674;I=[pose(src,q,k) for q in c['poses']];g=lambda n:lambda **o:frame(I[n],c['poses'][n],c['tall']/(c['poses'][n]['foot'][1]-c['poses'][n]['top']),**o);S=Image.new('RGBA',(W_*8,H_*8))
  for r,l in enumerate(rows(g(0),g(1))):
    for i,m in enumerate(l):S.paste(Image.fromarray(m),(i*W_,r*H_))
  b=io.BytesIO();S.save(b,'WEBP',quality=88,alpha_quality=92,method=5);open(f'{H}/../../dist/art/s-{id}.js','w').write(f'ART.s.{id}="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"');print(id,len(b.getvalue())//1024,'KB');D=Image.new('RGB',S.size,(70,64,96));D.paste(S,(0,0),S);D.save(f'/tmp/sheet-{id}.png')
