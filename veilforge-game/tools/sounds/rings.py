"""How much a sound rings, like a pan or a bell: narrow tones between 900 Hz and 10 kHz that stay after the blow. 0 to 6 is noise and body, above 12 is a clear tink.
Rafael wants none of that in fights (25 December 2026). Run: python tools/sounds/rings.py <files>"""
import sys,subprocess,numpy as np
from scipy.ndimage import median_filter
SR=44100
def ring(x):
  if x.ndim>1:x=x.mean(1)
  x=np.concatenate([x,np.zeros(4096)]);n=2048;h=512;w=np.hanning(n);F=np.abs(np.fft.rfft(np.stack([x[i:i+n]*w for i in range(0,len(x)-n,h)]),axis=1))+1e-7;f=np.fft.rfftfreq(n,1/SR);b=(f>900)&(f<10000)
  D=20*np.log10(F[:,b]);top=D.max();P=D-median_filter(D,(1,25));k=8 # 90 ms
  if len(P)<=k:return 0.
  # a tone has to stand out in the same place for 90 ms while it is still loud enough to hear
  P=np.where(D>top-34,P,0);m=np.lib.stride_tricks.sliding_window_view(P,k,axis=0).min(-1);return float(m.max())
def read(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
if __name__=='__main__':
  for f in sys.argv[1:]:
    x=read(f);m=x.mean(1);X=np.abs(np.fft.rfft(m))**2;q=np.fft.rfftfreq(len(m),1/SR);E=X.sum()+1e-12;b=lambda l,h:100*X[(q>=l)&(q<h)].sum()/E;e=np.convolve(m*m,np.ones(441)/441,'same');p=e.argmax();t=np.argmax(e[p:]<e.max()*.01)/SR
    print('%5.1f ring | %.2fs peak %.2f tail %.2f | %3.0f %3.0f %3.0f %3.0f | %s'%(ring(x),len(m)/SR,p/SR,t,b(0,150),b(150,800),b(800,3000),b(3000,2e4),f.split('/')[-1]))
