"""Bring a motion sheet into the game.   Run: python3 tools/motion/pack.py <id> [w: the fighter's light is warm, not cold]
Reads art/motion/<id>.jpg and <id>-fall.jpg (hurt, knocked back, falling, getting up). Without the second one, the fighter's older sprite (<id>-old.webp, kept there the first time) does the lying down.
Writes dist/art/s-<id>.js: 9 x 10 frames of 256 x 192, feet at 105,173. Rows: idle 6, dash 7, combo 9, spin and slam 6, claws and slam 6, special 8, hurt 3 and gathering power 4, launched and fallen 9, knocked back 6, getting up 9.
Writes dist/art/x-<id>.js: the slam and the cross as effects of their own. Then add the id to MOTION in src/view/sprite.js and its effects to src/core/effects.js.
python3 tools/motion/pack.py shared   makes dist/art/x-mo.js, the crater and the ring that everybody uses, from art/motion/kai.jpg"""
import cv2,numpy as np,io,base64,json,sys,os,re,math
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut import cells,H
W_,H_,FX,FY,UP=256,192,105,173,3
uri=lambda im,q:'data:image/webp;base64,'+(lambda b:(im.save(b,'WEBP',quality=q,method=6 if q>80 else 4,**({} if q>80 else {'alpha_quality':q})),base64.b64encode(b.getvalue()).decode())[1])(io.BytesIO())
def un(r):
  a=r[...,3:];r=r.copy();r[...,:3]=np.where(a>1,r[...,:3]*255/np.maximum(a,1),0);return np.clip(r,0,255).astype(np.uint8)[...,[2,1,0,3]]
def put(cell,s,dx=0,dy=0,lean=0,rot=0,sq=0,w=W_,h=H_,fx=FX,fy=FY):
  z,cx,gy=cell;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);x=xx-fx-dx;y=yy-fy-dy;c,q=math.cos(-rot),math.sin(-rot);x,y=x*c-y*q,x*q+y*c;up=np.clip(-y/145,0,1.2);x=x/(1+sq)-lean*up*up*34;y=y/(1-sq)
  m=z if s>1 else cv2.GaussianBlur(z,(0,0),max(.01,.42/s*.6));r=cv2.remap(m,(x/s+cx).astype(np.float32),(y/s+gy).astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0))
  l=cv2.GaussianBlur(r,(0,0),1.1);r[...,:3]=np.clip(r[...,:3]*1.55-l[...,:3]*.55,0,None);r[...,:3]=np.minimum(r[...,:3],r[...,3:]);return un(r) # a little sharper
def strip(cs,s,w,h,fx,fy):
  S=Image.new('RGBA',(w*len(cs),h))
  for i,c in enumerate(cs):S.paste(Image.fromarray(put(c,s,w=w,h=h,fx=fx,fy=fy)),(i*w,0))
  return S
def effect(im,n,w,h,ax,ay,at,fps,peak,hits,name,own='',q=82):return dict(src=uri(im,q),own=own,role='',pack=own,name=name,chant=None,n=n,fps=fps,w=w,h=h,ax=ax,ay=ay,at=at,peak=peak,hits=hits,loop=False,cols=n,rows=1)
STANCE=['ginka'] # whose second sheet ends its first row in a cleaner fighting stance than the first sheet has
def fighter(id,warm):
  C=cells(id,warm,UP);k=1.62/UP;p=lambda r,c,**o:put(C[r,c],k,**o);down=[os.path.exists(H+f'art/motion/{id}-fall.{e}') for e in('png','jpg')]
  if any(down):
    Q=cells(id+'-fall',warm,UP);f=lambda r,c,**o:put(Q[r,c],k,**o)
    hurt=[f(0,1),f(0,2),f(0,4)];ko=[f(2,0),f(2,1),f(2,2),f(2,3),f(2,4),f(2,5),f(3,2),f(2,7),f(3,3)];heavy=[f(1,1),f(1,2),f(1,3),f(1,4),f(1,5),f(1,6)];rise=[f(3,3),f(3,5),f(3,6),f(3,7),f(4,0),f(4,2),f(4,4),f(4,5),f(4,7)]
  else: # no second sheet yet: leaning, and the older sprite for lying down
    old=H+f'art/motion/{id}-old.webp'
    if not os.path.exists(old):open(old,'wb').write(base64.b64decode(re.search(r'base64,([^"]+)',open(H+f'dist/art/s-{id}.js').read()).group(1)))
    O=Image.open(old).convert('RGBA');lie=lambda c:np.asarray(O.crop((c*256,7*192,c*256+256,7*192+192)))
    hurt=[p(2,0,lean=-.55,dx=-5),p(2,0,lean=-.8,dx=-10,sq=.03),p(2,0,lean=-.25,dx=-4)];ko=[p(2,0,lean=-.7,dx=-6),p(2,0,rot=-.5,dx=4,dy=-6),p(2,0,rot=-.95,dx=34,dy=-14),lie(3),lie(4)]+[lie(5)]*4
    heavy=[hurt[1],hurt[1],hurt[0],p(4,7),p(4,7),hurt[2]];rise=[lie(5),lie(4),lie(3),p(4,7),p(4,7),p(4,7),p(2,0),p(4,0),p(4,1)]
  idle=[f(0,i) for i in(5,5,4,3,3,4)] if any(down) and id in STANCE else [p(0,i) for i in range(6)]
  R=[idle,[p(1,i) for i in range(7)],[p(2,i) for i in(0,1,2,3,4,5,8,8,8)], # frames 7 and 8 of the sheet are crosses, and those are for the ultimate alone
    
     [p(3,0),p(3,1),p(3,2),p(3,3),p(4,7),p(2,0)],[p(4,1),p(4,2),p(4,3),p(2,8),p(4,7),p(2,0)],[p(4,0),p(4,1),p(4,2),p(4,3),p(4,4),p(2,7),p(4,7),p(2,0)],
     hurt+[p(4,0),p(4,1),p(4,0,dy=-3,sq=-.03),p(4,1,dy=-2)],ko,heavy,rise]
  S=Image.new('RGBA',(W_*9,H_*10))
  for r,l in enumerate(R):
    for c,z in enumerate(l):S.paste(Image.fromarray(z),(c*W_,r*H_))
  open(H+f'dist/art/s-{id}.js','w').write(f'ART.s.{id}='+json.dumps(uri(S,84)))
  X={}
  X[id+'-slam']=effect(strip([C[3,4],C[3,6],C[3,5],C[3,7]],2/UP,264,236,132,214),4,264,236,132,214,'ground',11,0,[0],'Slam',id)
  mid=lambda c:(c[0],c[1],c[2]-51*UP);X[id+'-cross']=effect(strip([mid(C[4,5]),mid(C[4,6])],2.1/UP,280,240,140,120),2,280,240,140,120,'center',9,0,[0],'Cross',id)
  open(H+f'dist/art/x-{id}.js','w').write('ART.x='+json.dumps(X));return S
def shared():
  C=cells('kai',True,UP);X={'mo-crater':effect(strip([C[3,4],C[3,5],C[3,6],C[3,7]],2/UP,264,236,132,214),4,264,236,132,214,'ground',11,0,[0],'Crater')};open(H+'dist/art/x-mo.js','w').write('ART.x='+json.dumps(X))
if __name__=='__main__':
  a=sys.argv
  if a[1]=='shared':shared()
  else:
    S=fighter(a[1],len(a)>2);D=Image.new('RGB',S.size,(90,120,170));D.paste(S,(0,0),S);D.save('/tmp/motion.png');print('/tmp/motion.png',os.path.getsize(H+f'dist/art/s-{a[1]}.js')//1024,'KB',os.path.getsize(H+f'dist/art/x-{a[1]}.js')//1024,'KB')
