"""Cut the painted portraits out of their backgrounds and pack all painted art.
Run: python3 tools/portraits/portraits.py <repo folder>   (needs OpenCV and Pillow)
Outlines are traced by hand: x is 0-100 across, y is 0-150 down. GrabCut tidies the edge."""
import cv2,numpy as np,sys,io,json,base64,os
from PIL import Image
P=dict(
aoi=[(25,24),(32,13),(45,9),(60,12),(68,22),(70,36),(74,46),(77,60),(83,70),(92,90),(100,102),(100,150),(0,150),(4,120),(3,92),(8,92),(20,115),(24,80),(30,68),(45,60),(46,54),(34,45),(26,38)],
brine=[(3,39),(20,24),(24,9),(34,5),(55,9),(66,12),(72,28),(83,34),(78,40),(68,42),(70,60),(78,70),(82,78),(81,62),(82,52),(92,49),(97,54),(92,56),(87,55),(84,64),(86,74),(96,80),(98,100),(98,118),(84,110),(80,120),(82,150),(3,150),(10,110),(12,85),(2,76),(8,60),(13,45)],
dren=[(20,36),(24,20),(34,12),(48,8),(62,15),(69,28),(67,44),(74,54),(82,57),(90,60),(100,78),(100,150),(2,150),(16,122),(24,95),(34,82),(42,72),(46,60),(38,52),(26,45)],
halden=[(30,28),(34,10),(48,2),(62,8),(69,24),(67,42),(66,50),(76,60),(90,66),(100,76),(100,150),(0,150),(0,82),(12,72),(30,60),(36,50),(32,40)],
ivyne=[(25,22),(38,8),(55,4),(70,9),(77,25),(80,45),(84,65),(91,78),(96,100),(100,118),(100,150),(0,150),(2,100),(14,88),(18,72),(10,68),(1,0),(6,0),(16,30),(26,58),(29,62),(27,45)],
jin=[(21,36),(25,15),(37,5),(50,1),(65,6),(75,22),(77,40),(72,50),(84,57),(96,66),(100,76),(100,150),(0,150),(0,72),(6,70),(12,100),(18,80),(26,66),(24,60),(40,56),(38,48)],
kael=[(26,14),(36,6),(48,3),(60,8),(62,24),(57,34),(66,38),(78,38),(85,52),(81,62),(89,72),(89,100),(93,118),(91,137),(80,128),(82,150),(2,150),(15,110),(23,80),(29,55),(35,46),(44,38),(34,28)],
lunette=[(21,19),(34,23),(44,19),(56,14),(64,0),(72,14),(80,24),(84,40),(86,58),(91,75),(95,100),(100,116),(100,150),(8,150),(0,130),(0,100),(10,90),(16,86),(9,86),(12,66),(24,58),(32,62),(36,50),(29,42),(24,28)],
mira=[(37,24),(42,12),(54,8),(68,13),(81,28),(90,60),(99,92),(94,112),(80,114),(77,138),(73,150),(38,150),(34,125),(28,100),(24,84),(12,74),(16,60),(1,6),(4,6),(21,60),(28,76),(34,64),(44,52),(44,42),(41,36)],
nyxara=[(29,30),(36,15),(50,10),(64,15),(74,30),(78,46),(84,50),(92,64),(91,51),(95,51),(99,68),(99,90),(92,120),(84,114),(88,130),(98,150),(2,150),(8,120),(0,100),(6,70),(20,52),(30,42)],
pell=[(23,38),(34,25),(50,20),(66,24),(75,30),(81,15),(86,18),(79,38),(85,52),(85,66),(76,74),(83,88),(85,100),(92,86),(99,78),(98,92),(88,112),(84,126),(90,150),(0,150),(0,112),(0,88),(4,62),(14,52),(30,56),(32,64),(25,48)],
puck=[(18,30),(26,14),(38,2),(55,0),(74,6),(82,22),(84,38),(81,52),(92,56),(100,62),(100,150),(2,150),(5,125),(12,115),(8,105),(0,100),(0,75),(18,63),(30,64),(42,62),(48,60),(36,50),(24,44)],
rook=[(25,28),(33,13),(46,7),(58,9),(67,20),(67,34),(62,42),(71,47),(73,56),(84,62),(100,49),(100,61),(86,72),(90,90),(100,95),(94,110),(98,150),(6,150),(14,125),(10,110),(3,80),(9,61),(24,53),(27,38),(36,38),(32,32)],
sable=[(27,30),(35,14),(50,6),(68,7),(81,18),(86,40),(90,60),(95,74),(100,86),(100,150),(4,150),(6,120),(2,100),(0,74),(8,73),(14,92),(28,110),(33,90),(34,70),(27,58),(28,45)],
seraphine=[(27,26),(27,14),(36,18),(46,11),(60,12),(70,26),(77,45),(81,60),(96,41),(99,43),(85,68),(77,84),(79,96),(91,110),(100,118),(100,150),(0,150),(4,125),(12,100),(17,84),(20,66),(30,60),(31,45),(22,38)],
toma=[(17,32),(24,15),(38,5),(52,3),(68,9),(78,24),(75,40),(82,50),(92,60),(100,76),(100,150),(0,150),(2,110),(6,82),(18,90),(26,72),(33,62),(46,58),(40,48),(26,42)],
vorr=[(3,3),(12,3),(22,38),(28,49),(40,44),(31,34),(33,20),(26,3),(38,13),(48,5),(61,9),(61,0),(71,12),(78,26),(79,40),(80,50),(93,48),(98,68),(100,84),(100,150),(0,150),(0,110),(1,64),(9,54),(16,50)],
wynn=[(12,40),(20,19),(35,8),(54,7),(71,19),(78,40),(84,60),(86,72),(95,83),(100,98),(100,150),(2,150),(5,110),(7,85),(10,60)],
ylva=[(9,0),(16,10),(28,21),(38,15),(50,11),(60,13),(63,0),(74,0),(76,16),(78,30),(82,60),(85,72),(92,60),(95,45),(86,25),(81,0),(92,0),(99,30),(100,50),(100,80),(97,110),(84,135),(84,150),(0,150),(0,110),(0,66),(12,60),(20,45),(22,34),(8,18)])
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def cut(path,poly):
  im=cv2.resize(cv2.imread(path),(768,1152),interpolation=cv2.INTER_AREA);h,w=im.shape[:2];p=np.zeros((h,w),np.uint8);cv2.fillPoly(p,[np.array([[x*w/100,y*h/150] for x,y in poly],np.int32)],255)
  pad=cv2.copyMakeBorder(p,80,80,80,80,cv2.BORDER_REPLICATE);out=cv2.dilate(pad,el(14))[80:-80,80:-80];inn=cv2.erode(pad,el(20))[80:-80,80:-80]
  m=np.full((h,w),cv2.GC_BGD,np.uint8);m[out>0]=cv2.GC_PR_BGD;m[p>0]=cv2.GC_PR_FGD;m[inn>0]=cv2.GC_FGD
  cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK);a=((m==1)|(m==3)).astype(np.uint8)*255
  # never let the colour model bite deep into the traced shape
  a=cv2.bitwise_or(a,cv2.erode(pad,el(11))[80:-80,80:-80]);a=cv2.morphologyEx(a,cv2.MORPH_OPEN,el(2));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,el(3))
  n,l,st,_=cv2.connectedComponentsWithStats(a);a=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8);return im,a
# Backdrop left inside an outline: eat inwards from the edge through pixels of these colours (hue low, high, min saturation, min value, how deep)
SKY=dict(pell=(95,118,45,110,70),ylva=(98,116,95,110,60),brine=(95,120,60,60,26),lunette=(120,168,70,40,40))
def sky(im,a,k):
  if k not in SKY:return a
  h0,h1,s0,v0,n=SKY[k];hsv=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),2),cv2.COLOR_BGR2HSV);q=((hsv[...,0]>=h0)&(hsv[...,0]<=h1)&(hsv[...,1]>s0)&(hsv[...,2]>v0)).astype(np.uint8);q=cv2.morphologyEx(q,cv2.MORPH_OPEN,el(3));out=(a==0).astype(np.uint8)
  for _ in range(n):out|=cv2.dilate(out,np.ones((3,3),np.uint8))&q
  b=np.where(out>0,0,a).astype(np.uint8);b=cv2.morphologyEx(b,cv2.MORPH_OPEN,el(3));c,l,st,_=cv2.connectedComponentsWithStats(b);return np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
def uri(im,q):
  b=io.BytesIO();im.save(b,'WEBP',quality=q,method=5);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
if __name__=='__main__':
  R=sys.argv[1];O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/');prev=[];tot=0
  for k in P:
    im,a=cut(f'{R}/public/veilforge/{k}.jpg',P[k]);a=sky(im,a,k);h,w=a.shape;al=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),1.1).astype(np.float32);x=np.arange(w);al*=np.clip(np.minimum(x,w-1-x)/26.,0,1)[None]
    rgb=cv2.cvtColor(im,cv2.COLOR_BGR2RGB);c=Image.fromarray(np.dstack([rgb,al.astype(np.uint8)])).resize((640,960),Image.LANCZOS)
    s=cv2.resize(im,(192,288),interpolation=cv2.INTER_AREA);m=cv2.dilate(cv2.resize(a,(192,288)),np.ones((9,9),np.uint8));bg=cv2.inpaint(s,(m>20).astype(np.uint8)*255,7,cv2.INPAINT_TELEA);B=cv2.resize(cv2.GaussianBlur(bg,(0,0),4),(480,720),interpolation=cv2.INTER_CUBIC);keep=cv2.GaussianBlur(255-cv2.dilate(cv2.resize(a,(480,720)),el(9)),(0,0),7).astype(np.float32)[...,None]/255;F=cv2.resize(im,(480,720),interpolation=cv2.INTER_AREA);B=(F*keep+B*(1-keep)).astype(np.uint8)
    u=Image.open(f'{R}/art/ults/{k}.jpg').convert('RGB').resize((1440,701),Image.LANCZOS)
    d=dict(cut=uri(c,84),bg=uri(Image.fromarray(cv2.cvtColor(B,cv2.COLOR_BGR2RGB)),70),full=uri(Image.fromarray(rgb).resize((800,1200),Image.LANCZOS),82));t=uri(Image.fromarray(rgb).resize((320,480),Image.LANCZOS),80);U=uri(u,80)
    open(O+k+'.js','w').write(f'ART.u.{k}='+json.dumps(d));open(os.path.dirname(os.path.abspath(__file__))+'/../../art/cards/t-'+k+'.js','w').write(f'ART.t.{k}='+json.dumps(t));open(O+'f-'+k+'.js','w').write(f'ART.f.{k}='+json.dumps(U));tot+=sum(map(len,d.values()))+len(t)+len(U)
    q=Image.new('RGB',(400,300),(230,60,160));v=c.resize((200,300));q.paste(v,(0,0),v);q.paste(Image.fromarray(cv2.cvtColor(B,cv2.COLOR_BGR2RGB)).resize((200,300)),(200,0));prev.append(q)
  e=Image.open(f'{R}/public/veilforge/entrance.jpg').convert('RGB');print(e.size);open(O+'scene.js','w').write('ART.scene='+json.dumps(uri(e.crop((0,0,1008,1500)).resize((806,1200),Image.LANCZOS),80)))
  S=Image.new('RGB',(2000,1200));[S.paste(q,(i%5*400,i//5*300)) for i,q in enumerate(prev)];S.save('/tmp/cuts.jpg',quality=88);print(tot/1e6,'MB')
