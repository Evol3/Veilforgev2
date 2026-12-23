"""Cut a motion sheet ("Sprite animation sheet: fluidity and impact") into frames without its dark, ruled background.
Sheets: art/motion/<id>.jpg, five rows: idle 6, dash 7, combo 9, spin and slam 8, special 8. And <id>-fall.jpg: light hurt 6, knockback 7, launch 8, fallen 8, getting up 8. Sheets on flat magenta cut cleaner, see docs/SPRITE-SHEETS.md
cells(id) gives {(row,column):(premultiplied RGBA, x of the middle, y of the ground)} at the size of the picture times UP."""
import cv2,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__))+'/../../';W0,H0=1344,756
X0,PX=167.5,126.0;ROWS=[(84,209,188),(211,335,313),(338,465,441),(468,608,583),(611,735,712)];N=[6,7,9,8,8] # top, bottom and ground of each row
def backdrop(a):
  """what the picture would be with nobody on it: a smooth colour, and the ruled lines"""
  h,w=a.shape[:2];k=w/W0;l=a.astype(np.float32);gy,gx=np.mgrid[0:h,0:w].astype(np.float32);x,y=gx/w-.5,gy/h-.5
  T=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y,x*x*x,y*y*y,x*x*y,x*y*y],-1);r=slice(None,None,5);X=T[r,r].reshape(-1,10);V=l[r,r].reshape(-1,3);ok=(V.max(1)<130)&(V.min(1)>22)
  for _ in range(9):
    c=np.linalg.lstsq(X[ok],V[ok],rcond=None)[0];d=np.abs(V-X@c).max(1);ok=d<max(7,np.percentile(d[ok],70))
  return (T@c).astype(np.float32)
def matte(z,bg,ground,k,ox,oy):
  """z: one cell, bg: its backdrop, both float BGR. ox,oy: where the cell sits, to know the ruled lines"""
  h,w=z.shape[:2];d=z-bg;mx=np.abs(d).max(2);b,g,r=z[...,0],z[...,1],z[...,2];lum=d.mean(2)
  if WARM:ex=np.where((r-b>55)&(r>120),lum*1.15,0);ex=np.maximum(ex,(np.minimum(g,b)-r-(np.minimum(bg[...,1],bg[...,0])-bg[...,2]))*(lum>6))
  else:ex=(np.minimum(g,b)-r-(np.minimum(bg[...,1],bg[...,0])-bg[...,2]))*(lum>4)
  # light thins out into the backdrop: how much of it there is, from its colour and brightness
  glow=cv2.GaussianBlur(ex,(0,0),.5*k)>13;ga=np.clip(np.maximum(ex/40,(lum-4)/45) if SOLID else np.maximum(ex/95,(lum-20)/120),0,1)
  yy,xx=np.mgrid[0:h,0:w];fx,fy=(xx+ox)/k,(yy+oy)/k;line=(X0<1e6)&(np.abs((fx-X0+21)%42-21)<2.1)|np.any([np.abs(fy-q)<2.1 for q in LY],0)
  flat=np.abs(d-lum[...,None]).max(2)<13;near=(mx<(8 if BIG else 14))|(line&flat&(lum>-5)&(lum<60))
  q=z/np.maximum(bg,1);shade=(yy>ground-8*k)&(lum<-3)&(lum>-42)&(np.abs(q-q.mean(2,keepdims=True)).max(2)<.13);shade=cv2.morphologyEx(shade.astype(np.uint8),cv2.MORPH_OPEN,np.ones((int(k*1.5),int(k*4)),np.uint8))>0
  free=((near|shade)&~glow).astype(np.uint8);free=cv2.morphologyEx(free,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));n,lab,st,_=cv2.connectedComponentsWithStats(free,connectivity=4);out=np.zeros((h,w),bool)
  like=(mx<(12 if BIG else 21))&(np.abs(d-lum[...,None]).max(2)<13)|(line&flat&(lum>-8)&(lum<64))
  gd=cv2.dilate(glow.astype(np.uint8),np.ones((5,5),np.uint8))>0
  for i in range(1,n):
    x,y,ww,hh,ar=st[i];m=lab==i
    if x==0 or y==0 or x+ww==w or y+hh==h or ar>30*k*k and np.median(mx[m])<13 or gd[m].mean()>.25:out|=m
  for _ in range(int(2.2*k)): # what still looks like the backdrop at the edge is peeled off
    out|=(cv2.dilate(out.astype(np.uint8),np.ones((3,3),np.uint8))>0)&like&~glow
  if BIG: # pockets of backdrop between an arm and an arc of light, a little lit by it
    m=(np.abs(d-lum[...,None]).max(2)<8.5)&(lum>-7)&(lum<26);m=cv2.morphologyEx((m|line&flat&(lum<60)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((int(1.2*k),)*2,np.uint8));n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
    for i in range(1,n):
      if st[i,4]>10*k*k and gd[cv2.dilate((lab==i).astype(np.uint8),np.ones((5,5),np.uint8))>0].mean()>.03 or st[i,4]>10*k*k and st[i,1]+st[i,3]>ground-6*k:out|=(cv2.dilate((lab==i).astype(np.uint8),np.ones((3,3),np.uint8))>0)&(mx<34);glow&=lab!=i
  solid=~out&~glow;solid=cv2.morphologyEx(solid.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(k*1.2)|1,)*2))>0
  a=np.where(glow,ga,np.where(solid&~(out&(mx<6)),1,0)).astype(np.float32);a[(yy>ground+2.5*k)]=0
  n,lab,st,_=cv2.connectedComponentsWithStats((a>.2).astype(np.uint8))
  for i in range(1,n):
    q=lab==i
    if st[i,4]<4*k*k or BIG and st[i,3]<3*k and st[i,2]>3*st[i,3] or not glow[q].any() and (st[i,4]<34*k*k or st[i,4]<.2*st[i,2]*st[i,3] or min(st[i,2],st[i,3])<2.8*k):a[q]=0
  if BIG: # what is left of a ruled line, sticking out
    on=(a>.05).astype(np.uint8);a[(on>0)&(cv2.morphologyEx(on,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(3.4*k),)*2))==0)&(line|(yy>ground-5*k))&(np.abs(d-lum[...,None]).max(2)<26)&(lum<95)]=0
  a=cv2.GaussianBlur(np.where(a<.05,0,a),(0,0),.36*k);c=np.clip((z-bg*(1-a[...,None]))/np.maximum(a[...,None],.2),0,255);return np.dstack([c*a[...,None],a*255]).astype(np.float32)
FALL=[6,7,8,8,8];FROWS=[(84,209,188),(211,335,314),(338,465,443),(468,608,586),(611,735,715)];SOLID=False # art/motion/<id>-fall: light hurt, knockback, launch, fallen, getting up
LY=[125.3,167.5,189,209.5,251.3,293.5,314.5,336,378.5,419.8,441.5,446.5,466,504.5,546.5,588.5,609,631.5,673.5,715.5,736]
WARM=BIG=False;LINE=62
def cells(id,warm=False,up=2):
  global WARM,SOLID,BIG;WARM=warm;fall=id.endswith('-fall');SOLID=fall;N=FALL if fall else [6,7,9,8,8];rows=FROWS if fall else ROWS;p=[H+f'art/motion/{id}{e}' for e in('-big.jpg','.png','.jpg')];a=cv2.imread(next(q for q in p if os.path.exists(q)));e=np.median(a[:6].reshape(-1,3),0)
  if a[:40*a.shape[1]//W0].reshape(-1,3).std(0).max()<9:return flat(cv2.resize(a,None,fx=W0*up/a.shape[1],fy=W0*up/a.shape[1],interpolation=cv2.INTER_CUBIC),float(up),N) # nothing is written along the top
  BIG=a.shape[1]>4000;a=a if BIG else cv2.fastNlMeansDenoisingColored(a,None,2.2,2.2,5,11);bg=backdrop(a);f=a.shape[1]/W0;s=up/f*1.0
  a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA).astype(np.float32);bg=cv2.resize(bg,(a.shape[1],a.shape[0]));k=float(up);o={}
  for r,(t,b,gr) in enumerate(rows):
    for c in range(N[r]):
      x0=X0+PX*c;x1=min(1322,x0+PX+(22 if c==8 else 0));X=[int(round(q*k)) for q in(x0+1,x1-1,t,b)];ln=max(1,int(k));z=a[X[2]:X[3],X[0]:X[1]];o[r,c]=(matte(z,bg[X[2]:X[3],X[0]:X[1]],(gr-t)*k,k,X[0],X[2]),(PX/2-1)*k,(gr-t)*k)
  if BIG: # dark scraps of backdrop, away from the figure. Row 4 keeps its flying stones
    for(r,c),(z,_,_) in o.items():
      n,lab,st,_=cv2.connectedComponentsWithStats((z[...,3]>40).astype(np.uint8))
      for i in range(1,n):
        q=lab==i
        if(fall or r!=3) and st[i,4]<110*k*k and z[q][:,:3].mean()<95:z[cv2.dilate(q.astype(np.uint8),np.ones((5,5),np.uint8))>0]=0
  return o
def flat(a,k,N):
  """a sheet with no lines and no words on it: 9 across and 5 down, on plain dark slate (best, light keeps its colour) or plain magenta"""
  global LY,X0
  h,w=a.shape[:2];f=a.astype(np.float32);bg=np.median(np.concatenate([f[:6].reshape(-1,3),f[-6:].reshape(-1,3)]),0)
  if bg[0]>150 and bg[2]>150:
    mg=min(bg[0],bg[2])-bg[1];m=(np.minimum(f[...,0],f[...,2])-f[...,1])/mg
    al=np.where(m<.16,1,np.clip(1-(m-.08)/.8,0,1));c=np.clip((f-(1-al[...,None])*bg)/np.maximum(al[...,None],.15),0,255);edge=cv2.dilate((al<.6).astype(np.uint8),np.ones((3,3),np.uint8))>0
    lim=np.maximum(c[...,1]*1.3+30,0);both=np.minimum(c[...,0],c[...,2])>lim
    for q in(0,2):c[...,q]=np.where(edge&both,np.minimum(c[...,q],lim),c[...,q])
  else:
    was=(LY,X0);LY,X0=[-99],1e6+20;z=matte(f,np.zeros_like(f)+bg.astype(np.float32),h+99,k,0,0);LY,X0=was;al=z[...,3]/255;c=z[...,:3]/np.maximum(al[...,None],.02)
  z=np.dstack([c*al[...,None],al*255]).astype(np.float32);cw,ch=w/9,h/5;n,lab,st,ce=cv2.connectedComponentsWithStats((al>.25).astype(np.uint8));o={}
  big={}
  for i in range(1,n):
    q=(min(4,int(ce[i][1]//ch)),min(8,int(ce[i][0]//cw)))
    if q not in big or st[i,4]>st[big[q],4]:big[q]=i
  for r in range(5):
    feet=[st[big[r,c],1]+st[big[r,c],3] for c in range(N[r]) if (r,c) in big];gr=float(np.median(feet)) if r!=3 else float(max(feet))
    for c in range(N[r]):
      if (r,c) not in big:continue
      own=np.isin(lab,[i for i in range(1,n) if st[i,4]>5 and min(4,int(ce[i][1]//ch))==r and min(8,int(ce[i][0]//cw))==c]);own=cv2.dilate(own.astype(np.uint8),np.ones((5,5),np.uint8));x0,x1=int(max(0,(c-.35)*cw)),int(min(w,(c+1.35)*cw));y0,y1=int(max(0,gr-ch*1.1)),int(min(h,gr+4))
      o[r,c]=((z*own[...,None])[y0:y1,x0:x1],(c+.5)*cw-x0,gr-y0)
  return o
if __name__=='__main__':
  import sys,tempfile
  id=sys.argv[1];o=cells(id,len(sys.argv)>2);k=2;D=np.zeros((5*290+300,9*300+300,3),np.float32)+np.array([90,150,235],np.float32)
  for (r,c),(z,cx,gy) in o.items():
    y,x=r*290+int(210-gy)+200,c*300+int(150-cx)+100;h,w=z.shape[:2];D[y:y+h,x:x+w]=z[:h,:,:3]+D[y:y+h,x:x+w]*(1-z[:h,:,3:]/255)
  p=os.path.join(tempfile.gettempdir(),f'cut-{id}.png');cv2.imwrite(p,D);print(p)
