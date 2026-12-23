"""Draws three claw trails as an effect of their own, <id>-claw, and adds it to dist/art/x-<id>.js.   Run after pack.py: python3 tools/motion/claws.py <id> r g b"""
import sys,os,json,cv2,numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pack import effect
W,H,N,U=280,240,6,2
def frame(i,col):
  a,b=[(0,.42),(.05,.8),(.12,1),(.34,1),(.6,1),(.82,1)][i];k=[.9,1,1,.8,.5,.24][i];core=np.zeros((H*U,W*U),np.float32)
  for j,(off,w,late) in enumerate([(-34,.8,.05),(-10,1.1,0),(15,1,.02),(38,.7,.07)]):
    t=np.linspace(max(0,a-late),max(.02,b-late),70);an=-1.9+t*2.35;r=100+off;P=np.stack([(74+np.cos(an)*r*1.16)*U,(128+np.sin(an)*r*.98)*U],1);s=(t-t[0])/(t[-1]-t[0]+1e-6);th=np.sin(np.clip(s**1.5,0,1)*3.14159)**.75*9.5*w*k*U+.2
    n=np.gradient(P,axis=0);n=np.stack([-n[:,1],n[:,0]],1)/np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-6);cv2.fillPoly(core,[np.concatenate([P+n*th[:,None]*.5,(P-n*th[:,None]*.5)[::-1]]).round().astype(np.int32)],1.,cv2.LINE_AA)
  g=cv2.GaussianBlur(core,(0,0),7*U);edge=cv2.GaussianBlur(core,(0,0),1.6*U);hot=cv2.erode(core,np.ones((3,3)),iterations=U);al=np.clip(core+edge*.6+g*.75,0,1)*min(1,k+.15);c=np.array(col,np.float32)
  rgb=c*(1-hot[...,None]*.88)+255*hot[...,None]*.88;z=np.dstack([rgb*al[...,None],al*255]);z=cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA);A=z[...,3:];z[...,:3]=np.where(A>1,z[...,:3]*255/np.maximum(A,1),0);return Image.fromarray(np.clip(z,0,255).astype(np.uint8))
if __name__=='__main__':
  id=sys.argv[1];col=list(map(int,sys.argv[2:5]));S=Image.new('RGBA',(W*N,H))
  for i in range(N):S.paste(frame(i,col),(i*W,0))
  f=f'dist/art/x-{id}.js';X=json.loads(open(f).read().split('=',1)[1]);X[id+'-claw']=effect(S,N,W,H,150,124,'center',26,1,[0],'Claw',id);open(f,'w').write('ART.x='+json.dumps(X));D=Image.new('RGB',S.size,(50,40,70));D.paste(S,(0,0),S);D.save('/tmp/claw.png')
