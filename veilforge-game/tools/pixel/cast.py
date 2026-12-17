"""The fighters, drawn to match the painted portraits."""
from gear import *
COL=lambda c:([(-1,-4),(5,-4),(4,0),(0,0)],c)
class Aoi(Fit):
  front=SPIKY;bk=[(-7,-7),(0,-9),(4,-2),(0,6),(-5,5.5),(-9,5),(-12,0),(-11,-4)];hair=ramp('5a1a4a','a8357e','dc6ab0');top=ramp('b8acb8','f4eef4','ffffff');sleeve=top;sleeve2=top;pants=ramp('15131c','2a2632','4a4454');boot=BLK;glove=BLK;iris=(190,90,130);coat=(top,15,4.4,7,2);skirt=(top,8,4.6,6,2,-.3);belt=(90,20,40);fx=ramp('a01438','ff5a78','fff0f2');lapel=([(0,-3),(5,-3),(4,6),(2,6)],ramp('4a0c20','8e1c38','c03a58'));trim=(([(x,0) for x in range(-5,-2)]+[(-4,1),(-3,9),(0,9)],(160,30,60)),)
  attack='slash';cast='brace';ult='dance'
  def arm2(s,cv,k,a,e,h,b):
    c=(e[0]*.4+h[0]*.6,e[1]*.4+h[1]*.6);cv.part(cap(c,c,2.4,2.4),ramp('5e1028','a82044','e0506e'),1,0,back=b)
  def deco(s,cv,k):s.hp(cv,k,[(-8,3),(-13,1),(-12,5),(-15,9),(-11,8),(-9,12),(-7,5)],WHT,1,1)
  def weapon(s,cv,k,h,a):s.sword(cv,k,h,a,26,ramp('a03048','f0c8d0','ffffff'),GOLD,1.15,curve=1)
class Nyx(Fit):
  name='NYXARA';front=LONG;long=(33,5.6,0);skin=ramp('b89ab4','f2dbe4','fff4f6');hair=ramp('8680b8','cfc8ee','ffffff');top=ramp('120c22','2c2046','584488');pants=ramp('120c22','261c3c','483874');boot=ramp('120c22','2c2046','584488');sleeve=ramp('b89ab4','f2dbe4','fff4f6');sleeve2=top;glove=top;iris=(140,80,220);coat=(ramp('1c1040','3e2490','7048d8'),22,4.4,9,4);skirt=(top,18,3.6,5.6,4,-2.2);fx=ramp('4a20c8','a87cff','fbf4ff');pauld=top;trim=(([(1,2),(0,3),(0,4),(1,5),(2,6),(3,6)],(236,236,255)),([(3,9),(2,10)],(160,110,255)))
  def deco(s,cv,k):HD(s,cv,k,[(4,-4),(3,-3),(4,-2)],(110,60,200));s.hp(cv,k,[(-7,-8),(-11,-12),(-9,-7),(-12,-5),(-7,-4)],top_(s),1,1)
  def weapon(s,cv,k,h,a):s.sword(cv,k,h,a,31,ramp('7a6cc8','d4ccf4','ffffff'),ramp('120c22','3a2c5e','8a6cd0'),1.5,curve=6,glow=(104,60,220))
def top_(s):return s.top
class Homura(Fit):
  name='HOMURA';front=SWEPT;skin=ramp('7c4a34','c48a64','eab48c');hair=ramp('0c0a0e','211a20','463a40');top=ramp('100c10','26191e','4c343a');pants=ramp('100c10','221a20','41343c');boot=ramp('100c10','2c2024','54403f');sleeve=ramp('7c4a34','c48a64','eab48c');sleeve2=ramp('3a0810','8c1a1c','e04a2a');glove=ramp('5a0e10','c22a1a','ff8a3a');iris=(230,110,40);coat=(ramp('2e060c','761420','b82e34'),27,4.6,9.6,5);skirt=(ramp('2e060c','761420','b82e34'),20,2.6,4.6,4,-4);belt=GC;wt=(6,4.4);aw=(3.1,2.9);lw=(3.4,2.8);fx=ramp('b8260c','ff8a1e','fff0a0')
  trim=(([(-4,y) for y in range(-1,11)]+[(-5,y) for y in range(0,11)],(118,20,32)),([(4,y) for y in range(0,10)],(118,20,32)))
  def over(s,cv,k):cv.part(mask(rot([(-7,-1),(-6,-6),(-2,-4),(-1,-1)],k['up'],k['t'])),ramp('2e060c','761420','b82e34'),1,1)
  def arm2(s,cv,k,a,e,h,b):
    if b:return
    C=ramp('4a0c0e','a8201a','ff6a2a')
    cv.part(cap(e,h,3.4,3.6),C,2,1)
    for i in range(3):q=(e[0]+(h[0]-e[0])*i/2,e[1]+(h[1]-e[1])*i/2);cv.part(cap(q,(q[0]-3.4,q[1]-3),1.1,.4),C,1,0);cv.dot(q[0]+1,q[1],(255,170,60))
    d=math.atan2(h[0]-e[0],h[1]-e[1])
    for o in(-.5,-.1,.35):cv.part(cap(h,pol(h,d+o,7.5),1.3,.5),ramp('5a0e10','ff8a3a','fff0a0'),1,1)
class Sera(Fit):
  name='SERAPHINE';front=LONG;long=(30,5.4,0);hair=ramp('100c1a','2a2240','5a4c7c');top=WHT;sleeve=WHT;pants=WHT;boot=ramp('5a5070','a89cc4','e0d8f0');wide=True;iris=(150,100,210);coat=(WHT,23,4.6,10,5);skirt=(WHT,20,4.6,8,4,-.5);belt=(58,40,96);fx=ramp('5a30b0','c8a4ff','ffffff');trim=(([(-3,5),(-2,8),(1,6),(3,9),(-4,2),(0,3)],(40,32,60)),([(2,-1),(3,0),(3,1)],(242,195,167)))
  def arm2(s,cv,k,a,e,h,b):
    for f in(.2,.45,.7):cv.dot(e[0]*(1-f)+h[0]*f-1,e[1]*(1-f)+h[1]*f+2,(48,38,70))
  def deco(s,cv,k):s.hp(cv,k,[(-6,-8),(-12,-13),(-11,-8),(-14,-5),(-9,-4),(-11,1),(-6,-3)],WHT,1,1)
  def pre(s,cv,k):
    e=k['p']['e'];r=17 if not(isinstance(e,tuple) and e[0]=='pg') else 17+9*e[1];pages(cv,(k['sh'][0],k['sh'][1]-2),r,5,k['s']*.5+k['p']['w']*.02)
  def weapon(s,cv,k,h,a):s.sword(cv,k,h,a,24,ramp('8a80a8','dcd6ee','ffffff'),ramp('241c34','54447c','a890dc'),.6)
class Vorr(Fit):
  name='VORR';z=1.2;hh=23.5;front=SPIKY;bk=[(-7,-9),(0,-10),(2,2),(-3,9),(-7,6),(-11,9),(-10,3),(-14,2),(-11,-4)];skin=ramp('a08088','e2c8c8','fbeae6');hair=ramp('8e90a8','e4e6f2','ffffff');top=ramp('a08088','e2c8c8','fbeae6');pants=BLK;boot=ramp('14121a','2e2a38','54505f');sleeve=ramp('141220','2c283c','544e68');sleeve2=sleeve;glove=ramp('a08088','e2c8c8','fbeae6');iris=(240,200,60);coat=(ramp('100e18','262236','4a4460'),30,5.4,11,5);skirt=(ramp('141220','2c283c','544e68'),22,3,5,4,-5);wt=(7.4,5.2);lw=(4,3.3);aw=(3.9,3.4);fx=ramp('5a30d0','c8a0ff','ffffff');pauld=ramp('141220','2c283c','544e68')
  def over(s,cv,k):
    for i in range(9):G(s,cv,k,[(-5+i*1.2,i*1.3)],(190,190,205) if i%2 else (70,70,84));G(s,cv,k,[(5-i*1.1,i*1.3)],(190,190,205) if i%2==0 else (70,70,84))
    G(s,cv,k,[(x,12) for x in range(-5,6)],(150,120,60))
  def deco(s,cv,k):
    H_=ramp('0e0c12','2c2630','6a5e5c');s.hp(cv,k,[(-6,-9),(-12,-13),(-11,-20),(-7,-14),(-2,-11)],H_,1,1);s.hp(cv,k,[(4,-10),(9,-13),(10,-20),(6,-15),(1,-11)],H_,1,1)
  def weapon(s,cv,k,h,a):chain(s,cv,k,h,a,IRON,ramp('1c1a24','4a4658','b8a8e8'),11,True)
class Mizuki(Fit):
  name='MIZUKI';front=PART;hair=ramp('0c0e1a','1e2238','3e4668');top=ramp('0e3a48','1c6c80','46a8b8');pants=ramp('c98a78','f2c3a7','ffe2cb');boot=ramp('0c0c14','20202e','42425a');sleeve=top;sleeve2=top;glove=BLK;iris=(80,140,190);lw=(2.9,2.6);fx=ramp('0f7fae','46e0f0','f0ffff');lapel=([(0,-2),(5,-2),(4.6,5),(0,5)],BLK);trim=(([(x,y) for x in range(-1,5) for y in(7,8,9)],(242,195,167)),([(x,11) for x in range(-4,5)]+[(x,12) for x in range(-4,5)]+[(x,13) for x in range(-4,5)],(26,26,38)),([(-4,0),(-3,3),(-4,6)],(170,220,226)))
  def pre(s,cv,k):s.cloth(cv,k,(k['head'][0]-6,k['head'][1]-6),30,3,1.6,s.hair,k['s']*1.8+.8,jag=-4,ang=-.55)
  def deco(s,cv,k):HD(s,cv,k,[(-6,-8),(-7,-7),(-6,-6),(-5,-7)],(220,230,250))
  def weapon(s,cv,k,h,a):
    s.sword(cv,k,h,a,28,STEEL,IRON,.6)
    for q in range(7):p=at(h,a,1+2*math.cos(q*.9),3*math.sin(q*.9));cv.dot(*p,(206,214,232))
class Shiden(Fit):
  name='SHIDEN';front=MESSY;hair=ramp('0c0c12','20202a','44444f');top=ramp('54524e','94908a','c8c4bc');pants=ramp('14141a','2a2a33','494954');boot=BLK;sleeve=top;sleeve2=top;glove=BLK;iris=(120,120,140);coat=(top,25,4.6,9,4);skirt=(top,16,3,4.6,3,-3.6);belt=(60,56,52);lapel=([(0,-2),(4,-2),(3.4,8),(1.4,8)],BLK);fx=ramp('b88a3a','ffe6a0','ffffff')
  def over(s,cv,k):
    S_=ramp('6a6864','aaa69e','d8d4cc');s.cloth(cv,k,(k['up'][0]-4,k['up'][1]-2),20,1.9,2.6,S_,k['s']*2+1.6,jag=2,ang=-1.);cv.part(mask(rot([(-6,-3),(5,-5),(6.6,-1),(3,1.6),(-5,1.6)],k['up'],k['t'])),S_,2,1)
  weapon=rifle
class Kohaku(Fit):
  name='KOHAKU';front=BOB;long=(22,4.6,0);hair=ramp('b89468','f2deb4','fffbe6');top=ramp('c8a8a8','fbeeea','ffffff');pants=ramp('c98a78','f8cdb4','ffe8d8');boot=ramp('b85a7c','f094b4','ffd0e0');sleeve=top;wide=True;iris=(230,90,120);skirt=(ramp('c8a8a8','fbeeea','ffffff'),8,4.4,7.6,-2,-.4);fx=ramp('d0407c','ff9ac8','fff4fa');trim=(([(x,5) for x in range(-4,5)]+[(x,6) for x in range(-4,5)],(240,148,180)),([(x,8) for x in range(-2,4)]+[(x,9) for x in range(-2,4)],(248,205,180)),([(x,11) for x in range(-4,5)]+[(0,12),(1,13),(-1,13)],(226,96,140)),([(0,0),(1,1),(2,2),(3,1)],(240,148,180)))
  def pre(s,cv,k):
    h=k['hip'];w=k['s'];F=ramp('b89468','f2deb4','fffbe6')
    for a,l in((-2.5,22),(-1.95,25),(-1.4,21)):
      a+=R(6)*w;m=pol(h,a,l*.5);e=pol(m,a+.35,l*.4);T=pol(e,a+1,6);cv.part(cap(h,m,1.6,4)|cap(m,e,4,3.8),F,2,1);cv.part(cap(e,T,3.5,.8),WHT,1,1)
    for x in(-5.5,2.5):s.hp(cv,k,[(x-3,-8),(x-2,-19),(x+3.6,-9.5)],F,1,1,back=x>0);HD(s,cv,k,[(x-1.4,-14),(x-1,-13),(x-1,-12),(x-.4,-11)],(255,190,200))
    for j,o in enumerate((1.2,-1.2)):
      n=12;P_=[]
      for i in range(n):u=i/n;P_.append((k['sh'][0]-4-u*20,k['sh'][1]+2+u*8*o*1.4+math.sin(u*6+w*2+j*2)*4))
      seg(cv,P_,1.5,.8,ramp('c04a80','ff9cc4','ffe0ee'))
  def deco(s,cv,k):
    s.hp(cv,k,[(-9,-5),(-12,-8),(-10,-10),(-7,-9),(-5,-7),(-7,-4)],ramp('c04a80','ff9cc4','ffe0ee'),1,1);HD(s,cv,k,[(5,5),(4,5),(3,5)],(190,60,80))
  def weapon(s,cv,k,h,a):
    s.sword(cv,k,h,a,13,STEEL,GOLD,1.1);P_=[at(h,a,-3-i*1.7,math.sin(i*.8+k['s']*2)*2.6) for i in range(9)];seg(cv,P_,1.3,.8,ramp('c04a80','ff9cc4','ffe0ee'))
class Jin(Fit):
  name='JIN';front=MESSY;skin=ramp('947a84','d8bfc4','f2e2e4');hair=ramp('08080c','1a1a22','3c3c48');top=ramp('0e0c10','221e24','423a42');pants=ramp('0e0c10','1e1b22','3a353e');boot=BLK;sleeve=ramp('26060c','5c1420','94303a');sleeve2=sleeve;glove=BLK;iris=(230,40,50);coat=(ramp('26060c','5c1420','94303a'),28,4.6,10,6);skirt=(ramp('26060c','5c1420','94303a'),20,2.8,4.6,5,-4);belt=(120,110,120);lapel=([(1,-2),(4,-2),(3,6),(2,6)],ramp('947a84','d8bfc4','f2e2e4'));fx=ramp('6a7aa8','cfe0ff','ffffff')
  def over(s,cv,k):cv.part(mask(rot([(-7,-1),(-6.4,-7),(-2,-4),(-1,0)],k['up'],k['t'])),ramp('26060c','5c1420','94303a'),1,1);G(s,cv,k,[(-3,y) for y in range(0,10)],(148,48,58))
  def blade(s,cv,k,h,a):s.sword(cv,k,h,a,26,ramp('5c6480','b8c2da','ffffff'),IRON,1.05)
  def arm2(s,cv,k,a,e,h,b):
    if b:s.blade(cv,k,h,R(k['p'].get('w2',k['p']['w']-38)))
  def weapon(s,cv,k,h,a):s.blade(cv,k,h,a)
class Garan(Fit):
  name='GARAN';z=1.14;hh=22;skin=ramp('565a58','949a92','c8ccc0');top=ramp('54380e','96702a','d0a850');pants=ramp('3e2a0c','745620','a88640');boot=skin;sleeve=ramp('54380e','96702a','d0a850');sleeve2=skin;glove=skin;iris=(220,180,60);lw=(3.8,3.1);aw=(3.7,3.1);wt=(6.8,5.4);fx=ramp('3f7a14','a4f04a','fbffe0');coat=(ramp('54380e','96702a','d0a850'),20,4.6,8,2)
  def leg(s,cv,k,h,kn,f,b):
    cv.part(cap(h,kn,4.4,4),s.pants,back=b);cv.part(cap(kn,(f[0],f[1]-4),3.8,3),s.pants,back=b);cv.part(mask([(f[0]-2.6,f[1]-3),(f[0]+2,f[1]-3),(f[0]+5.4,f[1]),(f[0]+5.4,f[1]+2),(f[0]-2.8,f[1]+2)]),s.skin,1,back=b)
  def body(s,cv,k):
    s.cloth(cv,k,(k['hip'][0],k['hip'][1]-2),13,5.4,7,s.top,k['s']*.6);s.torso(cv,k,s.top,6.8,5.4);cv.part(mask(rot([(0,-3),(5,-3),(3.4,7)],k['up'],k['t'])),s.skin,1,0)
    for i in range(8):p=rot([(-4+i*1.5,1+8*math.sin(i/7*math.pi))],k['up'],k['t'])[0];cv.part(cap(p,p,1.5,1.5),ramp('1c120c','4a3220','8a6644'),1,1)
    G(s,cv,k,[(1,11),(2,11),(1,12),(2,12),(0,12),(3,12),(1,13)],GC)
  def headf(s,cv,k):
    s.hp(cv,k,[(-7.5,-2),(-6.6,-7),(-2,-10),(4,-9.6),(7.4,-6),(7.8,0),(-4,2)],s.skin);s.face(cv,k);HD(s,cv,k,[(-5,-8),(-4,-8),(-5,-7),(-6,-4),(-6,-3),(1,-9),(-5,2),(-4,5),(6,-5)],(106,122,44));s.hp(cv,k,[(-5,0),(-3,0),(-3,5),(-5,5)],s.skin,1,0);HD(s,cv,k,[(x,-3) for x in(0,1,2,5,6)],s.skin[0])
  def weapon(s,cv,k,h,a):
    e=k['p']['e'];r=1+(e[1] if isinstance(e,tuple) and e[0]=='bd' else 0)*2.2;o=h if r<1.2 else k['sh']
    for i in range(9):q=k['s']*.7+k['p']['w']*.03+i*.698;p=(o[0]+math.cos(q)*8*r,o[1]+5+math.sin(q)*6.4*r);cv.part(cap(p,p,1.5 if r<1.2 else 2.4,1.5 if r<1.2 else 2.4),ramp('1c120c','4a3220','8a6644') if i%3 else ramp('3f7a14','a4f04a','fbffe0'),1,1)
class Kairi(Fit):
  name='KAIRI';front=LONG;long=(24,5,0);skin=ramp('7c4a30','b87a50','e0a878');hair=ramp('0a0c1c','1a1e3c','384272');top=ramp('0a2e34','145058','2f8a90');pants=BLK;boot=LEA;sleeve=skin;sleeve2=skin;glove=LEA;iris=(230,180,60);coat=(top,24,4.4,8.6,3);skirt=(top,16,2.6,4.2,2,-4);fx=ramp('0f5a6a','38c8c8','eafffb');trim=(([(x,y) for x in range(0,5) for y in range(0,5)],(24,20,30)),([(x,y) for x in range(-1,5) for y in range(6,10)],(184,122,80)),([(x,11) for x in range(-4,5)],GC),([(-1,y) for y in range(-1,11)],GC))
  attack='hook';cast='flick';ult='quake'
  def arm2(s,cv,k,a,e,h,b):
    cv.part(cap(a,(a[0],a[1]+1),3.2,2.8),s.top,2,1,back=b);cv.dot(a[0]-2,a[1]-2,GC)
    if not b:
      for f in(.3,.55,.8):cv.dot(a[0]*(1-f)+e[0]*f,a[1]*(1-f)+e[1]*f,(60,36,30))
  def deco(s,cv,k):
    s.hp(cv,k,[(-12,-6),(-9,-10),(-6,-15),(1,-17),(7,-15),(9,-10),(13,-8),(9,-4.5),(0,-5.5),(-8,-3.6)],s.top);HD(s,cv,k,[(x,-5.2+abs(x)*.05) for x in range(-9,10)]+[(-10,-5),(10,-6),(11,-7),(1,-12),(2,-11),(1,-10),(0,-11)],GC)
  def weapon(s,cv,k,h,a):
    cv.part(cap(h,at(h,a,5),2.6,2.2),BLK,1,1);P_=[at(h,a,5),at(h,a,10)]+[at(h,a,12+5*math.sin(i*.6),5-5*math.cos(i*.6)) for i in range(6)];seg(cv,P_,1.5,.7,STEEL)
class Fuyuka(Fit):
  name='FUYUKA';front=LONG;long=(33,5.6,0);skin=ramp('b8a8c4','f4e8f2','ffffff');hair=ramp('98a8d8','e6eeff','ffffff');top=ramp('a8b4d8','eaf0ff','ffffff');pants=ramp('a8b4d8','dce6fa','ffffff');boot=ramp('8898c8','ccdaf6','ffffff');sleeve=top;sleeve2=ramp('a8b4d8','f4f8ff','ffffff');glove=skin;iris=(70,160,235);fluff=ramp('a4b2d4','f2f6ff','ffffff');coat=(ramp('8ca0d4','cfdcf8','ffffff'),24,4.4,10,5);skirt=(top,12,4,6.6,3,-.6);fx=ramp('2a7ad8','9ce8ff','ffffff');trim=(([(x,y) for x in range(-2,4) for y in(8,9)],(244,232,242)),([(1,5),(1,6),(2,6)],(80,170,240)));attack='bow';cast='raise_';ult='volley'
  def deco(s,cv,k):
    A=ramp('8a9ac8','dce6fa','ffffff')
    for sx in(-1,1):
      b=(-3 if sx<0 else 4,-10);P_=rot([b,(b[0]+sx*3,-15),(b[0]+sx*3,-21)],k['head'],k['hd']);seg(cv,P_,1.1,.5,A);seg(cv,rot([(b[0]+sx*3,-15),(b[0]+sx*7,-18)],k['head'],k['hd']),.9,.4,A)
  weapon=bow
class Seiran(Fit):
  name='SEIRAN';front=LONG;long=(32,5.2,0);hair=ramp('071a14','12382c','2e6a54');top=ramp('06140f','10302a','2a5a4c');pants=ramp('c98a78','f2c3a7','ffe2cb');boot=ramp('06100e','14241f','32493f');sleeve=ramp('c98a78','f2c3a7','ffe2cb');sleeve2=top;glove=BLK;iris=(150,90,220);coat=(ramp('06140f','10302a','2a5a4c'),24,4.4,9,5);skirt=(top,19,3.4,5.4,4,-2.4);fx=ramp('1c8a2a','6cf07a','f0ffe8');trim=(([(2,3),(2,4),(2,5),(2,6),(2,7),(1,5),(3,5)],(90,230,120)),([(1,-1),(2,0),(3,0),(3,1)],(242,195,167)));attack='thrust';cast='raise_';ult='dance'
  def weapon(s,cv,k,h,a):lance(s,cv,k,h,a,ramp('1c8a3a','5cf07a','eaffe8'),38)
class Tetsu(Fit):
  name='TETSU';front=SWEPT;skin=ramp('9c5c3a','dc9a6c','ffc898');hair=ramp('9c3408','f0701a','ffb04a');top=ramp('b8b0a8','eee8e0','ffffff');pants=ramp('141620','282c3e','484e66');boot=LEA;sleeve=ramp('141828','262c46','465074');sleeve2=skin;glove=BLK;iris=(230,160,50);coat=(ramp('141828','262c46','465074'),14,4.8,6.4,1);wt=(5.8,4.8);lw=(3.4,2.8);aw=(3.2,2.8);belt=(107,68,38);fx=ramp('b04a0c','ffa02e','fff2b8');trim=(([(-4,y) for y in range(-1,11)]+[(-5,y) for y in range(0,11)]+[(4,y) for y in range(0,10)],(38,44,70)),([(-2,y) for y in range(-1,11)],(107,68,38)));attack='heavy';cast='brace';ult='quake'
  def deco(s,cv,k):
    cv.part(mask(rot([(-9,-8),(8.6,-9),(8.8,-7),(-9,-6)],k['head'],k['hd'])),LEA,1,0)
    for x in(1,6):p=rot([(x,-8.6)],k['head'],k['hd'])[0];cv.part(cap(p,p,2.3,2.3),GOLD,1,0);cv.dot(*p,(60,40,40))
  weapon=hammer
class Tsubame(Fit):
  name='TSUBAME';front=BOB;bk=[(-9,-5),(0,-9),(4,0),(-2,7),(-8,7)];hair=ramp('3a2418','6e4830','a87850');top=ramp('6e6a66','aaa49c','d8d2c8');pants=ramp('1a1e2c','303850','505c7c');boot=LEA;sleeve=WHT;sleeve2=ramp('1a1e2c','303850','505c7c');glove=LEA;iris=(70,140,220);belt=(90,60,40);fx=ramp('3a7ac0','a0dcff','ffffff');attack='thrust';cast='flick';ult='leap'
  def pre(s,cv,k):s.cloth(cv,k,(k['up'][0]-2.6,k['up'][1]),17,4,8,ramp('6e6a66','aaa49c','d8d2c8'),k['s']+.3,back=True,jag=1)
  def over(s,cv,k):cv.part(mask(rot([(-7,-3),(5,-4),(7,0),(4,5),(-2,5),(-8,6)],k['up'],k['t'])),ramp('6e6a66','aaa49c','d8d2c8'),2,1);G(s,cv,k,[(x,4) for x in range(-6,4,2)],(240,236,226))
  def deco(s,cv,k):
    s.hp(cv,k,[(5,-9),(8,-13),(13,-19),(12,-13),(8,-8)],ramp('4a3a2c','a08868','f0e6d4'),1,1)
    q=(k['up'][0]-6,k['up'][1]-5);B=ramp('3e2614','7c5430','c09a68');fl=k['s'];cv.part(mask([(q[0]-2,q[1]+3),(q[0]-3,q[1]-3),(q[0],q[1]-6.4),(q[0]+3,q[1]-5),(q[0]+3,q[1]+1)]),B,2,1);cv.part(mask([(q[0]-2,q[1]-2),(q[0]-9,q[1]-5-fl*3),(q[0]-8,q[1]+2),(q[0]-1,q[1]+3)]),B,2,1);cv.dot(q[0]+1,q[1]-4,(20,14,20));cv.dot(q[0]+4,q[1]-4,(240,190,60))
  def weapon(s,cv,k,h,a):lance(s,cv,k,h,a,STEEL,27)
class Toma(Fit):
  name='TOMA';front=MESSY;hair=ramp('0a0912','1c1a2a','3c3a54');top=ramp('100f18','22212f','424158');pants=ramp('100f18','1e1d29','3a394c');boot=BLK;sleeve=top;sleeve2=top;glove=BLK;iris=(120,90,200);coat=(top,17,4.6,8,3);skirt=(top,12,4.4,6,2,-.6);fx=ramp('1c1a3a','6a64c8','e4e2ff');trim=(([(1,2),(0,3),(1,4),(2,3),(-3,6),(-2,9)],(120,124,150)),);attack='stab';cast='flick';ult='iai'
  def over(s,cv,k):cv.part(mask(rot([(-6,-1),(-5,-6),(5,-5.4),(6,-1),(2,1),(-2,1)],k['up'],k['t'])),top_(s),1,1)
  def weapon(s,cv,k,h,a):
    s.sword(cv,k,h,a,17,STEEL,IRON,1.3)
    for q in range(8):cv.dot(*at(h,a,2+2.8*math.cos(q*.785),2.8*math.sin(q*.785)),(190,196,214))
class Akari(Fit):
  name='AKARI';front=LONG;long=(26,5.6,0);skin=ramp('8c5a3c','cc9468','f2c496');hair=ramp('120c10','2c2024','584448');top=ramp('b4a488','f8f0de','ffffff');pants=top;boot=GOLD;sleeve=skin;sleeve2=skin;glove=skin;iris=(240,180,40);coat=(top,23,4.6,9.6,4);skirt=(top,20,4.6,8,3,-.5);belt=GC;fx=ramp('c88a1c','ffe07a','ffffff');trim=(([(0,-1),(1,0),(2,1),(3,0),(4,-1)],GC),([(1,2),(1,3)],(255,200,60)));attack='spell';cast='raise_';ult='ascend'
  def arm2(s,cv,k,a,e,h,b):cv.part(cap((a[0],a[1]+2),(a[0]+(e[0]-a[0])*.5,a[1]+2+(e[1]-a[1])*.5),3,2.6),s.top,2,1,back=b)
  def deco(s,cv,k):HD(s,cv,k,[(-6,-8),(-7,-6),(-8,-4),(-5,-10),(-4,-9)],GL);HD(s,cv,k,[(-6,-6),(-7,-8)],(255,255,255))
  def weapon(s,cv,k,h,a):
    q=(h[0]+1,h[1]+7);cv.part(mask([(q[0]-3.4,q[1]-3.4),(q[0]+3.4,q[1]-3.4),(q[0]+3,q[1]+4),(q[0]-3,q[1]+4)]),ramp('c88a1c','ffe07a','ffffff'),1,1)
    for y in(-4,4.6):cv.part(cap((q[0]-3,q[1]+y),(q[0]+3,q[1]+y),.9,.9),GOLD,1,0)
class Kaien(Fit):
  name='KAIEN';z=1.05;hh=22;front=MESSY;hair=ramp('08121a','142634','2c485c');top=ramp('06261e','0f4a3a','2a7a62');pants=ramp('0c1418','1c2a30','384a52');boot=BLK;sleeve=top;sleeve2=top;glove=BLK;iris=(60,180,130);coat=(top,30,4.8,11,5);skirt=(top,20,3,5,4,-4);belt=GC;fx=ramp('0c6a50','3ce0a0','e8fff4');fluff=ramp('06261e','14594a','2f8a70');trim=(([(0,y) for y in range(3,11)],GC),)
  def weapon(s,cv,k,h,a):chain(s,cv,k,h,a,IRON,STEEL,14)
class Kuroha(Fit):
  name='KUROHA';front=LONG;long=(32,5.4,0);skin=ramp('a88a9c','eed4dc','fff0f2');hair=ramp('08060e','1c1628','3e345a');top=ramp('0c0814','221836','46346c');pants=ramp('a88a9c','eed4dc','fff0f2');boot=ramp('0a0810','1e1828','3e3450');sleeve=top;sleeve2=top;glove=BLK;iris=(160,80,240);coat=(ramp('0c0814','221836','46346c'),27,4.4,9.6,5);skirt=(ramp('0c0814','1c142c','3a2c58'),19,3.4,5.4,4,-2.2);fx=ramp('3a1080','a050f0','f4e6ff');trim=(([(2,3),(2,4),(1,4)],(160,80,240)),([(x,y) for x in range(0,4) for y in(8,9)],(238,212,220)),([(x,11) for x in range(-4,5)],(90,60,130)))
  def deco(s,cv,k):HD(s,cv,k,[(1,4),(0,4),(2,4),(1,5)],(150,60,90));HD(s,cv,k,[(-5,-9),(-6,-7),(-4,-10)],(180,160,220))
  weapon=kris
# ---- people and things from the story ----
class Soren(Fit):
  name='SOREN';front=SPIKY;hair=ramp('3a2416','74492c','a87848');top=ramp('3c4254','6c7488','a0a8bc');pants=ramp('22242e','3e4250','626878');boot=LEA;sleeve=top;sleeve2=top;glove=Base.skin;iris=(110,130,90);coat=(top,12,4.4,6,1);belt=(107,68,38);fx=ramp('3a6ac0','a8d4ff','ffffff');trim=(([(i-4,i*1.3) for i in range(9)],(107,68,38)),);attack='stab';cast='flick';ult='leap'
  def over(s,cv,k):q=(k['hip'][0]-4,k['hip'][1]+1);cv.part(mask([(q[0]-4,q[1]-3),(q[0]+3.4,q[1]-3),(q[0]+3,q[1]+4),(q[0]-4,q[1]+4)]),LEA,1,1)
  def weapon(s,cv,k,h,a):
    P_=[at(h,a,i*2,math.sin(i*.9+k['s']*2)*2) for i in range(8)]
    for p in P_:cv.dot(*p,(210,220,240))
class Juniper(Fit):
  name='JUNIPER';front=BOB;bk=[(-9,-5),(0,-9),(4,0),(-2,7),(-8,7)];hair=ramp('3a2416','7c5030','b48452');top=ramp('a8a0a0','ece6e2','ffffff');pants=ramp('2a3040','465066','6c7890');boot=LEA;sleeve=top;sleeve2=top;glove=Base.skin;iris=(110,130,90);skirt=(top,9,4.4,5.6,1,-.4);belt=(150,40,50);fx=ramp('3a8a6a','a8ffd8','ffffff');trim=(([(0,4),(1,4),(2,4),(1,3),(1,5)],(200,50,60)),);attack='slash';cast='raise_';ult='dance'
  def deco(s,cv,k):HD(s,cv,k,[(x,-6) for x in range(-7,8)]+[(x,-5) for x in range(-7,3)],(240,236,228));HD(s,cv,k,[(4,-5)],(170,40,40))
  def weapon(s,cv,k,h,a):s.sword(cv,k,h,a,18,STEEL,LEA,1.5,curve=2.4)
class Cassian(Fit):
  name='CASSIAN';front=PART;hair=ramp('7a7468','bcb4a4','ebe6da');top=ramp('3a3430','6a6058','9c9086');pants=ramp('24201e','403a36','625a54');boot=BLK;sleeve=top;sleeve2=top;glove=WHT;iris=(110,130,150);coat=(top,27,4.4,7,0);skirt=(top,24,4.4,5.6,0,-.4);lapel=([(0,-3),(5,-3),(4,5),(2,5)],WHT);fx=ramp('6a6a7a','cfcfe0','ffffff');trim=(([(2,0),(2,1),(2,2),(2,3)],(90,30,50)),);attack='spell';cast='flick';ult='ascend'
class Odessa(Fit):
  name='ODESSA';front=PART;bk=[(-10,1),(-7,-3),(-2,0),(-3,6),(-8,7)];skin=ramp('8a5a44','c48c6c','e8b894');hair=ramp('4a4a52','86868e','c0c0c8');top=ramp('1c2a3c','34506e','5c80a4');pants=ramp('1a2028','323c4a','525e70');boot=BLK;sleeve=top;sleeve2=top;glove=BLK;coat=(top,24,4.8,7.6,1);skirt=(top,18,4.6,6,1,-.4);belt=GC;pauld=ramp('8a5a1c','c89430','f0d070');fx=ramp('2a5a9a','8ac0ff','ffffff');attack='slash';cast='brace';ult='dance'
  def weapon(s,cv,k,h,a):s.sword(cv,k,h,a,22,STEEL,GOLD,1)
class Rhea(Fit):
  name='RHEA';front=PART;hair=ramp('5a1410','a83a24','e87850');top=ramp('5a1a20','9c2c34','d85a58');pants=ramp('1c1418','36282e','584650');boot=BLK;sleeve=top;sleeve2=top;glove=WHT;iris=(90,160,120);coat=(top,17,4.2,6.4,2);lapel=([(0,-3),(5,-3),(4,3),(2,3)],WHT);belt=GC;fx=ramp('a01a28','ff6a6a','fff0f0');attack='thrust';cast='flick';ult='dance'
  def pre(s,cv,k):s.cloth(cv,k,(k['head'][0]-6,k['head'][1]-5),24,2.8,1.4,s.hair,k['s']*1.7+.6,jag=-3,ang=-.5)
  def weapon(s,cv,k,h,a):s.sword(cv,k,h,a,28,STEEL,GOLD,.6)
class Maris(Fit):
  name='MARIS';front=PART;bk=[(-10,-2),(-7,-6),(-2,-2),(-3,4),(-8,5)];skin=ramp('7a5244','b88470','e0b49c');hair=ramp('1c1c28','38384a','60607a');top=ramp('56606e','8e9aaa','c4d0de');pants=ramp('20242e','3a4150','5c6578');boot=BLK;sleeve=top;sleeve2=top;glove=WHT;coat=(top,27,4.6,8,1);skirt=(top,20,4.4,5.6,1,-.4);belt=(40,44,60);pauld=GOLD;fx=ramp('2a6a9a','8ad8ff','ffffff');attack='gun';cast='brace';ult='snipe'
  def deco(s,cv,k):s.hp(cv,k,[(-10,-7),(-7,-13),(6,-13.6),(9,-8),(12,-5.6),(4,-6.4),(-8,-5)],ramp('20242e','3a4150','5c6578'));HD(s,cv,k,[(x,-7) for x in range(-7,9)],GC)
  def weapon(s,cv,k,h,a):cv.part(cap(h,at(h,a,15),1.5,1.2),IRON,1,1);cv.part(cap(h,at(h,a-1.2,5),1.5,1.2),WOOD,1,1)
class Orla(Fit):
  name='ORLA';front=BOB;hair=ramp('6a6a6a','a8a8a4','dcdcd6');top=ramp('3c3a3a','686462','9a9590');pants=ramp('24201e','423a36','665c56');boot=LEA;sleeve=top;wide=True;iris=(200,120,50);coat=(top,23,4.6,8,5);skirt=(top,20,4.6,6.6,4,-.4);belt=(90,50,30);fx=ramp('b8400c','ff9a3a','fff0c0');attack='spell';cast='raise_';ult='ascend'
  def weapon(s,cv,k,h,a):
    cv.part(cap(h,at(h,a,9),1.1,1),WOOD,1,0);q=at(h,a,12);f=k['s'];cv.part(mask([(q[0]-3,q[1]+2),(q[0]-2,q[1]-3),(q[0]+f,q[1]-9),(q[0]+2,q[1]-3),(q[0]+3,q[1]+2)]),s.fx,1,1,line=False)
class Isolde(Fit):
  name='ISOLDE';front=LONG;long=(30,5,0);hair=ramp('b09c6c','ecdcae','fffbe4');top=ramp('6a6478','aaa4ba','dcd8e8');pants=top;boot=WHT;sleeve=top;wide=True;iris=(120,140,180);coat=(top,23,4.6,9,1);skirt=(top,20,4.6,7.4,1,-.4);belt=(180,180,200);fx=ramp('8a8ab0','e0e0ff','ffffff');attack='spell';cast='raise_';ult='ascend'
class Echo(Fit):  # a drill echo: a student with no face
  name='DRILL ECHO';skin=ramp('3a5a8a','7aa8d8','c8e8ff');hair=ramp('2a4470','5a88bc','a8d0f4');top=ramp('2a4470','5a88bc','a8d0f4');pants=ramp('24395e','4a709e','86b0d8');boot=pants;sleeve=top;sleeve2=top;glove=top;front=PART;coat=(top,11,4.4,6,4);fx=ramp('3a6ac0','9cd0ff','ffffff');attack='slash';cast='brace';ult='dance'
  def face(s,cv,k,e=True):cv.part(mask(rot([(-6.5,-5),(-3,-8),(4,-8),(7,-4),(7.6,1),(7,4.5),(4.5,7.6),(1.5,8),(-3,6),(-6,3)],k['head'],k['hd'])),s.skin,2,0);HD(s,cv,k,[(1,1),(2,1),(5,1),(6,1)],(240,250,255))
  def weapon(s,cv,k,h,a):s.sword(cv,k,h,a,22,ramp('5a88bc','c8e8ff','ffffff'),s.top,1)
class Husk(Fit):  # thread-hand
  name='THREAD HAND';skin=ramp('2a2a30','54545e','8c8c98');hair=skin;top=ramp('24242a','484850','78788a');pants=top;boot=top;sleeve=top;sleeve2=skin;glove=ramp('54545e','9a9aa8','dcdce8');front=BOB;skirt=(top,17,4,8,7,0);aw=(2.2,2.6);fx=ramp('4a4a5a','a8a8bc','ffffff');attack='fist';cast='raise_';ult='grab'
  def face(s,cv,k,e=True):
    cv.part(mask(rot([(-6.5,-5),(-3,-8),(4,-8),(7,-4),(7.6,1),(6,6),(1.5,9),(-3,6),(-6,3)],k['head'],k['hd'])),s.skin,2,0);HD(s,cv,k,[(1,0),(2,0),(1,1),(2,1),(5,0),(6,0),(6,1)],(255,90,90))
    for i in range(-5,6,2):HD(s,cv,k,[(i,-6+j*3) for j in range(4)],(120,120,134))
  def arm2(s,cv,k,a,e,h,b):
    d=math.atan2(h[0]-e[0],h[1]-e[1])
    for o in(-.5,0,.5):cv.part(cap(h,pol(h,d+o,9),1.2,.4),s.glove,1,1,back=b)
class Walker(Fit):  # low walker
  name='LOW WALKER';z=1.3;hh=17;skin=ramp('1e2836','3c5066','6e8aa4');hair=skin;top=ramp('1a2230','34465c','5e7a94');pants=top;boot=skin;sleeve=top;sleeve2=skin;glove=skin;lw=(4.6,3.6);aw=(4.4,4);wt=(9,7);front=[(-9,0),(-12,-8),(-6,-9),(-3,-14),(1,-9),(7,-11),(7,-5),(0,-3)];fx=ramp('2a6aa0','9ce0ff','ffffff');attack='fist';cast='brace';ult='quake'
  def face(s,cv,k,e=True):cv.part(mask(rot([(-7,-5),(0,-8),(8,-5),(13,1),(13,5),(6,8),(-4,7)],k['head'],k['hd'])),s.skin,2,1);HD(s,cv,k,[(4,-1),(5,-1),(8,0),(9,0)],(160,240,255));HD(s,cv,k,[(x,4) for x in range(5,13)],(16,20,30));HD(s,cv,k,[(6,5),(8,5),(10,5),(12,5)],(240,244,250))
  def arm2(s,cv,k,a,e,h,b):
    for o in(-2,0,2):cv.part(cap((h[0]+o,h[1]),(h[0]+o+2.4,h[1]+5),1.1,.4),WHT,1,0,back=b)
  def back(s,cv,k):
    for i in range(4):p=pol(k['hip'],math.pi-k['t'],3+i*4);cv.part(mask([(p[0]-6,p[1]+2),(p[0]-13,p[1]-4),(p[0]-5,p[1]-3)]),ramp('3c6a90','8ccaf0','ffffff'),1,1)
class Roll(Fit):  # the Roll-Caller
  name='ROLL CALLER';z=1.5;hh=27;skin=ramp('3a3a44','6c6c78','a8a8b4');hair=BLK;top=ramp('34384a','5a6078','8a92ac');pants=ramp('1a1c26','30333f','4e525f');boot=BLK;sleeve=top;sleeve2=top;glove=ramp('54545e','9a9aa8','dcdce8');front=PART;wt=(7,6);aw=(3.6,3);coat=(top,29,6,13,6);skirt=(top,25,5.6,9,6,0);belt=GC;fx=ramp('4a4a6a','b8b8e0','ffffff');attack='spell';cast='raise_';ult='ascend'
  def face(s,cv,k,e=True):cv.part(mask(rot([(-6.5,-5),(-3,-8),(4,-8),(7,-4),(7.6,1),(7,4.5),(4.5,9),(1.5,9.6),(-3,7),(-6,3)],k['head'],k['hd'])),s.skin,2,0);HD(s,cv,k,[(x,y) for x in range(1,6) for y in range(3,7)],(10,8,16));HD(s,cv,k,[(0,-1),(1,-1),(5,-1),(6,-1)],(200,220,255))
  def over(s,cv,k):
    for x,y in((-5,4),(4,3),(-2,8),(5,9),(-4,12)):p=rot([(x,y)],k['up'],k['t'])[0];cv.part(cap(p,(p[0]+3,p[1]+6),1.6,.8),ramp('5a6078','8a92ac','c0c8e0'),1,0)
class Guard(Fit):  # Caldera soldier
  name='CALDERA GUARD';front=PART;skin=IRON;hair=IRON;top=ramp('3a1018','6e2430','a84a54');pants=ramp('1c161a','342a30','544850');boot=BLK;sleeve=IRON;sleeve2=IRON;glove=BLK;pauld=IRON;skirt=(top,12,4.6,6.4,2,0);belt=GC;fx=ramp('a03018','ff9a5a','fff0d8');attack='thrust';cast='brace';ult='leap'
  def headf(s,cv,k):
    s.hp(cv,k,[(-8,4),(-8.6,-5),(-4,-10.6),(3,-11),(8,-6),(8.6,2),(6,8),(-3,8)],IRON);HD(s,cv,k,[(x,0) for x in range(1,8)]+[(x,1) for x in range(1,8)],(16,12,20));HD(s,cv,k,[(3,0),(6,0)],(255,140,80));s.hp(cv,k,[(-6,-9),(-10,-15),(-2,-17),(4,-11)],top_(s),1,1)
  def weapon(s,cv,k,h,a):lance(s,cv,k,h,a,STEEL,28)
class Fever(Fit):
  name='GLASS FEVER';z=1.25;hh=24;skin=ramp('1c5a34','4cc078','c8ffd8');hair=ramp('1c6a3c','5ce08c','e8fff0');top=ramp('144a2c','38a064','a0f4c0');pants=top;boot=top;sleeve=skin;sleeve2=skin;glove=skin;front=SWEPT;skirt=(top,24,5,10,8,0);fx=ramp('1c8a3a','6cf08a','f0ffe8');attack='spell';cast='raise_';ult='ascend'
  def face(s,cv,k,e=True):cv.part(mask(rot([(-6.5,-5),(-3,-8),(4,-8),(7,-4),(7.6,1),(6,6),(1.5,9),(-3,6),(-6,3)],k['head'],k['hd'])),s.skin,2,1);HD(s,cv,k,[(0,0),(1,0),(2,1),(5,0),(6,0),(4,5),(3,5),(2,5)],(10,40,24))
  def over(s,cv,k):
    for x,y in((-7,0),(6,-2),(-5,6),(5,7)):p=rot([(x,y)],k['up'],k['t'])[0];cv.part(mask([(p[0]-2,p[1]+3),(p[0]+(x>0)*6-3,p[1]-7),(p[0]+2,p[1]+3)]),ramp('3cc070','a8ffc8','ffffff'),1,1)
class Door(Fit):
  name='THE DOOR';z=1.55;hh=28;skin=ramp('14102a','2e2658','6a5cb0');hair=GOLD;top=ramp('0e0a20','221a48','4a3e8c');pants=top;boot=top;sleeve=top;sleeve2=skin;glove=GOLD;wt=(8,6.6);aw=(4,3.4);front=[(-9,-5),(-11,-16),(-6,-11),(-4,-20),(0,-12),(4,-20),(6,-11),(11,-16),(9,-5)];coat=(top,30,7,15,8);skirt=(top,27,6,11,8,0);pauld=GOLD;fx=ramp('5a30d0','c8a0ff','ffffff');attack='spell';cast='raise_';ult='ascend'
  def face(s,cv,k,e=True):cv.part(mask(rot([(-7.5,-6),(8,-6),(8,3),(4,9),(0,10),(-5,6)],k['head'],k['hd'])),GOLD,2,1);HD(s,cv,k,[(x,0) for x in(0,1,2,5,6)]+[(3,y) for y in range(-5,9)],(40,20,80));HD(s,cv,k,[(1,0),(5,0)],(220,190,255))
  def over(s,cv,k):
    p=rot([(1,5)],k['up'],k['t'])[0]
    for r,c in((5.4,GOLD),(4,ramp('3a1aa0','8a5cff','ffffff')),(1.8,ramp('c8a0ff','ffffff','ffffff'))):cv.part(cap(p,p,r,r),c,1,1)
ALL=dict(nyxara=Nyx,kael=Homura,seraphine=Sera,vorr=Vorr,mira=Mizuki,rook=Shiden,lunette=Kohaku,jin=Jin,halden=Garan,brine=Kairi,ylva=Fuyuka,ivyne=Seiran,puck=Tetsu,aoi=Aoi,pell=Tsubame,toma=Toma,wynn=Akari,dren=Kaien,sable=Kuroha)
STORY=dict(soren=Soren,juniper=Juniper,cassian=Cassian,odessa=Odessa,rhea=Rhea,maris=Maris,orla=Orla,isolde=Isolde,echo=Echo,husk=Husk,walker=Walker,roll=Roll,guard=Guard,fever=Fever,door=Door)
