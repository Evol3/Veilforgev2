"""Glowing effects drawn on black to an effect sheet.   Run after pack.py: python3 tools/motion/glow.py <id> <folder with the pictures>
Reads "glow" in art/motion/<id>-film.json: {name: {"pick": [[picture, strength, size]], "fps":, "w": how wide it is drawn, "at": "center" or "ground", "peak":}} and writes <id>-<name> into dist/art/x-<id>.js, square frames of 480."""
import sys,os,json,cv2,numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pack import effect
T=480
def frame(p,k=1,s=1):
  a=cv2.imread(p)[...,::-1].astype(np.float32);h,w=a.shape[:2];z=T/w*s;M=np.float32([[z,0,T/2-w/2*z],[0,z,T/2-h/2*z]]);a=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.4/z) if z<1 else a,M,(T,T),flags=cv2.INTER_LINEAR)
  a=np.clip((a-10)*255/245,0,255);al=a.max(2,keepdims=True);c=np.where(al>1,a*255/np.maximum(al,1),0) # black is see-through, brightness is how solid it is
  return Image.fromarray(np.dstack([c,al*k]).clip(0,255).astype(np.uint8))
if __name__=='__main__':
  id,src=sys.argv[1:3];J=json.load(open(f'art/motion/{id}-film.json'))['glow'];f=f'dist/art/x-{id}.js';X=json.loads(open(f).read().split('=',1)[1])
  for name,v in J.items():
    n=len(v['pick']);S=Image.new('RGBA',(T*n,T))
    for i,p in enumerate(v['pick']):S.paste(frame(os.path.join(src,p[0]),*p[1:]),(i*T,0))
    w=v['w'];X[f'{id}-{name}']=effect(S,n,w,w,w/2,w*v.get('foot',.5),v.get('at','center'),v['fps'],v.get('peak',1),[v.get('peak',1)],name.title(),id)
  open(f,'w').write('ART.x='+json.dumps(X));print({k:len(v['src'])//1024 for k,v in X.items()})
