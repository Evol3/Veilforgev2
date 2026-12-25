"""The fight sounds in stereo, with their weight. real.py builds the menu sounds in mono; everything named in FIGHT goes through make() here instead.
What is different: recordings keep their two channels, a layer can be placed left or right (pan, and to = where it travels), the room is a real stereo room with early echoes,
the deep end stays in (a phone skips it, headphones don't), and a blow keeps its first instant instead of being squashed.
New layer keys: pan and to from -1 to 1, w width of the recording (0 is mono)."""
import os,subprocess,numpy as np
from functools import lru_cache
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve,iirnotch,lfilter
SR=44100
def bind(q):
  global Q;Q=q
f2=lambda x,lo=None,hi=None:_f(x,lo,hi)
def _f(x,lo,hi):
  if lo:x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x,axis=0)
  if hi:x=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x,axis=0)
  return x
@lru_cache(None)
def load(f):
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
  x-=x.mean(0);x/=np.abs(x).max()+1e-9;e=np.abs(x).max(1);x=x[max(0,int(np.argmax(e>.05))-40):]
  n=len(x);w=441;q=np.sqrt(np.add.reduceat((x*x).mean(1),np.arange(0,n,w))/w);z=len(q)-int(np.argmax(q[::-1]>q.max()*.006));return x[:min(n,z*w)]
def layer(v,j,l):
  g,at,db,o=(*l,{})[:4];fs=Q.files(g);f=fs[(o['i'] if 'i' in o else v+j)%len(fs)];Q.USED.setdefault(os.path.relpath(f,Q.R),0);x=load(f);p=o.get('p',1)*(1+((v*7+j*3)%5-2)*.014)
  if 'tune' in o:p=o['tune']/Q.note(x.mean(1))
  if 's' in o:x=x[int(o['s']*SR):]
  if 'd' in o:
    n=int(o['d']*SR*p);x=x[:n].copy();k=min(len(x),int(n*.6));x[len(x)-k:]*=(np.linspace(1,0,k)**2)[:,None]
  if p!=1:x=resample_poly(x,1000,int(round(1000*p)),axis=0)
  if o.get('rv'):x=x[::-1]
  x=_f(x,o.get('hp'),o.get('lp')).copy()
  if 'x' in o:k=min(len(x),int(o['x']*SR));x[:k]*=(np.linspace(0,1,k)**1.5)[:,None]
  if 'w' in o:m=x.mean(1,keepdims=True);x=m+(x-m)*o['w']
  a=o.get('pan',0);b=o.get('to',a)
  if a or b:q=(np.linspace(a,b,len(x))+1)*np.pi/4;m=x.mean(1);s=(x-m[:,None])*.4;x=s+np.stack([np.cos(q)*m,np.sin(q)*m],1)*1.3
  x=x/(np.abs(x).max()+1e-9)*10**(db/20);t=int(at*SR)
  if o.get('pk'):e=(x*x).mean(1);w=441;t-=int(np.convolve(e,np.ones(w)/w,'same').argmax())
  if t<0:x=x[-t:].copy();k=min(len(x),200);x[:k]*=np.linspace(0,1,k)[:,None];t=0
  return t,x
@lru_cache(None)
def room(size):
  n=int(size*SR);t=np.arange(n)/SR;o=np.zeros((n+SR//10,2))
  for c in 0,1:
    r=np.random.default_rng(11+c);h=r.standard_normal(n);d=int((.014+.005*c)*SR)
    # high tones die away sooner than low ones, as they do between walls
    ir=_f(h,180,1800)*np.exp(-6.9*t/size)*1.6+_f(h,1800,7500)*np.exp(-6.9*t/(size*.45))
    o[d:d+n,c]=ir
    for k in range(6):o[int((.009+.0113*k+r.uniform(0,.006))*SR),c]+=(1 if k%2 else -1)*7*.72**k
  return o/np.sqrt((o**2).sum()/2)
# finds the narrow tones that hang on after a blow (a pan, a bell) and takes each one out
def unring(x,limit=6.5):
  from scipy.ndimage import median_filter
  n=2048;h=512;w=np.hanning(n);f=np.fft.rfftfreq(n,1/SR);b=np.where((f>850)&(f<10500))[0]
  for _ in range(14):
    y=np.concatenate([x.mean(1),np.zeros(4096)]);d=20*np.log10(np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y,n)[::h]*w,axis=1))[:,b]+1e-7);top=d.max();P=np.where(d>top-34,d-median_filter(d,(1,25)),0)
    if len(P)<9:return x
    m=np.lib.stride_tricks.sliding_window_view(P,8,axis=0).min(-1).max(0);l=[]
    while m.max()>limit and len(l)<10:
      k=int(m.argmax());l.append(f[b[k]]);m[max(0,k-4):k+5]=0
    if not l:break
    for q in l:x=lfilter(*iirnotch(q,min(30,q/70),SR),x,axis=0)
  return x
def loud(x):return max(Q.loud(x[:,0]),Q.loud(x[:,1]),Q.loud(x.mean(1)))
def make(name,v):
  r=Q.RECIPE[name];parts=[layer(v,j,l) for j,l in enumerate(r['l'])];n=max(t+len(x) for t,x in parts);rv=r.get('room',0);m=np.zeros((n+int((rv or .02)*SR)+SR//10,2))
  for t,x in parts:m[t:t+len(x)]+=x
  if rv:
    s=_f(m,140,None);ir=room(rv);m=m+np.stack([fftconvolve(s[:,c],ir[:,c])[:len(m)] for c in(0,1)],1)*r.get('wet',.17)
  m=_f(m,28,None)
  if r.get('hit'):
    k=np.abs(m).max(1);e=lambda t:sosfilt(butter(1,1/(2*np.pi*t),fs=SR,output='sos'),k)
    m=m-.3*sosfilt(butter(1,[330,620],'band',fs=SR,output='sos'),m,axis=0);m=m*(np.clip((e(.003)+1e-5)/(e(.05)+1e-5),.8,2)**.75)[:,None]
  # the deep end sits in the middle, is kept, and gets overtones so a phone still hints at it
  lo=sosfiltfilt(butter(3,130,'low',fs=SR,output='sos'),m,axis=0);c=lo.mean(1,keepdims=True);k=np.abs(c).max()+1e-9
  m=m-lo+c*.42+_f(np.tanh(c/k*4)*k,150,800)*.45
  if 'len' in r:
    k=int(r['len']*SR);m=m[:k].copy();z=min(len(m),int(k*.45));m[len(m)-z:]*=(np.cos(np.linspace(0,np.pi/2,z))**1.5)[:,None]
  if r.get('loop'):
    k=int(.4*SR);a=np.linspace(0,1,k)[:,None];m[:k]=m[:k]*np.sqrt(a)+m[-k:]*np.sqrt(1-a);m=m[:-k]
  m=unring(m);lv=r.get('lv',-15);m=m/np.abs(m).max()
  # only the loudest instants are held back, over a few milliseconds, so the blow keeps its shape
  for _ in range(4):
    m=m*10**((lv-loud(m))/20);p=np.abs(m).max(1)
    if p.max()<=.93:break
    g=np.minimum(1,.9/(p+1e-9));w=int(.0025*SR);g=np.lib.stride_tricks.sliding_window_view(np.pad(g,(w,w),mode='edge'),2*w+1).min(1);g=np.convolve(np.pad(g,(w,w),mode='edge'),np.hanning(2*w+1)/np.hanning(2*w+1).sum(),'valid');m=m*g[:,None]
  m=np.clip(m,-.96,.96)
  if not r.get('loop'):
    e=np.abs(m).max(1)>.0012;m=m[:len(m)-int(np.argmax(e[::-1]))+200].copy();k=min(400,len(m));m[len(m)-k:]*=np.linspace(1,0,k)[:,None]
  return m.astype(np.float32)
