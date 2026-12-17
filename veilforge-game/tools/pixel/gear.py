"""Weapons, hair shapes and one outfit class. A fighter is mostly settings."""
from px import *
STEEL=ramp('6f7fa6','c4d3ec','ffffff');GOLD=ramp('8a5a1c','e0a838','ffe58a');WOOD=ramp('4a2c1a','8a5a30','c08a4c');IRON=ramp('2a2c38','565b70','9aa2ba');LEA=ramp('3a2416','6b4426','9a6a3c');BLK=ramp('0d0b16','211e33','423e60');WHT=ramp('a39cb0','ebe7f2','ffffff');GC=(224,168,56);GL=(255,229,138)
def G(s,cv,k,pts,c):
  for q in pts:cv.dot(*rot([q],k['up'],k['t'])[0],c)
def HD(s,cv,k,pts,c):
  for q in pts:cv.dot(*rot([q],k['head'],k['hd'])[0],c)
def at(h,a,f,o=0):d=(math.sin(a),math.cos(a));return(h[0]+d[0]*f+d[1]*o,h[1]+d[1]*f-d[0]*o)
def seg(cv,P_,r0,r1,c,line=True):
  n=len(P_)
  for i,(p,q) in enumerate(zip(P_,P_[1:])):cv.part(cap(p,q,r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n),c,1,1,line=line)
def rifle(s,cv,k,h,a):
  D=ramp('101118','2b2d38','5d6274');cv.part(mask([at(h,a,-9,-3),at(h,a,-9,1.6),at(h,a,5,1.6),at(h,a,5,-1.4)]),D,1,1);cv.part(cap(at(h,a,4,.6),at(h,a,28,.6),1.3,1),D,1,1);cv.part(cap(at(h,a,2,3.6),at(h,a,11,3.6),1.4,1.4),D,1,1);cv.part(mask([at(h,a,5,-1),at(h,a,9,-1),at(h,a,7.6,-6),at(h,a,4.6,-6)]),D,1,0);cv.dot(*at(h,a,11.6,3.6),(120,200,255))
def bow(s,cv,k,h,a,c=None):
  c=c or ramp('3f86c8','a8e6ff','ffffff');P_=[at(h,a,5-8*(i/8)**2,i*2.2) for i in range(-8,9)];seg(cv,P_,1.2,1.2,c)
  for i in(3,-3,6,-6,8,-8):b=P_[8+i];cv.part(cap(b,at(b,a,4.4,1.8*(1 if i>0 else -1)),1,.5),c,1,1)
  e=k['p']['e'];dr=e[1] if isinstance(e,tuple) and e[0]=='dr' else 0;m=at(h,a,-3-8*dr,0)
  for t in(P_[0],P_[-1]):
    n=int(max(abs(t[0]-m[0]),abs(t[1]-m[1])))+1
    for i in range(n+1):cv.dot(t[0]+(m[0]-t[0])*i/n,t[1]+(m[1]-t[1])*i/n,(225,240,255))
def chain(s,cv,k,h,a,c,tip,n=14,ball=False):
  for i in range(n):
    u=i/n;o=math.sin(u*6+k['s']*1.2)*3*u;p=at(h,a,2+i*2.1,o);cv.part(cap(p,p,1.2,1.2),c if i%2 else [c[0],c[0],c[1]],1,0,line=i%2==0)
  if ball:
    q=at(h,a,4+n*2.1);cv.part(cap(q,q,4.6,4.6),tip,2,1)
    for j in range(8):e=(q[0]+math.cos(j*.785)*7,q[1]+math.sin(j*.785)*7);cv.part(cap(q,e,1.2,.5),tip,1,1,line=False)
    cv.dot(q[0]-1,q[1]-1,(255,255,255))
  else:cv.part(mask([at(h,a,n*2.1,-2.2),at(h,a,n*2.1+9,0),at(h,a,n*2.1,2.2)]),tip,1,1)
def hammer(s,cv,k,h,a):
  I=ramp('3a2a1e','7a5c42','b8946a');cv.part(cap(at(h,a,-6),at(h,a,20),1.1,1.1),WOOD,1,1);cv.part(mask([at(h,a,14,-8),at(h,a,14,8),at(h,a,25,8),at(h,a,25,-8)]),I,2,1)
  for o in(-6.6,6.6):cv.part(mask([at(h,a,13,o-1.6),at(h,a,13,o+1.6),at(h,a,26,o+1.6),at(h,a,26,o-1.6)]),IRON,1,1)
  cv.part(mask([at(h,a,17,-2),at(h,a,17,2),at(h,a,22,2),at(h,a,22,-2)]),ramp('b04a0c','ffa02e','fff2b8'),1,0,line=False)
def lance(s,cv,k,h,a,c,n=36):cv.part(cap(at(h,a,-14),at(h,a,15),1,1),IRON,1,1);cv.part(mask([at(h,a,14,-2),at(h,a,18,-3),at(h,a,n,0),at(h,a,18,3),at(h,a,14,2)]),c,1,1)
def kris(s,cv,k,h,a):
  P_=[at(h,a,3+i*2.2,math.sin(i*1.5)*1.3) for i in range(10)];seg(cv,P_,1.9,.5,ramp('6a5a8a','cfc6e4','ffffff'));cv.part(cap(at(h,a,-3),at(h,a,2),.9,.9),BLK,1,0);cv.part(cap(at(h,a,2.6,-3),at(h,a,2.6,3),.8,.8),IRON,1,0)
def pages(cv,o,r,n,ph,sz=2.2):
  for i in range(n):
    q=ph+i*6.283/n;x,y=o[0]+math.cos(q)*r,o[1]+math.sin(q)*r*.55;cv.part(mask([(x-sz,y-sz*.8),(x+sz,y-sz*1.2),(x+sz*.9,y+sz*.8),(x-sz,y+sz*1.1)]),WHT,1,0);cv.dot(x,y,(90,80,110))
SPIKY=[(-7.5,0),(-10.5,-2),(-9.4,-6),(-12.5,-9.5),(-7.6,-10),(-7.5,-14.5),(-2.5,-12),(1,-15.5),(3.4,-12),(8.5,-13),(8.6,-9),(11.5,-6),(9.6,-3.4),(10,1.6),(7.4,-2),(6.4,1),(4.2,-3.4),(3,1),(.6,-3.4),(-1.6,3),(-2.6,-1),(-3.6,6.5),(-5.4,3),(-7.4,6)]
MESSY=[(-7.6,3),(-10.4,0),(-9,-4),(-12,-7),(-8,-9),(-8.6,-13),(-4,-12),(-1,-15),(2,-12),(7,-13.6),(7.6,-9.4),(11,-8),(9,-4),(9.6,1),(7.6,-1),(5.6,-3),(4.6,1),(2.4,-4),(1,1.4),(-1.4,-3),(-2.6,3),(-4,6)]
SWEPT=[(-7.4,3),(-9,-1),(-12.4,-3),(-9,-6),(-12,-11),(-7,-10.4),(-7,-15),(-2.6,-12),(0,-16.5),(3,-12.4),(8,-15.5),(7.6,-11),(12,-10),(9,-6.4),(8.6,-2),(6.6,-5.6),(5,-2.6),(3,-6),(1.6,-2),(-.6,-5.6),(-2.2,0),(-3.6,-1),(-4.2,3)]
LONG=[(-8.5,4),(-9.5,-5),(-6,-10.5),(0,-12),(6,-10.5),(9,-6),(9.2,2),(8.2,7),(7.6,-1),(6,-3.6),(5,.4),(3,-4.4),(1.4,-.6),(-.6,-4),(-2.8,1),(-3.2,9),(-5,13),(-6,8),(-7.4,11)]
BOB=[(-8.4,5),(-9.4,-4),(-7,-9.5),(-1,-11.5),(5,-11),(9,-7),(9.3,0),(10,5),(8,1),(7.4,-2.6),(5.4,.2),(4,-3.4),(2.2,.2),(.4,-3.4),(-1.8,1),(-2.4,5),(-2.6,9),(-5,7),(-8,9.5)]
PART=[(-8,3),(-9,-5),(-5.6,-10.6),(0,-12),(5.6,-11),(9,-7),(9.2,0),(8,5),(7.4,-2),(5,-6),(2,-7),(-1,-4),(-2.8,1),(-3.6,6),(-5.6,4)]
STR=[[(-6,-8),(-7,-3),(-6,1)],[(-2,-9),(-3.4,-4)],[(2,-10),(1.4,-6)],[(5,-9),(5.6,-5)]];SHN=[[(-5,-10),(-3,-11)],[(-1,-9.4),(1,-9.4)],[(3.6,-8.4),(4.6,-8.4)],[(-5,-6),(-5,-4)]]
class Fit(Base):
  front=SPIKY;bk=None;long=None;coat=None;skirt=None;lapel=None;trim=();belt=None;wt=(5,4);fluff=None;pauld=None;sh=None;wide=False
  def back(s,cv,k):
    s.pre(cv,k)
    if s.long:
      ln,w,cl=s.long
      for dx,f,a in((-4,1,-.4),(-1,.85,-.16)):s.cloth(cv,k,(k['head'][0]+dx,k['head'][1]-3),ln*f,w,w*.45,s.hair,k['s']*1.5+.3,back=dx>-3,jag=-4,ang=a)
    if s.bk:s.hp(cv,k,s.bk,s.hair,back=True)
    if s.coat:c,ln,a,b,j=s.coat;s.cloth(cv,k,(k['hip'][0]-2,k['hip'][1]-3),ln,a,b,c,k['s'],back=True,jag=j)
  def pre(s,cv,k):pass
  def body(s,cv,k):
    if s.skirt:c,ln,a,b,j,dx=s.skirt;s.cloth(cv,k,(k['hip'][0]+dx,k['hip'][1]-2),ln,a,b,c,k['s']*.85,jag=j)
    s.torso(cv,k,s.top,*s.wt)
    if s.lapel:cv.part(mask(rot(s.lapel[0],k['up'],k['t'])),s.lapel[1],1,0)
    for pts,c in s.trim:G(s,cv,k,pts,c)
    if s.belt:G(s,cv,k,[(x,11) for x in range(-int(s.wt[1]),int(s.wt[1])+1)],s.belt)
    if s.fluff:cv.part(mask(rot([(-7,1),(-8,-3),(-5,-6),(0,-4.6),(5,-6),(7.4,-2),(6,2),(3.6,1),(1.6,3.4),(-1,1.6),(-4,4)],k['up'],k['t'])),s.fluff,2,1)
    s.over(cv,k)
  def over(s,cv,k):pass
  def arm(s,cv,k,a,e,h,b):
    if s.wide:
      cv.part(cap(a,e,2.6,3),s.sleeve,back=b);cv.part(cap(h,h,1.9,1.9),s.skin,1,back=b);cv.part(cap(e,(e[0]*.3+h[0]*.7,e[1]*.3+h[1]*.7),2.8,4),s.sleeve,back=b)
    else:Base.arm(s,cv,k,a,e,h,b)
    if s.pauld:cv.part(mask([(a[0]-4.6,a[1]+2),(a[0]-5.4,a[1]-3.4),(a[0]-1,a[1]-4.4),(a[0]+3.8,a[1]-1),(a[0]+3,a[1]+3)]),s.pauld,2,1,back=b)
    s.arm2(cv,k,a,e,h,b)
  def arm2(s,cv,k,a,e,h,b):pass
  def headf(s,cv,k):
    s.face(cv,k);s.hp(cv,k,s.front,s.hair);d=[int(v*.75) for v in s.hair[0]];s.strand(cv,k,STR,d);s.strand(cv,k,SHN,s.sh or [min(255,int(v*1.25)+18) for v in s.hair[2]]);s.deco(cv,k)
  def deco(s,cv,k):pass
