"""A contact sheet of animated frames, already cut out and at game size: python3 tools/motion/look.py <folder of frames or clip.mp4> out.png [step] [scale] [feet x] [feet y]"""
import sys,glob,os,subprocess,tempfile,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import key,fit,rgba
def frames(p):
  if p.endswith('.mp4'):
    d=tempfile.mkdtemp();subprocess.run(['ffmpeg','-v','error','-i',p,d+'/%03d.png'],check=True);p=d
  return sorted(glob.glob(p+'/*.png'))
if __name__=='__main__':
  a=sys.argv;L=frames(a[1]);st=int(a[3]) if len(a)>3 else 3;s=float(a[4]) if len(a)>4 else .345;x=float(a[5]) if len(a)>5 else 560;y=float(a[6]) if len(a)>6 else 835
  I=list(range(0,len(L),st));w,h=384,288;C=6;D=np.zeros(((len(I)+C-1)//C*h,C*w,3),np.uint8)+np.array([100,72,84],np.uint8)
  def one(i):return fit(key(cv2.imread(L[i])),s,x,y,w,h,158,261)
  with ThreadPoolExecutor(4) as P:
    for n,(i,r) in enumerate(zip(I,P.map(one,I))):
      Y,X=n//C*h,n%C*w;t=D[Y:Y+h,X:X+w];t[:]=np.clip(r[...,:3]+t*(1-r[...,3:]/255),0,255);cv2.putText(D,str(i),(X+6,Y+22),0,.6,(255,255,255),1,cv2.LINE_AA)
  cv2.imwrite(a[2],D)
