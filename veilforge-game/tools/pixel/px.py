"""Pixel fighter maker: one skeleton, one light, one outline rule. Characters are outfits plus palettes."""
import math,numpy as np,cv2
from PIL import Image
W,H,GX,GY=112,84,46,76   # frame size, ground point
OUT=(18,14,28)
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
def ramp(*c):return[hx(x) for x in c]            # dark, mid, light, (highlight)
S=8
def mask(poly):
  m=np.zeros((H*S,W*S),np.uint8);cv2.fillPoly(m,[np.round((np.array(poly,float)+.0)*S).astype(np.int32)],255)
  return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)>118
def cap(a,b,ra,rb):  # tapered limb
  m=np.zeros((H*S,W*S),np.uint8);n=14
  for i in range(n+1):
    t=i/n;cv2.circle(m,(int((a[0]+(b[0]-a[0])*t)*S),int((a[1]+(b[1]-a[1])*t)*S)),int((ra+(rb-ra)*t)*S),255,-1)
  return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)>118
def sh(m,dx,dy):
  o=np.zeros_like(m);ys,xs=np.nonzero(m);ys+=dy;xs+=dx;k=(ys>=0)&(ys<H)&(xs>=0)&(xs<W);o[ys[k],xs[k]]=True;return o
class Cv:
  def __init__(s):s.c=np.zeros((H,W,3),np.uint8);s.a=np.zeros((H,W),bool);s.fx=np.zeros((H,W,4),np.uint8);s.fb=np.zeros((H,W,4),np.uint8)
  def part(s,m,r,d=2,l=1,line=True,back=False):
    if not m.any():return
    if line:
      o=(sh(m,1,0)|sh(m,-1,0)|sh(m,0,1)|sh(m,0,-1))&~m;s.c[o&s.a]=[int(v*.42) for v in r[0]];s.c[o&~s.a]=OUT;s.a|=o
    q=[[int(v*.72) for v in c] for c in r] if back else r
    s.c[m]=q[1];dark=m&~sh(m,d,-d+0 if d>1 else -1);s.c[m&~sh(m,d,-1)]=q[0]
    if l:s.c[m&~sh(m,-l,1)&sh(m,d,-1)]=q[2]
    s.a|=m
  def dot(s,x,y,c):
    x,y=int(round(x)),int(round(y))
    if 0<=x<W and 0<=y<H:s.c[y,x]=c;s.a[y,x]=True
  def img(s):
    a=s.a.copy();o=(sh(a,1,0)|sh(a,-1,0)|sh(a,0,1)|sh(a,0,-1))&~a
    out=s.fb.copy();v=np.dstack([s.c,np.full((H,W),255,np.uint8)]);out[a]=v[a];f=s.fx[...,3]>0;out[f]=s.fx[f];return Image.fromarray(out)
def pol(p,a,n):return(p[0]+math.sin(a)*n,p[1]+math.cos(a)*n)
def ik(h,f,a,b):
  dx,dy=f[0]-h[0],f[1]-h[1];d=min(math.hypot(dx,dy),a+b-.01);t=math.atan2(dx,dy);k=math.acos(max(-1,min(1,(a*a+d*d-b*b)/(2*a*d))));return pol(h,t+k,a)
def rot(pts,o,a,k=1):  # head/torso space -> frame
  c,s=math.cos(a),math.sin(a);return[(o[0]+(x*c-y*s)*k,o[1]+(x*s+y*c)*k) for x,y in pts]
# ---- poses: hip x,y; lean; head tilt; near arm(upper,fore); far arm; feet near/far (x,y); weapon angle; sway; fx
R=math.radians
def P(h=(0,0),t=4,hd=0,n=(20,55),f=(-5,60),fn=(-6,0),ff=(6,0),w=90,s=0,e=0,k=0,eye=0,by=0):return dict(h=h,t=t,hd=hd,n=n,f=f,fn=fn,ff=ff,w=w,s=s,e=e,k=k,eye=eye,by=by)
def idle(i,n=6):
  u=math.sin(i/n*2*math.pi);return P(h=(0,round(.9+.9*u)),t=7+1.5*u,hd=-3,n=(-8+3*u,62),f=(28+3*u,70),fn=(-9,0),ff=(8,0),w=112+2*u,s=math.sin((i-1.2)/n*2*math.pi))
def walk(i,n=8):
  a=i/n*2*math.pi;g=lambda q:(11*math.cos(q),-max(0,5*math.sin(-q)));return P(h=(0,round(abs(math.sin(a))*-1.4+1)),t=12,hd=-5,n=(-25*math.cos(a),45),f=(25*math.cos(a),50),fn=g(a),ff=g(a+math.pi),w=100,s=math.sin(a*2)*.8+.8)
ATK=[P(h=(-2,2),t=-4,n=(-70,60),f=(45,40),fn=(-11,0),ff=(8,0),w=215,s=-.6),P(h=(-4,3),t=-12,hd=6,n=(-150,35),f=(60,30),fn=(-12,0),ff=(7,-2),w=205,s=-1),
 P(h=(5,4),t=20,hd=-8,n=(105,10),f=(-35,40),fn=(-12,0),ff=(17,0),w=118,s=1.6,e=1),P(h=(8,5),t=28,hd=-12,n=(62,8),f=(-50,40),fn=(-12,0),ff=(19,0),w=62,s=2,e=2),
 P(h=(8,5),t=26,hd=-12,n=(40,5),f=(-50,45),fn=(-12,0),ff=(19,0),w=38,s=1.4,e=3),P(h=(5,3),t=16,hd=-6,n=(20,30),f=(-10,55),fn=(-11,0),ff=(14,0),w=60,s=.6),P(h=(1,1),t=9,n=(0,55),f=(20,65),fn=(-9,0),ff=(9,0),w=100,s=.1)]
HURT=[P(h=(-3,1),t=-14,hd=-14,n=(45,50),f=(60,40),fn=(-9,0),ff=(9,-2),w=70,s=1.5,eye=1),P(h=(-6,2),t=-20,hd=-18,n=(60,40),f=(75,30),fn=(-13,0),ff=(5,-3),w=60,s=2,eye=1),P(h=(-3,1),t=-6,hd=-4,n=(20,55),f=(40,60),fn=(-11,0),ff=(6,0),w=95,s=.6,eye=1)]
DEAD=[P(h=(-4,2),t=-16,hd=-14,n=(50,40),f=(65,30),fn=(-11,0),ff=(6,0),w=60,s=1.6,eye=1),P(h=(-3,8),t=4,hd=14,n=(20,30),f=(25,30),fn=(-14,0),ff=(6,0),w=50,s=.5,eye=1),P(h=(-2,12),t=24,hd=24,n=(10,20),f=(30,10),fn=(-18,0),ff=(6,0),w=80,s=0,eye=1),P(h=(-2,12),t=26,hd=26,n=(8,20),f=(30,10),fn=(-18,0),ff=(6,0),w=80,eye=1,k=.25),P(h=(-2,12),t=26,hd=26,n=(8,20),f=(30,10),fn=(-18,0),ff=(6,0),w=80,eye=1,k=.55),P(h=(-2,12),t=26,hd=26,n=(8,20),f=(30,10),fn=(-18,0),ff=(6,0),w=80,eye=1,k=.85)]
ANIM={'IDLE':[idle(i) for i in range(6)],'WALK':[walk(i) for i in range(8)],'ATTACK':ATK,'HURT':HURT,'KO':DEAD}
def arc(cv,o,r0,r1,a0,a1,col,seed=0,thin=1.):
  yy,xx=np.mgrid[0:H,0:W];dx,dy=xx-o[0],yy-o[1];r=np.hypot(dx,dy*1.06);a=np.degrees(np.arctan2(dx,dy));t=(a-a0)/(a1-a0);ok=(t>=0)&(t<=1)
  mid=r1;wd=(r1-r0)*np.sin(np.clip(1-t,0,1)**.7*math.pi*.5+.0)*np.clip((1-np.abs(2*t-1)**6),0,1)*thin;b=ok&(r<=mid)&(r>=mid-wd)
  rng=np.random.default_rng(seed)
  for m,c in((b,col[0]),(b&(r>mid-wd*.72),col[1]),(b&(r>mid-wd*.38),col[2])):cv.fx[m]=(*c,255)
  for _ in range(16):
    q=R(a0+(a1-a0)*rng.random());rr=r1+rng.integers(-3,6);x,y=int(o[0]+math.sin(q)*rr),int(o[1]+math.cos(q)*rr)
    if 1<x<W-1 and 1<y<H-1:cv.fx[y,x]=(*col[int(rng.integers(1,3))],255)
def line(cv,a,b,w,c):
  n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))+1;yy,xx=np.mgrid[0:H,0:W];dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)+1e-6;u=((xx-a[0])*dx+(yy-a[1])*dy)/L/L;d=np.abs((xx-a[0])*dy-(yy-a[1])*dx)/L;k=(u>=0)&(u<=1);ww=w*(1-np.abs(2*u-1)**3)
  for f,q in((1,c[0]),(.62,c[1]),(.3,c[2])):cv.fx[k&(d<=ww*f)]=(*q,255)
def ball(cv,o,r,c,seed=1):
  yy,xx=np.mgrid[0:H,0:W];d=np.hypot(xx-o[0],yy-o[1])
  for f,q in((1,c[0]),(.74,c[1]),(.45,c[2])):cv.fx[d<=r*f]=(*q,255)
  rng=np.random.default_rng(seed)
  for _ in range(int(r*1.6)):
    q=rng.random()*6.28;k=r*(1.25+rng.random()*.9);x,y=int(o[0]+math.cos(q)*k),int(o[1]+math.sin(q)*k)
    if 1<x<W-1 and 1<y<H-1:cv.fx[y,x]=(*c[1+int(rng.integers(0,2))],255)
def extra(cv,ch,e,nh,fh,s,a):
  k,v=e;c=ch.fx;d=(math.sin(a),math.cos(a));rng=np.random.default_rng(int(v*10)+3)
  if k=='th':line(cv,(nh[0]+4,nh[1]),(min(W-2,nh[0]+46*min(1,v+.3)),nh[1]),3.4*v,c)
  elif k=='mz':
    m=(nh[0]+d[0]*30,nh[1]+d[1]*30-1);ball(cv,m,3+4*v,c);line(cv,m,(W-2,m[1]+d[1]*8),2.6*v,c)
  elif k=='sh':line(cv,(nh[0]+4,nh[1]),(nh[0]+d[0]*56,nh[1]+d[1]*56),2.4*v,c)
  elif k=='dr':
    if v>.7:ball(cv,(nh[0]+d[0]*7,nh[1]+d[1]*7),2.6,c)
  elif k=='or':ball(cv,(nh[0],nh[1]-4-3*v),2.5+4.5*v,c,int(v*9))
  elif k=='bl':ball(cv,(nh[0]+7+4*v,nh[1]),3+5*v,c,int(v*9));line(cv,(nh[0]+10,nh[1]),(min(W-2,nh[0]+14+26*v),nh[1]),3.2*v,c)
  elif k=='gs':
    o=(min(W-16,nh[0]+18),GY+1)
    for i in range(-4,5):
      h=(16-abs(i)*3)*v*(.7+.5*rng.random());x=o[0]+i*3.4;line(cv,(x,o[1]),(x+i*1.1,o[1]-h),1.7,c)
  elif k=='sp':
    yy,xx=np.mgrid[0:H,0:W];r=np.hypot((xx-s[0]),(yy-s[1]-6)*2.5);q=(np.degrees(np.arctan2(yy-s[1]-6,xx-s[0]))+360+v*200)%360;w=7*np.sin(np.clip(q/300,0,1)*math.pi)*v
    for f,z in((1,c[0]),(.66,c[1]),(.3,c[2])):cv.fx[(r<31)&(r>31-w*f)&(yy>s[1]+2)]=(*z,255)
  elif k=='mn':  # a moon sliver
    yy,xx=np.mgrid[0:H,0:W];o=(s[0]+6,s[1]+5);d1=np.hypot(xx-o[0],yy-o[1]);d2=np.hypot(xx-o[0]+9,yy-o[1]+2);r=30*(.7+.3*v);m=(d1<r)&(d2>r-1)&(yy>o[1]-28*v)&(yy<o[1]+26*v)
    for f,z in((0,c[0]),(2,c[1]),(5,c[2])):cv.fx[m&(d2>r-1+f)]=(*z,255)
  elif k=='cl':  # claw marks
    for i in(-1,0,1):
      o=(s[0]+20+i*7,s[1]+4)
      for f,z in((1,c[0]),(.6,c[1]),(.28,c[2])):
        for j in range(int(30*v)):
          u=j/30;x=o[0]+8*math.sin(u*3.1)-4+i*2;y=o[1]-16+u*32;w=3*math.sin(u*3.14)*f
          for q in range(-int(w),int(w)+1):
            if 1<x+q<W-1 and 1<y<H-1:cv.fx[int(y),int(x+q)]=(*z,255)
  elif k=='x2':  # crossed cuts
    for q in(1,-1):line(cv,(s[0]+6,s[1]+6-20*q*v),(min(W-2,s[0]+46),s[1]+6+18*q*v),3.4*v,c)
  elif k=='tr':  # water thrusts
    for i,y in enumerate((0,-7,7)):
      if v>.45 or i==0:line(cv,(nh[0]+8+abs(y),nh[1]+y*v),(min(W-2,nh[0]+50*min(1.1,v+.2)-abs(y)),nh[1]+y*v*.5),(3.2 if i==0 else 2)*min(1.2,v),c)
  elif k=='la':  # aiming line
    o=(nh[0]+d[0]*30,nh[1]+d[1]*30);n=int(40*v)
    for i in range(0,n,2):
      x,y=int(o[0]+d[0]*i),int(o[1]+d[1]*i)
      if 0<x<W and 0<y<H:cv.fx[y,x]=(255,70,70,255)
  elif k=='rb':  # ribbons
    for j in range(3):
      for i in range(int(46*min(1.2,v))):
        u=i/46;x=nh[0]+4+u*40;y=nh[1]+math.sin(u*7+j*2.1+v*3)*(9-j*2)*(.4+u);w=2 if i%9 else 1
        for q in range(-w,w+1):
          X,Y=int(x),int(y+q)
          if 1<X<W-1 and 1<Y<H-1:cv.fx[Y,X]=(*(c[2] if q==-w+1 else c[1] if q<w else c[0]),255)
  elif k=='ln':  # a line of ink
    n=int(48*min(1.1,v))
    for i in range(n):
      x=nh[0]+6+i;y=nh[1]+math.sin(i*.45)*3*(1-i/60)
      for q,z in((-1,c[1]),(0,(40,24,70)),(1,(40,24,70)),(2,c[0])):
        if 1<x<W-1 and 1<y+q<H-1:cv.fx[int(y+q),int(x)]=(*z,255)
  elif k=='wh':  # overhead whirl
    yy,xx=np.mgrid[0:H,0:W];r=np.hypot((xx-s[0]-2),(yy-s[1]+18)*2.3);q=(np.degrees(np.arctan2(yy-s[1]+18,xx-s[0]-2))+360+v*260)%360;w=6*np.sin(np.clip(q/320,0,1)*math.pi)*v
    for f,z in((1,c[0]),(.66,c[1]),(.3,c[2])):cv.fx[(r<30)&(r>30-w*f)]=(*z,255)
  elif k in('pg','bd'):pass
  elif k=='au':
    for i in range(int(26*v)):
      x=int(GX+rng.normal()*11);y=int(GY-rng.random()*54*v)
      for j in range(int(2+rng.integers(0,4))):
        if 1<x<W-1 and 1<y-j<H-1:cv.fb[y-j,x]=(*c[1 if j else 2],255)
def draw(ch,p):
  cv=Cv();z=ch.z;hip=(GX+p['h'][0],GY-ch.hh+p['h'][1]*(.8 if ch.hh<19 else 1));t=R(p['t']);up=pol(hip,math.pi-t,13*z);hd=R(p['hd'])+t*.35
  neck=up;head=(neck[0]+math.sin(hd)*9+1.2,neck[1]-math.cos(hd)*9.5);sh_=(up[0]+math.sin(-t)*1,up[1]+2.6)
  sk=dict(hip=hip,up=up,t=t,head=head,hd=hd,s=p['s'],p=p,sh=sh_)
  fn=(GX+p['fn'][0],GY-2+p['fn'][1]);ff=(GX+p['ff'][0],GY-2+p['ff'][1]);sk.update(fn=fn,ff=ff)
  def arm(a,base):
    e=pol(base,R(a[0]),6.8*z);return e,pol(e,R(a[0]+a[1]),6.6*z)
  ne,nh=arm(p['n'],(sh_[0]-2.2,sh_[1]+.3));fe,fh=arm(p['f'],(sh_[0]+3,sh_[1]));sk.update(ne=ne,nh=nh,fe=fe,fh=fh)
  ch.back(cv,sk)
  ch.arm(cv,sk,(sh_[0]+3,sh_[1]),fe,fh,True)
  for foot,bk in((ff,True),(fn,False)):
    h=(hip[0]+(1.8 if bk else -1.6),hip[1]);ch.leg(cv,sk,h,ik(h,foot,ch.hh/2,ch.hh/2-.5),foot,bk)
  ch.body(cv,sk);ch.headf(cv,sk)
  if ch.weapon:ch.weapon(cv,sk,nh,R(p['w']))
  ch.arm(cv,sk,(sh_[0]-2.2,sh_[1]+.3),ne,nh,False)
  if isinstance(p['e'],tuple):extra(cv,ch,p['e'],nh,fh,sh_,R(p['w']))
  elif p['e']:
    o=(sh_[0]+3,sh_[1]+3);a=[(175,82),(160,45),(120,30)][p['e']-1];arc(cv,o,20 if p['e']<3 else 26,33,a[0],a[1],ch.fx,p['e'],[1,.9,.45][p['e']-1])
  im=cv.img()
  if p['k']:
    a=np.array(im);rng=np.random.default_rng(5);n=cv2.resize(rng.random((H//3,W//3)).astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST)*.7+np.linspace(.3,0,H)[:,None];on=a[...,3]>0;gone=on&(n<p['k']);edge=on&~gone&(n<p['k']+.09);a[edge]=(*ch.fx[2],255);a[gone]=0
    ys,xs=np.nonzero(gone);
    for i in rng.choice(len(ys),min(len(ys),26),replace=False):
      y=int(ys[i]-p['k']*rng.random()*26);x=int(xs[i]+rng.integers(-3,4))
      if 0<=y<H and 0<=x<W:a[y,x]=(*ch.fx[int(rng.integers(1,3))],255)
    im=Image.fromarray(a)
  return im
class Base:
  z=1;hh=21
  skin=ramp('c98a78','f2c3a7','ffe2cb');fx=ramp('1f4fa8','5aa9ff','eaf6ff');iris=(60,110,220);weapon=None;lw=(3.1,2.5);aw=(2.7,2.2)
  def leg(s,cv,k,h,kn,f,b):
    cv.part(cap(h,kn,s.lw[0],s.lw[1]),s.pants,back=b);cv.part(cap(kn,(f[0],f[1]-1.2),s.lw[1],2.1),s.boot,back=b);cv.part(mask([(f[0]-2.4,f[1]-2.6),(f[0]+2,f[1]-2.8),(f[0]+5,f[1]-.3),(f[0]+5,f[1]+2),(f[0]-2.6,f[1]+2)]),s.boot,1,back=b)
    c=(kn[0]*.75+f[0]*.25,kn[1]*.75+f[1]*.25)
    if s.cuff and not b:
      for i in(-2,-1,0,1,2):cv.dot(c[0]+i,c[1],s.cuff)
  cuff=None
  def arm(s,cv,k,a,e,h,b):
    cv.part(cap(a,e,s.aw[0],s.aw[1]),s.sleeve,back=b);cv.part(cap(e,(e[0]+(h[0]-e[0])*.7,e[1]+(h[1]-e[1])*.7),s.aw[1]+.1,s.aw[1]-.1),s.sleeve2,back=b);cv.part(cap(h,h,2.1,2.1),s.glove,1,back=b)
  def torso(s,cv,k,r,wd=5,hw=4):
    u,h,t=k['up'],k['hip'],k['t'];cv.part(mask(rot([(-wd,-1),(-wd+2,-2.4),(wd-1,-2.2),(wd,0),(wd-.4,5),(hw,10),(hw+.3,14),(-hw-.3,14),(-hw,9),(-wd,4)],u,t)),r)
  def face(s,cv,k,eye2=True):
    H0=lambda pts:rot(pts,k['head'],k['hd']);cv.part(mask(H0([(-6.5,-5),(-3,-8),(4,-8),(7,-4),(7.6,1),(7,4.5),(4.5,7.6),(1.5,8),(-3,6),(-6,3)])),s.skin,2,0)
    def d(x,y,c):
      q=H0([(x,y)])[0];cv.dot(q[0],q[1],c)
    ink=(34,22,38)
    if k['p']['eye']:
      for x in(0,1,2,5,6):d(x,2 if x in(1,5) else 1,ink)
    else:
      for x in(0,1,2):d(x,-1,ink)
      d(0,0,ink);d(1,0,s.iris);d(2,0,(255,255,255));d(0,1,ink);d(1,1,s.iris);d(2,1,s.iris);d(1,2,tuple(min(255,v+70) for v in s.iris));d(2,2,s.iris)
      if eye2:
        for x in(5,6):d(x,-1,ink)
        d(5,0,s.iris);d(6,0,(255,255,255));d(5,1,s.iris);d(6,1,ink);d(5,2,tuple(min(255,v+70) for v in s.iris))
    d(4,5,s.skin[0]);d(3,5,s.skin[0])
  def hp(s,cv,k,pts,r,d=2,l=1,back=False):cv.part(mask(rot(pts,k['head'],k['hd'])),r,d,l,back=back)
  def strand(s,cv,k,lines,c):
    for l in lines:
      q=rot(l,k['head'],k['hd'])
      for (x0,y0),(x1,y1) in zip(q,q[1:]):
        n=int(max(abs(x1-x0),abs(y1-y0)))+1
        for i in range(n+1):
          x,y=x0+(x1-x0)*i/n,y0+(y1-y0)*i/n
          if cv.a[int(round(y)),int(round(x))]:cv.dot(x,y,c)
  def cloth(s,cv,k,top,ln,w0,w1,r,sway,back=False,seg=5,jag=0,ang=0):  # hanging cloth from a torso point
    L,Rr=[],[];a0=-R(9)*sway*1.5+ang;x,y=top
    for i in range(seg+1):
      q=i/seg;a=a0*(0.4+q)+R(3)*math.sin(q*5+k['s']*2);w=w0+(w1-w0)*q;L.append((x-w,y+(jag if i==seg else 0)));Rr.append((x+w,y));x+=math.sin(a)*ln/seg;y+=math.cos(a)*ln/seg
    e=[((L[-1][0]+Rr[-1][0])/2,Rr[-1][1]-jag)] if jag else [];cv.part(mask(L+e+Rr[::-1]),r,2,1,back=back)
  def back(s,cv,k):pass
  def body(s,cv,k):s.torso(cv,k,s.top)
  def sword(s,cv,k,h,a,ln,blade,hilt,w=1.1,curve=0,glow=None):
    d=(math.sin(a),math.cos(a));n=(d[1],-d[0]);q=lambda f,o:(h[0]+d[0]*f+n[0]*o,h[1]+d[1]*f+n[1]*o);pts=[]
    N=8;up=[];lo=[]
    for i in range(N+1):
      u=i/N;c=curve*math.sin(u*math.pi*.9)*-1;ww=w*(1 if u<.8 else (1-u)/.2*.9+.05);up.append(q(3+ln*u,c+ww));lo.append(q(3+ln*u,c-ww))
    m=mask(up+lo[::-1])
    if glow:g=(sh(m,0,-1)|sh(m,0,1)|sh(m,1,0)|sh(m,-1,0));g=(sh(g,0,-1)|sh(g,0,1)|sh(g,1,0)|sh(g,-1,0))&~m;cv.fb[g]=(*glow,255)
    cv.part(m,blade,1,1,line=not glow);cv.part(cap(q(-3.2,0),q(2,0),.9,.9),hilt,1,0);cv.part(cap(q(2.6,-2.6),q(2.6,2.6),.8,.8),hilt,1,0)
