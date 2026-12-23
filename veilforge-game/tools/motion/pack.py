"""Bring a motion sheet into the game.   Run: python3 tools/motion/pack.py <id> [w: the fighter's light is warm, not cold]
Reads art/motion/<id>.jpg and the fighter's older sprite (art/motion/<id>-old.webp, for lying on the ground, kept there the first time).
Writes dist/art/s-<id>.js: 9 x 8 frames of 256 x 192, feet at 105,173. Rows: idle 6, dash 7, combo 9, spin and slam 6, claws and slam 6, special 8, hurt 3 and gathering power 4, knocked down 6.
Writes dist/art/x-<id>.js: the slam and the cross as effects of their own. Then add the id to MOTION in src/view/sprite.js and its effects to src/core/effects.js.
python3 tools/motion/pack.py shared   makes dist/art/x-mo.js, the crater and the ring that everybody uses, from art/motion/kai.jpg"""
import cv2,numpy as np,io,base64,json,sys,os,re,math
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cut import cells,H
W_,H_,FX,FY,UP=256,192,105,173,3
uri=lambda im,q:'data:image/webp;base64,'+(lambda b:(im.save(b,'WEBP',quality=q,method=6),base64.b64encode(b.getvalue()).decode())[1])(io.BytesIO())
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
def effect(im,n,w,h,ax,ay,at,fps,peak,hits,name,own=''):return dict(src=uri(im,82),own=own,role='',pack=own,name=name,chant=None,n=n,fps=fps,w=w,h=h,ax=ax,ay=ay,at=at,peak=peak,hits=hits,loop=False,cols=n,rows=1)
def fighter(id,warm):
  C=cells(id,warm,UP);k=1.62/UP;p=lambda r,c,**o:put(C[r,c],k,**o);old=H+f'art/motion/{id}-old.webp'
  if not os.path.exists(old):open(old,'wb').write(base64.b64decode(re.search(r'base64,([^"]+)',open(H+f'dist/art/s-{id}.js').read()).group(1)))
  O=Image.open(old).convert('RGBA');lie=lambda c:np.asarray(O.crop((c*256,7*192,c*256+256,7*192+192)))
  R=[[p(0,i) for i in range(6)],[p(1,i) for i in range(7)],[p(2,i) for i in(0,1,2,3,4,5,7,8,8)], # frame 7 of the sheet is a cross, and that is for the ultimate alone
    
     [p(3,0),p(3,1),p(3,2),p(3,3),p(4,7),p(2,0)],[p(4,1),p(4,2),p(4,3),p(2,7),p(4,7),p(2,0)],[p(4,0),p(4,1),p(4,2),p(4,3),p(4,4),p(2,7),p(4,7),p(2,0)],
     [p(2,0,lean=-.55,dx=-5),p(2,0,lean=-.8,dx=-10,sq=.03),p(2,0,lean=-.25,dx=-4),p(4,0),p(4,1),p(4,0,dy=-3,sq=-.03),p(4,1,dy=-2)],
     [p(2,0,lean=-.7,dx=-6),p(2,0,rot=-.5,dx=4,dy=-6),p(2,0,rot=-.95,dx=34,dy=-14),lie(3),lie(4),lie(5)]]
  S=Image.new('RGBA',(W_*9,H_*8))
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
