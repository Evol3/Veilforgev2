"""Bring Grok's character designs into the game.
Run: python3 tools/cast/cast.py <copy of the Veilforgev2 repo> [ids]        (needs OpenCV and Pillow)
Reads art/character-designs/<folder>/design.png (full body on plain grey, 864x1152) and sheet.png (4x4) or game-sheet.png (8x8).
Writes for each fighter: dist/art/<id>.js (the figure without its backdrop, and a sharper picture of the face), art/cards/t-<id>.js (menu card), dist/art/s-<id>.js (battle sprite)
and src/core/faces.js (where the eyes are, and which place is home)."""
import cv2,numpy as np,io,base64,json,os,sys,math
from PIL import Image
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__))+'/../../';O=H+'dist/art/';C='cast-revamp/';B='batch-02/';N='variety-sprites/'
# id: folder, eyes in % of design.png, home. To add a fighter: one line here, a line in src/core/data.js, and take the id out of HOLD
CAST=dict(
nyxara=(C+'nyxara',52,12,'moonwell'),kael=(C+'kael',50,10,'ashen'),seraphine=(C+'seraphine',52,14.5,'tower'),vorr=(C+'vorr',50.5,12.5,'storm'),mira=(C+'mira',55,12,'dock'),rook=(C+'rook',47.5,9.5,'storm'),lunette=(C+'lunette',47,15,'festival'),jin=(C+'jin',54,11,'market'),halden=(C+'halden',49.5,8,'forest'),
brine=(C+'brine',56,9.5,'harbour'),ylva=(C+'ylva',52,15,'snow'),ivyne=(C+'ivyne',49.5,12,'hollow'),puck=(C+'puck',50,10.5,'forge'),wynn=(C+'wynn',52,13.5,'festival'),aoi=(C+'aoi',47,9.5,'academy'),pell=(C+'pell',52,12.5,'road'),toma=(C+'toma',52.5,10,'academy'),dren=(C+'dren',53,9,'harbour'),sable=(C+'sable',52,9.5,'hollow'),
shirase=(C+'shirase-kuren',59,10,'hollow'),renka=(C+'renka-kuro',52,10,'ashen'),emiri=(C+'emiri-hisui',55.5,11.5,'forest'),mao=(C+'mao-enka',53,10.5,'festival'),hotaru=(C+'hotaru-ame',58,12,'road'),mio=(C+'mio-aoba',58,10,'harbour'),beniko=(C+'beniko-ran',56,9.5,'forge'),suzume=(C+'suzume-kogane',53.5,12.5,'road'),kotone=(C+'kotone-kin',57.5,10.5,'forest'),
yoru=(C+'yoru-shiro',53.5,9.5,'tower'),himari=(C+'himari-rosa',58.5,11,'moonwell'),shizuku=(C+'shizuku-rei',55,11.5,'snow'),sora=(C+'sora-ao',55,11.5,'storm'),hinata=(C+'hinata-ori',53,10.5,'road'),
asahi=(B+'asahi',54.5,14,'academy'),yomi=(B+'yomi',49,13.5,'hollow'),rin=(B+'rin',50,10.5,'storm'),toki=(B+'toki',47,14,'harbour'),sayo=(B+'sayo',55,10.5,'tower'),kohana=(B+'kohana',49,13,'forest'),
reika=(N+'ruri-caelestis',51,11,'snow'),kagari=(N+'hiiro-favilla',52.5,11.5,'ashen'),tsurara=(N+'raika-de-ventisca',53,13,'storm'),akemi=(N+'tsubaki-catenata',55,10.5,'hollow'),mikan=(N+'tamao-zarpa',49.5,14,'market'),suzuha=(N+'rin-campana',52,12.5,'market'),mugi=(N+'inaho-dorada',47.5,11.5,'road'),iori=(N+'wakaba-espina',55.5,12,'forest'),ginka=(N+'saeka-de-colmillo',48.5,12.5,'snow'))
# these two have fifty drawn frames already
SPR=dict(kael='movesets/kael',seraphine='movesets/seraphine')
# fighters painted anew after the cast (art/looks/<id>.png, full body on plain grey, and <id>-card.jpg): the 2:3 frame cut out of that picture (left, top, width), the eyes in it, home;
# then the 2:3 part of the card painting (left, top, width) and the eyes in it, in pixels, and the box that holds the painted shadow on the floor. Their battle sprite comes from tools/motion/film.py and is left alone
LOOK=dict(nyxara=dict(frame=(55,-340,1420),eyes=(958,214),card=(385,0,900),cardeyes=(865,222),shadow=(640,1625,935,1775)))
HD=.34;CF=(50,29) # how much of the width the sharp face covers, and the eye line on a card
def eyes(i):
  if i in LOOK:(x,y,w),(a,b)=LOOK[i]['frame'],LOOK[i]['eyes'];return round((a-x)/w*100,2),round((b-y)/w/1.5*100,2)
  return(CAST[i][1],round(CAST[i][2]*1152/1296+144/12.96,2)) # in the 2:3 picture, which has empty space on top
TINT=dict(fire=(255,96,48),water=(48,170,255),grass=(88,214,130),storm=(255,206,60),void=(160,110,255))
def uri(im,q,**o):
  b=io.BytesIO();im.save(b,'WEBP',quality=q,method=5,**o);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def cut(p):
  a=cv2.imread(p);h,w=a.shape[:2];l=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(np.float32);m=14
  bd=np.zeros((h,w),bool);bd[:m]=bd[:,:m]=bd[:,-m:]=True;ys,xs=np.nonzero(bd);A=lambda x,y:np.stack([np.ones_like(x,float),x/w,y/h,(x/w)**2,(y/h)**2,x*y/w/h],-1);X=A(xs[::17],ys[::17]);gy,gx=np.mgrid[0:h,0:w];G=np.zeros((h,w,3),np.float32)
  for c in range(3): # the backdrop: a smooth grey fitted to the border
    v=l[ys,xs,c][::17];k=np.linalg.lstsq(X,v,rcond=None)[0];r=abs(v-X@k);ok=r<np.percentile(r,75)+.5;k=np.linalg.lstsq(X[ok],v[ok],rcond=None)[0];G[...,c]=(A(gx.ravel(),gy.ravel())@k).reshape(h,w)
  dL=l[...,0]-G[...,0];dc=np.hypot(l[...,1]-G[...,1],l[...,2]-G[...,2]);d=np.hypot(dL*.55,dc*1.6)
  sure=(cv2.GaussianBlur(d,(3,3),0)<7).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(sure,connectivity=4);keep=np.zeros_like(sure)
  for k in range(1,n):
    x,y,ww,hh,ar=st[k]
    if x==0 or y==0 or x+ww==w or y+hh==h or ar>120:keep[lab==k]=1
  # the painted shadow on the floor goes too
  low=((gy>h*.86)&(dc<7)&(dL<0)&(dL>-95)).astype(np.uint8);low=cv2.morphologyEx(low,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));n,lab,st,_=cv2.connectedComponentsWithStats(low);tk=cv2.dilate(keep,np.ones((5,5),np.uint8))
  for k in range(1,n):
    if st[k,4]>150 and st[k,2]>st[k,3]*1.5 and tk[lab==k].any():keep[lab==k]=1
  near=cv2.dilate(keep,np.ones((7,7),np.uint8));al=np.where(keep==1,0,np.where(near==1,np.clip((d-5)/20,0,1),1)).astype(np.float32);al=cv2.GaussianBlur(al,(3,3),.7);al[al<.06]=0
  bg=cv2.cvtColor(np.clip(G,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32);c=np.clip((a-bg*(1-al[...,None]))/np.maximum(al[...,None],.15),0,255)
  n,lab,st,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8))
  for k in range(1,n):
    if st[k,4]<14:al[lab==k]=0
  return Image.fromarray(np.dstack([c[...,::-1],al*255]).astype(np.uint8))
# ---- battle sprites: 8 x 8 frames of 256 x 192, feet at 105,173. Rows: idle, walk, attack, first skill, other skills, ultimate, hurt, knocked down
W_,H_,FX,FY=256,192,105,173
def frame(im,x0,y0,s,dx=0,dy=0,sq=0,lean=0,rot=0,wave=0,ph=0):
  yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32);x=xx-FX-dx;y=yy-FY-dy;c,q=np.cos(-rot),np.sin(-rot);x,y=x*c-y*q,x*q+y*c;up=np.clip(-y/145,0,1.2);x=x/(1+sq)-lean*up*up*34;y=y/(1-sq);x=x+wave*np.sin(ph+up*5)*np.clip((np.abs(x)-16)/36,0,1)
  r=cv2.remap(im,(x/s+x0).astype(np.float32),(y/s+y0).astype(np.float32),cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR,borderValue=(0,0,0,0));a=r[...,3:];r=r.copy();r[...,:3]=np.where(a>1,r[...,:3]*255/np.maximum(a,1),0);return np.clip(r,0,255).astype(np.uint8)
def pre(im):
  z=np.asarray(im.convert('RGBA')).astype(np.float32).copy();z[...,:3]*=z[...,3:]/255;return z
def tall(z,cx,fy): # body height: the top of whatever stands over the feet
  c=z[:,max(0,cx-34):cx+34,3]>90;r=np.flatnonzero(c.sum(1)>9);return fy-r[0] if len(r) else 150
def sprite(d):
  S=Image.new('RGBA',(W_*8,H_*8));T=2*math.pi
  if os.path.exists(d+'/game-sheet.png'): # 50 drawn frames, only made smaller
    g=Image.open(d+'/game-sheet.png').convert('RGBA');w,h=g.width//8,g.height//8;cell=lambda r,c:pre(g.crop((c*w,r*h,c*w+w,r*h+h)));fx,fy=210*w/512,346*h/384;k=min(1.02*w/512,150/tall(cell(0,0),int(fx),fy)*1);s=min(150/tall(cell(0,0),int(fx),fy),173/fy*1.12)
    n=[6,8,7,6,6,8,3,6]
    for r in range(8):
      for c in range(n[r]):
        z=cell(r,c)
        if z[...,3].max()<30:z=cell(3 if r==4 else 0,c if r==4 else 0)
        S.paste(Image.fromarray(frame(cv2.GaussianBlur(z,(0,0),.5/s*.5),fx,fy,s)),(c*W_,r*H_))
    return S
  g=Image.open(d+'/sheet.png').convert('RGBA');w,h=g.width//4,g.height//4;P=[pre(g.crop((i%4*w,i//4*h,i%4*w+w,i//4*h+h))) for i in range(16)];s=min(150/np.median([tall(P[i],148,196) for i in range(4)]),1.05);f=lambda n,**o:frame(cv2.GaussianBlur(P[n],(0,0),.35),148,196,s,**o)
  R=[[f([0,1,1,2,3,3][i],sq=-.011*math.cos(T*i/6),wave=1.6,ph=T*i/6,lean=.025*math.sin(T*i/6)) for i in range(6)],[f(4+i%4,dy=-3*abs(math.sin(T*i/8)),lean=.06,wave=1.6,ph=T*i/4) for i in range(8)],
   [f(n,**o) for n,o in zip([8,8,9,10,10,11,0],(dict(lean=-.06),dict(lean=-.22,dx=-5,sq=.03),dict(lean=.16,dx=9,sq=-.02),dict(lean=.22,dx=13,wave=2),dict(lean=.18,dx=11,wave=2,ph=1),dict(lean=.06,dx=5),dict()))],
   [f(n,**o) for n,o in zip([0,8,8,10,10,11],(dict(sq=.05),dict(sq=.05,lean=-.2,dx=-4),dict(sq=-.05,dy=-9,lean=-.1,wave=3,ph=1),dict(sq=-.02,dy=-3,lean=.24,dx=12,wave=3,ph=2),dict(lean=.2,dx=11,wave=3,ph=3.2),dict(lean=.05,dx=4)))],
   [f(n,**o) for n,o in zip([8,8,9,9,10,11],(dict(lean=-.1),dict(lean=-.28,dx=-8,sq=.06),dict(lean=.1,dx=2,dy=-10,sq=-.05),dict(lean=.28,dx=15,dy=-4,wave=3),dict(lean=.2,dx=14,wave=2,ph=1),dict(lean=.05,dx=6)))],
   [f(n,**o) for n,o in zip([8,8,8,9,9,10,10,11],(dict(sq=.03),dict(lean=-.16,sq=.06,dx=-4),dict(lean=-.3,sq=.02,dx=-9,wave=3),dict(dy=-12,sq=-.06,lean=.1,wave=3,ph=1),dict(dy=-5,dx=12,lean=.3,wave=3,ph=2),dict(dx=17,lean=.26,sq=.03,wave=3,ph=3),dict(dx=15,lean=.2,wave=3,ph=4),dict(dx=7,lean=.05)))],
   [f(12,lean=-.12,dx=-5,sq=.03),f(12,lean=-.06,dx=-3),f(13)],[f(12,lean=-.2,dx=-6),f(13,dx=-5),f(13,dx=-6,lean=-.1),f(14,dx=-6),f(15,dx=-6),f(15,dx=-6)]]
  for r,l in enumerate(R):
    for c,z in enumerate(l):S.paste(Image.fromarray(z),(c*W_,r*H_))
  return S
def look(i): # a fighter from art/looks
  L=LOOK[i];x,y,w=L['frame'];h=round(w*1.5);A=Image.new('RGBA',(w,h));f=np.asarray(cut(H+f'art/looks/{i}.png')).copy();a,b,c,d=L['shadow'];z=f[b:d,a:c]
  g=((z[...,:3].min(2)>50)|(z[...,3]<250)).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(g);z[np.isin(lab,[k for k in range(1,n) if st[k,4]>40 and (z[...,3][lab==k]<9).any()]),3]=0;f=Image.fromarray(f);A.paste(f,(-x,-y));ex,ey=eyes(i);x0=np.clip(ex/100-HD/2,0,1-HD);y0=np.clip(ey/100-HD*.42,0,1-HD);hd=A.crop(tuple(int(v) for v in(x0*w,y0*h,(x0+HD)*w,(y0+HD)*h))).resize((720,1080),Image.LANCZOS)
  j=dict(cut=uri(A.resize((800,1200),Image.LANCZOS),86),hd=uri(hd,82),hr=[round(float(v),4) for v in(x0,y0,HD,HD)]);open(O+i+'.js','w').write(f'ART.u.{i}='+json.dumps(j))
  x,y,w=L['card'];U=uri(Image.open(H+f'art/looks/{i}-card.jpg').crop((x,y,x+w,y+round(w*1.5))).resize((320,480),Image.LANCZOS),86);open(H+f'art/cards/t-{i}.js','w').write(f'ART.t.{i}='+json.dumps(U));return i,len(j['cut'])//1024,len(j['hd'])//1024,len(U)//1024,'sprite kept'
def one(a):
  if a[1] in LOOK:return look(a[1])
  R,i,el=a;d=R+'/art/character-designs/'+CAST[i][0];fig=cut(d+'/design.png');A=Image.new('RGBA',(864,1296));A.paste(fig,(0,144));ex,ey=eyes(i)
  # the face again, three times as big and with its edges drawn back in
  x0=int(np.clip(ex/100-HD/2,0,1-HD)*864);y0=int(np.clip(ey/100-HD*.42,0,1-HD)*1296);w,h=int(864*HD),int(1296*HD);z=pre(A.crop((x0,y0,x0+w,y0+h)));z=cv2.resize(z,(720,1080),interpolation=cv2.INTER_CUBIC);z=np.clip(z,0,255)
  y=cv2.bilateralFilter(z[...,:3].astype(np.uint8),7,22,5).astype(np.float32);y=np.clip(y*2.1-cv2.GaussianBlur(y,(0,0),2.6)*1.1,0,255);y=np.minimum(y,np.maximum(z[...,3:],0));a4=np.maximum(z[...,3:],1);hd=Image.fromarray(np.dstack([np.clip(y*255/a4,0,255),z[...,3]]).astype(np.uint8))
  json_=dict(cut=uri(A.resize((800,1200),Image.LANCZOS),84),hd=uri(hd,74),hr=[round(x0/864,4),round(y0/1296,4),round(w/864,4),round(h/1296,4)]);open(O+i+'.js','w').write(f'ART.u.{i}='+json.dumps(json_))
  # menu card: at home, close enough to know the face
  b=Image.open(H+f'art/places/{CAST[i][3]}.jpg').convert('RGB');k=480/b.height*1.25;b=b.resize((int(b.width*k),int(b.height*k)),Image.LANCZOS);c0=int(b.width*.42);b=b.crop((c0,0,c0+320,480));t=np.asarray(b).astype(np.float32)*.55;gy,gx=np.mgrid[0:480,0:320];gl=np.exp(-(((gx-160)/170.)**2+((gy-170)/230.)**2))[...,None];t=t+np.array(TINT[el],np.float32)*gl*.5;card=Image.fromarray(np.clip(t,0,255).astype(np.uint8))
  s=1.22;q=A.resize((int(864*s),int(1296*s)),Image.LANCZOS);card.paste(q,(int(320*CF[0]/100-ex/100*864*s),int(480*CF[1]/100-ey/100*1296*s)),q);U=uri(card,82);open(H+f'art/cards/t-{i}.js','w').write(f'ART.t.{i}='+json.dumps(U))
  S=sprite(R+'/art/character-designs/'+SPR.get(i,CAST[i][0]));X=uri(S,76);open(O+f's-{i}.js','w').write(f'ART.s.{i}='+json.dumps(X));return i,len(json_['cut'])//1024,len(json_['hd'])//1024,len(U)//1024,len(X)//1024
if __name__=='__main__':
  import re
  el=dict(re.findall(r"u\('(\w+)','[^']+','[^']+','\w+','(\w+)'",open(H+'src/core/data.js',encoding='utf-8').read()));L=sys.argv[2:] or list(CAST)
  with Pool(2) as p:
    for r in p.imap(one,[(sys.argv[1],i,el[i]) for i in L]):print(*r)
  open(H+'src/core/faces.js','w').write('// Written by tools/cast/cast.py: where the eyes are in each figure, in %, and the place each fighter calls home. Do not edit by hand\nexport const CARDFACE='+json.dumps(CF)+';\nexport const FACES='+json.dumps({i:eyes(i) for i in CAST})+';\n// where the eyes are on a card that is a painting of its own\nexport const CARDEYES='+json.dumps({i:[round((l['cardeyes'][0]-l['card'][0])/l['card'][2]*100,1),round((l['cardeyes'][1]-l['card'][1])/l['card'][2]/1.5*100,1)] for i,l in LOOK.items()})+';\nexport const HOME='+json.dumps({i:CAST[i][3] for i in CAST})+';\n')
