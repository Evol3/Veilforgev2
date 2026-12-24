"""A painted place that really moves.   Run: python3 tools/motion/loop.py <name> film.mp4 picture.png <row where the ground starts> <first row to keep>
The film must show the same view as the picture and end where it begins. Only what moves (smoke, fire, reflections) is taken from the small film, the rest stays the sharp picture.
The two numbers are the ones place.py got. The last frames melt into the first, so the loop has no jump. Writes dist/art/l-<name>.mp4. Then add the name to LOOPS in src/view/places.js."""
import subprocess,sys,cv2,numpy as np
MELT=8
def main(name,film,pic,hz,top):
  c=cv2.VideoCapture(film);f=[]
  while True:
    ok,p=c.read()
    if not ok:break
    f.append(p)
  a=cv2.imread(pic);H,W=a.shape[:2];size=(1760,round(H*1760/W));a=cv2.resize(a,size,interpolation=cv2.INTER_AREA);k=size[1]/H;hz*=k;top*=k;H,W=size[1],size[0]
  # the end melts into the frames before the start: play n-MELT frames, the first MELT of them mixed with the last ones
  n=len(f)-MELT;f=[cv2.addWeighted(f[i],(i+1)/(MELT+1),f[n+i],1-(i+1)/(MELT+1),0) if i<MELT else f[i] for i in range(n)]
  move=np.zeros(f[0].shape[:2],np.float32)
  for p in f[::3]:move=np.maximum(move,cv2.absdiff(p,f[0]).max(2).astype(np.float32))
  m=cv2.GaussianBlur(cv2.dilate((move>22).astype(np.float32),np.ones((9,9))),(0,0),4);m=cv2.resize(m,size)[...,None].clip(0,1);m8=(m*255).astype(np.uint8)
  g=round(W/1.7-(hz-top));u=np.linspace(0,1,g);d=H-1-hz;y=np.concatenate([np.arange(top,hz),hz+d*(.75*u+.25*u*u)]).astype(np.float32);y=y[:len(y)//2*2]
  mx=np.tile(np.arange(W,dtype=np.float32),(len(y),1));my=np.tile(y[:,None],(1,W))
  out=f'dist/art/l-{name}.mp4';q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{len(y)}','-r','24','-i','-','-an','-c:v','libx264','-preset','slow','-crf','26','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
  w=m8.astype(np.float32)/255
  for p in f:
    b=(a*(1-w)+cv2.resize(p,size,interpolation=cv2.INTER_CUBIC)*w).astype(np.uint8);b=cv2.remap(b,mx,my,cv2.INTER_LINEAR);l=b.max(2,keepdims=True).astype(np.float32);b=(b*np.where(l>150,(150+(l-150)*.45)/np.maximum(l,1),1)).astype(np.uint8);q.stdin.write(b.tobytes())
  q.stdin.close();q.wait();import os;print(W,len(y),n,'frames',os.path.getsize(out)//1024,'KB, moving',round(float((m>.5).mean())*100),'%')
if __name__=='__main__':main(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
