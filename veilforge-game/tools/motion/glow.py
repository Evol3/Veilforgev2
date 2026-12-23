"""Glowing effects drawn on black to an effect sheet.   Run after pack.py: python3 tools/motion/glow.py <id> <folder with the pictures>
Reads "glow" in art/motion/<id>-film.json: {name: {"pick": [[picture, strength, size, sweep]], "fps":, "w": how wide it is drawn, "at": "center" or "ground" (sweep, for a curved cut, is [first angle, from, to] in degrees clockwise: only that part of the curve is drawn), "peak":, "loop":, "foot": how far down it stands}, or with "stand": [cut-out pictures], "pick": [[across, up, strength] of each picture, for each frame]} and writes <id>-<name> into dist/art/x-<id>.js, square frames of 480."""
import sys,os,json,cv2,numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pack import effect
T=480
def frame(p,k=1,s=1,sweep=None):
  a=cv2.imread(p)[...,::-1].astype(np.float32);h,w=a.shape[:2];z=T/w*s;M=np.float32([[z,0,T/2-w/2*z],[0,z,T/2-h/2*z]]);a=cv2.warpAffine(cv2.GaussianBlur(a,(0,0),.4/z) if z<1 else a,M,(T,T),flags=cv2.INTER_LINEAR)
  a=np.clip((a-10)*255/245,0,255);al=a.max(2,keepdims=True);c=np.where(al>1,a*255/np.maximum(al,1),0) # black is see-through, brightness is how solid it is
  if sweep:
    b,lo,hi=sweep;Y,X=np.mgrid[:T,:T]-T/2;g=(np.degrees(np.arctan2(Y,X))-b)%360;al=al*np.clip(np.minimum((g-lo)/50+(lo<=0),(hi-g)/14+(hi>=300)),0,1)[...,None]
  return Image.fromarray(np.dstack([c,al*k]).clip(0,255).astype(np.uint8))
def cut(p):
  a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
  if a[...,3].min()>250:
    c=np.clip((a[...,:3]-10)*255/245,0,255);al=c.max(2,keepdims=True);a=np.dstack([np.where(al>1,c*255/np.maximum(al,1),0),al]) # on black: the same as frame
  a=Image.fromarray(a.clip(0,255).astype(np.uint8));return a.crop(a.point(lambda v:255*(v>24)).getchannel('A').getbbox())
def burst(P,v):
  """cut-out pictures that stand on the ground, stretched up and out from it (across below 0 mirrors it): v is [[across, up, strength], ...] for each picture"""
  O=Image.new('RGBA',(T,T));g=round(T*.92)
  for p,(sx,sy,k) in zip(P,v):
    if k<=0:continue
    z=T*.94/p.width;m=sx<0;sx=abs(sx);sy=min(sy,g/(p.height*z));q=p.resize((max(2,round(p.width*z*sx)),max(2,round(p.height*z*sy))),Image.LANCZOS);q=q.transpose(Image.FLIP_LEFT_RIGHT) if m else q;a=np.asarray(q).copy().astype(np.float32);n=max(2,q.height//9);a[-n:,:,3]*=np.linspace(1,0,n)[:,None];a[...,3]*=k # no hard line where it meets the floor
    L=Image.new('RGBA',(T,T));L.paste(Image.fromarray(a.astype(np.uint8)),((T-q.width)//2,g-q.height));O=Image.alpha_composite(O,L)
  return O
if __name__=='__main__':
  id,src=sys.argv[1:3];J=json.load(open(f'art/motion/{id}-film.json'))['glow'];f=f'dist/art/x-{id}.js';X=json.loads(open(f).read().split('=',1)[1])
  for name,v in J.items():
    n=len(v['pick']);S=Image.new('RGBA',(T*n,T))
    P=[cut(os.path.join(src,p)) for p in v.get('stand',[])]
    for i,p in enumerate(v['pick']):S.paste(burst(P,p) if P else frame(os.path.join(src,p[0]),*p[1:]),(i*T,0))
    w=v['w'];X[f'{id}-{name}']=effect(S,n,w,w,w/2,w*v.get('foot',.5),v.get('at','center'),v['fps'],v.get('peak',1),[v.get('peak',1)],name.title(),id);X[f'{id}-{name}']['loop']=bool(v.get('loop'))
  open(f,'w').write('ART.x='+json.dumps(X));print({k:len(v['src'])//1024 for k,v in X.items()})
