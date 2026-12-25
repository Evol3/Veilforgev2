"""One painted battle place to layers with depth, for a camera that moves through it (src/view/deep.js).   Run: python3 tools/motion/deep.py <place>, then build.py
Reads art/deep/<place>.json: {"from": the place in dist/art/p-<from>.js, "horizon": row where the ground begins, "band": [row where the far city fades in, row where it is whole], "towers": outlines of what stands in front of the far city, "wall": the upper edge of what stands before the towers, left to right}. All in pixels of the picture.
What a layer hides is painted in behind it, and the painted sparks go: the game has its own that move. Writes dist/art/d-<place>.js: sky, city, towers, ground. A picture painted as separate layers can replace any of them: art/deep/<place>-<layer>.png, same size."""
import sys,re,json,base64,os,cv2,numpy as np
def main(k):
  J=json.load(open(f'art/deep/{k}.json'));s=open(f'dist/art/p-{J["from"]}.js').read();a=cv2.imdecode(np.frombuffer(base64.b64decode(re.search(r'base64,([A-Za-z0-9+/=]+)',s)[1]),np.uint8),1);H,W=a.shape[:2]
  poly=lambda P,f=1.2:cv2.GaussianBlur(cv2.fillPoly(np.zeros((H,W),np.uint8),[np.array(p,np.int32) for p in P],255,cv2.LINE_AA),(0,0),f)
  wall=poly([J['wall']+[[W+9,H+9],[-9,H+9]]]);tw=poly(J['towers']);b0,b1=J['band'];hz=J['horizon']
  # sparks: small and much brighter than what is around them, in the sky and on the ground
  g=a.max(2).astype(np.int16);sp=((g-cv2.medianBlur(a,21).max(2))>16).astype(np.uint8)*255;n,lab,st,_=cv2.connectedComponentsWithStats(sp);ok=np.zeros(n,bool);ok[1:]=(st[1:,4]<330)&(st[1:,2]<34)&(st[1:,3]<34);sp=ok[lab].astype(np.uint8)*255;sp[b0+30:hz+4]=0
  moon=cv2.circle(np.zeros((H,W),np.uint8),(1032,186),172,255,-1) if k=='moonroof' else 0*g.astype(np.uint8);sp[(moon>0)]=0
  m=sp[hz:];hue=cv2.cvtColor(a[hz:],cv2.COLOR_BGR2HSV);m[(hue[...,1]<150)|(hue[...,2]<110)]=0 # on the ground only the coloured ones, not the shine of the stones
  c=cv2.inpaint(a,cv2.dilate(sp,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA)
  def fill(im,mask):
    q=.5;i=cv2.inpaint(cv2.resize(im,None,fx=q,fy=q,interpolation=cv2.INTER_AREA),(cv2.resize(mask,None,fx=q,fy=q)>8).astype(np.uint8)*255,7,cv2.INPAINT_TELEA);i=cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC);k_=cv2.GaussianBlur(cv2.dilate(mask,np.ones((5,5),np.uint8)),(0,0),2)[...,None]/255.;return (im*(1-k_)+i*k_).astype(np.uint8)
  city=c.copy();low=[[x,y] for x,y in J['wall']];behind=cv2.dilate(wall,np.ones((3,3),np.uint8))
  top=np.interp(np.arange(W),[p[0] for p in low],[p[1] for p in low]).astype(int)
  for x in range(W): # the city goes on a little behind the wall
    t=top[x]-4;d=min(70,H-t);city[t:t+d,x]=city[t-np.arange(d)-1,x]
  city=fill(city,cv2.subtract(tw,(np.arange(H)[:,None]>hz-20).astype(np.uint8)*255*np.ones((1,W),np.uint8)))
  sky=fill(c,np.maximum(tw,(np.arange(H)[:,None]>b1).astype(np.uint8)*255*np.ones((1,W),np.uint8)))
  y=np.arange(H,dtype=np.float32)[:,None];ca=np.clip((y-b0)/(b1-b0),0,1);ca=(ca*ca*(3-2*ca)*255*np.ones((1,W),np.float32)).astype(np.uint8)
  tc=c.copy()
  for x in range(W):t=top[x]-4;d=min(70,H-t);tc[t:t+d,x]=tc[t-np.arange(d)-1,x]
  tm=poly([[[x,(y+70 if y>hz-60 else y)] for x,y in p] for p in J['towers']]);e=min(H,hz+60)
  L=[('sky',sky,None,0,b1+30),('city',city,ca,b0,e),('towers',tc,tm,0,e),('ground',c,wall,min(p[1] for p in J['wall'])-4,H)];out=[]
  for name,im,al,y0,y1 in L:
    f=f'art/deep/{k}-{name}.png'
    if os.path.exists(f):p=cv2.imread(f,-1);im,al=p[...,:3],p[...,3] if p.shape[2]>3 else None
    q=im[y0:y1] if al is None else np.dstack([im[y0:y1],al[y0:y1]]);z=cv2.imencode('.webp',q,[cv2.IMWRITE_WEBP_QUALITY,86])[1];cv2.imwrite(f'/tmp/m/deep-{name}.png',q);out.append(dict(n=name,y=y0/H,h=(y1-y0)/H,src='data:image/webp;base64,'+base64.b64encode(z).decode()));print(name,q.shape,len(z)//1024,'KB')
  open(f'dist/art/d-{k}.js','w').write(f'(ART.d=ART.d||{{}}).{k}='+json.dumps(dict(a=W/H,hz=hz/H,l=out)))
if __name__=='__main__':main(sys.argv[1])
