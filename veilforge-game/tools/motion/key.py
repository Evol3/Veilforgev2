"""Takes a drawn fighter off a flat green, magenta or pink backdrop, softly, without the backdrop's colour on the edges.
key(bgr) gives a premultiplied float BGRA picture. fit(z, scale, x, y, w, h, fx, fy) puts the point x,y of it on the feet of a w x h frame."""
import cv2,numpy as np
def key(a,lo=.10,hi=.42):
  a=a[...,:3].astype(np.float32);h,w=a.shape[:2];m=max(4,h//60);b=np.median(np.concatenate([a[:m].reshape(-1,3),a[:,:m].reshape(-1,3),a[:,-m:].reshape(-1,3)]),0)
  green=b[1]>max(b[0],b[2]);k=a[...,1]-np.maximum(a[...,0],a[...,2]) if green else a[...,2]-np.maximum(a[...,1],a[...,0]*(b[1]+40)/max(b[0],1)) if b[2]>1.5*b[0] else np.minimum(a[...,0],a[...,2])-a[...,1]
  top=b[1]-max(b[0],b[2]) if green else b[2]-max(b[1],b[0]*(b[1]+40)/max(b[0],1)) if b[2]>1.5*b[0] else min(b[0],b[2])-b[1]
  s=k/top;d=np.abs(a-b).max(2);bgm=np.clip((s-lo)/(hi-lo),0,1) if green else np.clip(1-(d-26)/70,0,1)
  if not green: # red skin tones and gold sit near pink: only what is joined to the backdrop, or is exactly its colour, goes
    n,lab=cv2.connectedComponents((bgm>.02).astype(np.uint8));ok=np.zeros(n,bool);ok[np.unique(lab[d<14])]=True;ok[0]=False;bgm=np.where(ok[lab],bgm,0)
  al=1-bgm;c=np.clip((a-b*(1-al[...,None]))/np.maximum(al[...,None],.12),0,255)
  if green:c[...,1]=np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])*1.02+2);c[...,1]=np.where(al<.985,np.maximum(c[...,1],np.minimum(c[...,0],c[...,2])),c[...,1]) # grey claws and fur stay grey
  else:
    e=cv2.dilate((al<.98).astype(np.uint8),np.ones((5,5),np.uint8))>0;lim=c[...,1]*1.25+14;t=np.minimum(c[...,2],lim);c[...,2]=np.where(e&(c[...,2]>c[...,1]*1.6+20),t,c[...,2])
  n,lab,st,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8))
  for i in range(1,n):
    if st[i,4]<h*w*2e-5:al[lab==i]=0
  return np.dstack([c*al[...,None],al*255]).astype(np.float32)
def fit(z,s,x,y,w,h,fx,fy,sq=0,rot=0,dx=0,dy=0):
  """sq squashes on the feet, rot turns round the middle of the body (degrees), dx,dy moves, in sheet pixels"""
  M=np.array([[s*(1+sq*.4),0,fx+dx-x*s*(1+sq*.4)],[0,s*(1-sq),fy+dy-y*s*(1-sq)],[0,0,1]])
  if rot:M=np.vstack([cv2.getRotationMatrix2D((fx+dx,fy+dy-h*.32),rot,1),[0,0,1]])@M
  M=np.float32(M[:2]);m=cv2.GaussianBlur(z,(0,0),max(.01,.36/s)) if s<.8 else z
  r=cv2.warpAffine(m,M,(w,h),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0));l=cv2.GaussianBlur(r,(0,0),1);r[...,:3]=np.clip(r[...,:3]*1.6-l[...,:3]*.6,0,None);r[...,:3]=np.minimum(r[...,:3],r[...,3:]);return r
def rgba(r,light=1,sat=1):
  """light over 1 lifts the dark parts, so a fighter in black still reads on a night stage"""
  a=r[...,3:];o=r.copy();o[...,:3]=np.where(a>1,r[...,:3]*255/np.maximum(a,1),0)
  if light!=1:c=255*(np.clip(o[...,:3],0,255)/255)**(1/light);m=c.mean(2,keepdims=True);o[...,:3]=m+(c-m)*sat
  return np.clip(o,0,255).astype(np.uint8)[...,[2,1,0,3]]
