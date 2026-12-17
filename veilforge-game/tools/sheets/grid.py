"""Turn generated sprite sheets on flat magenta into battle sprites.
Sheets: art/spritesheets/<id>.jpg, 6 poses across and 5 down (Tetsu has 10 across).   Run: python tools/sheets/grid.py [ids]
Writes dist/art/s-<id>.js: 8 x 8 frames of 256 x 192, feet at 105,173. Rows: idle, walk, attack, first skill, other skills, ultimate, hurt, knocked down."""
import cv2,numpy as np,io,base64,os,sys,math,tempfile
from PIL import Image
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__));SRC=os.environ.get('SHEETS',H+'/../../art/spritesheets')
W_,H_,FX,FY,TALL=256,192,105,173,140
COLS=dict(puck=10)
# poses by number: ten times the row plus the column. Anyone not listed uses BASE
BASE=dict(idle=0,walk=[13,14,15,14],atk=[30,30,31,32,32,31,0],s1=[0,41,41,41,41,0],s2=[33,33,34,34,35,0],ult=[44,44,33,34,32,35,34,45],hurt=None,ko=None)
FULL=dict(hurt=42,ko=43)
M={k:dict(BASE,**FULL) for k in('nyxara','jin','toma','vorr','sable','seraphine')}
def own(k,**o):M[k]=dict(BASE,**o)
own('puck',idle=31,walk=[3,4,5,6],atk=[30,26,27,43,43,48,31],s1=[31,30,26,26,29,31],s2=[41,33,43,43,48,31],ult=[30,33,26,27,43,43,29,31])
own('aoi',s1=[0,24,41,41,41,0],ult=[44,24,33,34,32,25,34,0])
own('dren',ult=[25,23,33,34,32,25,34,40])
own('kael',atk=[30,33,2,4,4,33,0],s1=[0,2,33,33,4,0],s2=[43,14,4,4,13,0],ult=[43,33,4,13,4,14,33,0])
own('pell',idle=1,atk=[20,24,10,22,23,21,1],s1=[1,4,41,41,41,1],s2=[43,4,22,23,10,1],ult=[43,4,41,22,10,23,20,1],ko=43)
own('rook',atk=[0,10,33,34,34,33,0],s1=[0,22,24,24,22,0],s2=[43,15,35,35,33,0],ult=[43,22,24,24,34,35,33,0])
own('himari',walk=[11,12,11,10],atk=[0,20,10,11,42,23,0],s1=[0,41,41,41,42,0],s2=[20,2,11,42,23,0],ult=[20,3,10,11,42,23,11,0],ko=43)
own('hotaru',walk=[12,13,14,11],atk=[0,14,21,32,32,20,0],s1=[0,42,42,42,42,0],s2=[21,21,13,32,25,0],ult=[14,12,21,13,32,32,25,0],ko=43)
own('kotone',s1=[0,41,41,41,41,0],ko=43)
own('mao',ko=43)
own('mio',idle=1,atk=[10,14,14,15,20,20,1],s1=[1,21,21,21,20,1],s2=[33,14,15,25,20,1],ult=[33,21,14,15,24,20,25,45])
own('emiri',atk=[30,21,22,23,23,24,0],s2=[33,22,23,23,24,0],ult=[44,44,23,24,23,25,24,0])
own('shirase',atk=[31,33,33,34,35,35,0],s1=[0,40,40,40,41,0],s2=[32,23,23,45,45,0],ult=[40,40,23,45,34,45,35,0])
own('yoru',walk=[15,14,15,14],atk=[0,21,22,34,35,32,0],s1=[0,14,15,15,14,0],s2=[21,23,22,35,34,0],ult=[21,23,15,22,35,34,32,0])
# six-pose sheets from art/concepts add poses 60 to 65: stand, run, attack, cast, hurt, knocked down
SIX=['nyxara','kael','seraphine']
M['nyxara'].update(ko=65);M['kael'].update(hurt=64,ko=65);M['seraphine'].update(hurt=64,ko=65)
def key(im):
  f=im.astype(np.float32);b,g,r=f[...,0],f[...,1],f[...,2];bg=np.median(f[:12].reshape(-1,3),0);mg=min(bg[0],bg[2])-bg[1];m=(np.minimum(r,b)-g)/mg
  a=np.clip(1-(m-.2)/.62,0,1);a=np.where(m<.24,1,a);un=(f-(1-a[...,None])*bg)/np.maximum(a[...,None],.12)
  sh=(m>.35)&(np.maximum(r,b)<235);a=np.where(sh,0,a)  # the painted shadow on the floor
  lim=np.maximum(un[...,1:2]*1.25+38,0);edge=cv2.dilate((a<.5).astype(np.uint8),np.ones((5,5),np.uint8))[...,None]>0;un=np.where(edge,np.minimum(un,np.maximum(lim,un[...,1:2])),un)
  inside=(cv2.dilate((m>.72).astype(np.uint8),np.ones((7,7),np.uint8))==0)&(np.maximum(r,b)<238);a=np.where(inside,1,a);un=np.where(inside[...,None],f,un)  # pink hair is hair
  return np.dstack([np.clip(un,0,255),a*255]).astype(np.float32)
def poses(k,extra=0):
  im=cv2.imread(f'{H}/../../art/concepts/{k}.png' if extra else f'{SRC}/{k}.jpg');im=im[:1008] if im.shape[0]==1086 else im;p=key(im);n,rows=(3,2) if extra else (COLS.get(k,6),5);h,w=im.shape[:2];cw,ch=w/n,h/rows;s=(p[...,3]>90).astype(np.uint8);c,l,st,ce=cv2.connectedComponentsWithStats(s);big=[i for i in range(1,c) if st[i,4]>900*(6/n)**2];home={}
  bodies={}
  for i in big:
    q=(min(rows-1,int(ce[i][1]//ch)),min(n-1,int(ce[i][0]//cw)))
    if q not in bodies or st[i,4]>st[bodies[q],4]:bodies[q]=i
  for i in range(1,c):
    if st[i,4]<14:continue
    q=min(bodies,key=lambda q:((ce[i][0]-np.clip(ce[i][0],st[bodies[q],0],st[bodies[q],0]+st[bodies[q],2]))**2+(ce[i][1]-np.clip(ce[i][1],st[bodies[q],1],st[bodies[q],1]+st[bodies[q],3]))**2));home.setdefault(q,[]).append(i)
  hs=sorted(st[bodies[q],3] for q in bodies if q[0] in(0,3));tall=np.median(hs);out={}
  for q,ids in home.items():
    b=st[bodies[q]];m=cv2.dilate(np.isin(l,ids).astype(np.uint8),np.ones((3,3),np.uint8));row=[st[bodies[r],1]+st[bodies[r],3] for r in bodies if r[0]==q[0]];base=max(row);ys,xs=np.nonzero(l==bodies[q]);head=xs[ys<b[1]+b[3]*.4];x=float(np.median(head))*.5+float(np.median(xs))*.5
    z=p.copy();z[...,3]*=m;z[...,:3]*=z[...,3:]/255;x0,y0,x1,y1=int(max(0,x-cw)),int(max(0,base-ch*1.35)),int(min(w,x+cw)),int(min(h,base+6));out[60+q[0]*3+q[1] if extra else q[0]*10+q[1]]=(z[y0:y1,x0:x1],x-x0,base-y0,TALL/tall)
  return out
def frame(P,n,dx=0,dy=0,sq=0,lean=0,rot=0,wave=0,ph=0):
  im,x0,y0,s=P.get(n) or P[0];yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32);x=xx-FX-dx;y=yy-FY-dy;c,q=np.cos(-rot),np.sin(-rot);x,y=x*c-y*q,x*q+y*c;up=np.clip(-y/TALL,0,1.2);x=x/(1+sq)-lean*up*up*34;y=y/(1-sq);x=x+wave*np.sin(ph+up*5)*np.clip((np.abs(x)-16)/36,0,1)
  r=cv2.remap(cv2.GaussianBlur(im,(0,0),.42),(x/s+x0).astype(np.float32),(y/s+y0).astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0));a=r[...,3:];r[...,:3]=np.where(a>1,r[...,:3]*255/np.maximum(a,1),0);return np.clip(r,0,255).astype(np.uint8)[...,[2,1,0,3]]
def make(k):
  P=poses(k);k in SIX and P.update(poses(k,1));m=M.get(k,BASE);T=2*math.pi;f=lambda n,**o:frame(P,n,**o);i0=m['idle'];w=m['walk'];hu=m['hurt'] if m['hurt'] is not None else i0
  R=[[f(i0,sq=-.011*math.cos(T*i/6),wave=2,ph=T*i/6,lean=.03*math.sin(T*i/6)) for i in range(6)],[f(w[i%len(w)],dy=-4*abs(math.sin(T*i/8)),lean=.05*math.sin(T*i/4),wave=2.4,ph=T*i/4) for i in range(8)],
   [f(n,**o) for n,o in zip(m['atk'],(dict(),dict(lean=-.18,dx=-4,sq=.02),dict(lean=.18,dx=8),dict(lean=.3,dx=13,wave=2),dict(lean=.22,dx=11,wave=2,ph=1),dict(lean=.08,dx=5),dict()))],
   [f(n,**o) for n,o in zip(m['s1'],(dict(sq=.04),dict(sq=.03),dict(sq=-.03,dy=-4,wave=3,ph=1),dict(sq=-.03,dy=-6,wave=3,ph=2.2),dict(dy=-3,wave=3,ph=3.4),dict(sq=.02)))],
   [f(n,**o) for n,o in zip(m['s2'],(dict(sq=.03,lean=-.1),dict(lean=-.16,dy=-4,wave=2),dict(lean=.2,dx=9,wave=2,ph=1),dict(lean=.26,dx=12,wave=3,ph=2),dict(lean=.1,dx=6),dict()))],
   [f(n,**o) for n,o in zip(m['ult'],(dict(sq=.05),dict(sq=-.02,dy=-4,wave=3),dict(dy=-13,sq=-.03,wave=3,ph=1),dict(lean=.25,dx=10,dy=-6,wave=3,ph=2),dict(lean=.3,dx=14,wave=3,ph=3),dict(lean=.2,dx=12,wave=2,ph=4),dict(lean=.08,dx=6),dict()))],
   [f(hu,lean=-.3 if m['hurt'] is None else -.1,dx=-5),f(hu,lean=-.42 if m['hurt'] is None else -.2,dx=-9),f(i0,lean=-.1,dx=-3)],
   [f(hu,lean=-.1,dx=-4),f(hu,rot=-.22,dx=-4)]+([f(m['ko'],sq=-.04)]+[f(m['ko'])]*3 if m['ko'] is not None else [f(i0,rot=-.85,dx=24,dy=-22),f(i0,rot=-1.3,dx=40,dy=-34),f(i0,rot=-1.5,dx=46,dy=-36),f(i0,rot=-1.5,dx=46,dy=-35)])]
  S=Image.new('RGBA',(W_*8,H_*8))
  for r,l in enumerate(R):
    for i,q in enumerate(l):S.paste(Image.fromarray(q),(i*W_,r*H_))
  b=io.BytesIO();S.save(b,'WEBP',quality=80,alpha_quality=88,method=4);open(f'{H}/../../dist/art/s-{k}.js','w').write(f'ART.s.{k}="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"');return k,S,len(b.getvalue())
if __name__=='__main__':
  ks=sys.argv[1:] or sorted(x[:-4] for x in os.listdir(SRC) if x.endswith('.jpg'))
  with Pool(2) as Z:res=Z.map(make,ks,chunksize=1)
  D=Image.new('RGB',(W_*8//2*2,H_*4//1*1*-(-len(res)//2)),(78,74,108))
  for i,(k,S,_) in enumerate(res):q=S.resize((W_*4,H_*4),Image.LANCZOS);D.paste(q,(i%2*W_*4,i//2*H_*4),q)
  D.save(os.path.join(tempfile.gettempdir(),'grid.png'));print(sum(r[2] for r in res)//1024,'KB for',len(res))
