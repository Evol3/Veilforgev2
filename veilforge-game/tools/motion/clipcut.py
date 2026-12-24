"""Cuts the shots of an ultimate clip together and lays the sounds under them.   Run: python3 tools/motion/clipcut.py ginka out.mp4 [voice.wav]
Shots are in ../art/cinematics-src/<name>/, 1280 by 592 at 24 pictures a second. A shot is [file, first frame, frames, frame of the hit or -1, tint].
On a hit the picture flares and jolts for three frames. A voice is only for listening: in the game the voice is played by the game itself.
Sounds are [seconds, file, loudness, speed]: from art/sounds, or 'kit:' for the free CC0 library (path in SFXKIT)."""
import os,subprocess,sys,cv2,numpy as np
KIT=os.environ.get('SFXKIT','/home/user/robj1925/free-sfx-library/sounds/sfx-kit/')
CUTS={'ginka':('saeka-de-colmillo',[['1',0,17,-1,1],['2',0,26,-1,1],['3',0,20,-1,1],['4a',0,10,5,1],['4b',1,10,5,1],['4c',0,12,5,(1.03,1.03,.95)],['5',0,19,-1,1],['6',2,14,5,1]],
 lambda h:[[0,'ult-chant-bed-1',.7,1],[0,'aura-flame-1',.6,1],[.45,'wolf-growl-1',1.1,.85],[1.1,'kit:risers-and-fallers/riser-1s-strong',.35,1],[1.72,'wolf-growl-2',1.9,.8],[1.8,'fire-burst-2',.55,.9],[2.0,'aura-flame-1',1,1],
  *[x for i,t in enumerate(h[:3])for x in([t-.2,'kit:whooshes/whoosh-fast-hard',.5,1-.06*i],[t-.05,f'ginka-claw-{i+1}',1.2,.92],[t,f'critical-hit-flash-{i+1}',.8,.9],[t,f'heavy-impact-burst-{(4,1,3)[i]}',.75+.1*i,1],[t+.02,f'fire-cast-{i+1}',.6,1])],
  [h[3]-1.0,'kit:whooshes/whoosh-slow-hard',.5,1],[h[3]-.95,'kit:risers-and-fallers/riser-1s-strong',.5,1],[h[3]-.06,'ginka-rip-1',1.1,.88],[h[3]+.02,'ginka-rip-3',.9,1],[h[3],'ult-release-2',.75,1],[h[3],'kit:booms-and-bass/bass-sub-drop-medium',.7,1]])}
def shots(name):
  d,cuts,snd=CUTS[name];out=[];hits=[]
  for f,a,n,hit,tint in cuts:
    c=cv2.VideoCapture(f'../art/cinematics-src/{d}/{f}.mp4');c.set(cv2.CAP_PROP_POS_FRAMES,0)
    for _ in range(a):c.read()
    if hit>=0:hits.append((len(out)+hit-a)/24)
    for i in range(n):
      ok,p=c.read()
      if not ok:break
      if tint!=1:p=np.clip(p*np.array(tint,np.float32),0,255).astype(np.uint8)
      k=i+a-hit
      if hit>=0 and 0<=k<4:
        s=(1.09,1.05,1.025,1.01)[k];dx,dy=((14,-9),(-11,7),(6,-4),(0,0))[k];p=cv2.warpAffine(p,np.float32([[s,0,(1-s)*640+dx],[0,s,(1-s)*296+dy]]),(1280,592),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        # only the light parts flare, so the hit burns and the picture stays readable
        g=cv2.GaussianBlur(cv2.resize(p,(320,148)),(0,0),7);p=cv2.addWeighted(p,1,cv2.resize(g,(1280,592)),(1.1,.6,.3,.12)[k],0)
      out.append(p)
  return out,hits,snd(hits)
def wav(f,speed=1):
  if f.startswith('kit:'):f=KIT+f[4:]+'.wav'
  elif not os.path.exists(f):f=f'art/sounds/{f}.ogg'
  return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-af',f'aresample=48000,asetrate={int(48000*speed)},aresample=48000','-f','f32le','-ac','2','-']),np.float32).reshape(-1,2)
def main(name,out,voice=None):
  fr,hits,snd=shots(name);L=int(len(fr)*2000);tail=0 if not voice else 36000;mix=np.zeros((L+tail,2),np.float32)
  for t,f,v,s in snd:
    a=wav(f,s)*v;i=max(0,int(t*48000));a=a[:len(mix)-i];mix[i:i+len(a)]+=a
  if voice:
    a=wav(voice);i=int(.35*48000);a=a[:len(mix)-i];env=np.ones(len(mix),np.float32);env[i:i+len(a)]=.6;mix*=cv2.blur(env.reshape(-1,1),(1,4801));mix[i:i+len(a)]+=a*1.25
  mix=np.tanh(mix*2.1)*.95;n=min(4800,len(mix));mix[-n:]*=np.linspace(1,0,n)[:,None]
  open('/tmp/cut.f32','wb').write(mix.astype(np.float32).tobytes());fr+=[fr[-1]]*(tail//2000)
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x592','-r','24','-i','-','-f','f32le','-ar','48000','-ac','2','-i','/tmp/cut.f32','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
  for f in fr:p.stdin.write(f.tobytes())
  p.stdin.close();p.wait();print(name,len(fr)/24,'s, hits at',[round(h,2) for h in hits],'peak',round(float(np.abs(mix).max()),2))
if __name__=='__main__':main(*sys.argv[1:])
