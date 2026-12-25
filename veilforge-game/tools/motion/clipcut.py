"""Cuts the shots of an ultimate clip together and lays the sounds under them.   Run: python3 tools/motion/clipcut.py ginka out.mp4 [voice.wav, or a.wav@0.7,b.wav@3.1 for several]
Shots are in ../art/cinematics-src/<name>/, 1280 by 592 at 24 pictures a second. A shot is [file, first frame, frames, frame of the hit or -1, tint].
On a hit the picture flares and jolts for three frames. A voice is only for listening: in the game the voice is played by the game itself.
Sounds are [seconds, file, loudness, speed]: from art/sounds, or 'kit:' for the free CC0 library (path in SFXKIT)."""
import os,subprocess,sys,cv2,numpy as np
KIT=os.environ.get('SFXKIT','/home/user/robj1925/free-sfx-library/sounds/sfx-kit/')
CUTS={'ginka':('saeka-de-colmillo',[['1',0,17,-1,1],['2',0,26,-1,1],['3',0,20,-1,1],['4a',0,10,5,1],['4b',1,10,5,1],['4c',0,12,5,(1.03,1.03,.95)],['5',0,19,-1,1],['6',2,14,5,1]],
 lambda h:[[0,'ult-chant-bed-1',.7,1],[0,'aura-flame-1',.6,1],[.45,'wolf-growl-1',1.1,.85],[1.1,'kit:risers-and-fallers/riser-1s-strong',.35,1],[1.72,'wolf-growl-2',1.9,.8],[1.8,'fire-burst-2',.55,.9],[2.0,'aura-flame-1',1,1],
  *[x for i,t in enumerate(h[:3])for x in([t-.2,'kit:whooshes/whoosh-fast-hard',.5,1-.06*i],[t-.05,f'ginka-claw-{i+1}',1.2,.92],[t,f'critical-hit-flash-{i+1}',.8,.9],[t,f'heavy-impact-burst-{(4,1,3)[i]}',.75+.1*i,1],[t+.02,f'fire-cast-{i+1}',.6,1])],
  [h[3]-1.0,'kit:whooshes/whoosh-slow-hard',.5,1],[h[3]-.95,'kit:risers-and-fallers/riser-1s-strong',.5,1],[h[3]-.06,'ginka-rip-1',1.1,.88],[h[3]+.02,'ginka-rip-3',.9,1],[h[3],'ult-release-2',.75,1],[h[3],'kit:booms-and-bass/bass-sub-drop-medium',.7,1]]),
 # her ultimate as one unbroken shot: the sounds follow the picture. Slam at 5.79, the X at 6.88, white from 7.5
 'one':('saeka-one-shot',[['1',0,400,-1,1]],lambda h:[[0,'kit:booms-and-bass/bass-rumble-long',0.53,1],[.1,'kit:whooshes/whoosh-slow-medium',1.08,1],[.75,'kit:whooshes/whoosh-medium-soft',0.72,1],
  [2.2,'kit:whooshes/whoosh-medium-hard',0.94,.95],[2.75,'kit:impacts/impact-heavy-firm',1.19,1],[2.75,'kit:booms-and-bass/boom-hit-soft',1.19,1],[3.0,'claw-hit-1',0.59,.9],[3.4,'claw-hit-6',.8,.85],[3.4,'kit:impacts/impact-medium-soft',.7,1],[3.68,'claw-hit-3',1.02,.85],[3.68,'kit:impacts/impact-medium-firm',0.77,.9],[3.75,'aura-flame-1',0.59,1],[4.3,'claw-hit-5',1.1,.8],[4.3,'kit:impacts/impact-heavy-soft',0.85,1],[4.45,'kit:whooshes/whoosh-fast-medium',0.68,1],
  [4.85,'kit:cinematic-hits/cinematic-drum-big',.55,1],[4.85,'kit:risers-and-fallers/riser-1s-strong',.4,1],[5.5,'kit:whooshes/whoosh-fast-hard',.7,.9],
  [5.77,'kit:cinematic-hits/cinematic-slam-massive',1,1],[5.78,'ginka-claw-1',.8,.85],[5.79,'heavy-impact-burst-1',.9,.95],[5.82,'fire-burst-2',.8,.9],[6.0,'aura-flame-1',.8,1],[6.12,'fire-burst-1',.4,1.1],[6.3,'fire-burst-3',.45,1.05],
  [6.8,'ginka-rip-1',1.1,.9],[6.88,'ult-release-2',.9,1],[6.88,'kit:booms-and-bass/bass-sub-drop-medium',.9,1],[7.3,'fire-burst-2',.7,.8]]),
 # "The fall", her ultimate as one shot from the tower: lips 0.5 to 2.6, leans back 2.7, tips 3.2, claws alight 3.7, drops 4.5, impact 5.46, shockwave 6.0 to 6.8, X 6.9, light bursts 7.5, white from 7.96
 'fall':('saeka-fall',[['1',0,400,-1,1]],lambda h:[[0,'kit:../redeclipse-ambience/eerie_wind.ogg',0.2,1],[0,'kit:booms-and-bass/bass-rumble-long',0.36,1],[0,'aura-flame-1',0.24,.75],[.9,'kit:whooshes/whoosh-slow-soft',0.48,.8],[1.9,'aura-flame-1',0.2,.8],
  [2.66,'kit:whooshes/whoosh-slow-medium',0.72,.85],[3.1,'kit:whooshes/whoosh-slow-hard',0.6,.7],[3.2,'kit:booms-and-bass/bass-sub-drop-medium',0.36,1],[3.68,'fire-cast-1',0.6,.95],[3.72,'ginka-aura-1',0.64,1],[3.8,'fire-cast-2',0.4,1.1],
  [4.4,'kit:whooshes/whoosh-slow-hard',0.88,.9],[4.46,'kit:risers-and-fallers/riser-1s-strong',0.36,1],[4.85,'kit:whooshes/whoosh-medium-hard',0.8,.8],[5.2,'kit:whooshes/whoosh-fast-hard',0.72,.9],
  [5.44,'kit:cinematic-hits/cinematic-slam-massive',0.67,1],[5.45,'ginka-slam-1',0.61,.9],[5.46,'heavy-impact-burst-1',0.55,.9],[5.46,'kit:booms-and-bass/bass-sub-drop-long',0.49,1],[5.52,'ginka-claw-1',0.42,.8],[5.7,'ult-quake-1',0.25,1],
  [5.98,'kit:whooshes/whoosh-slow-hard',0.42,.75],[6.02,'fire-burst-2',0.29,.85],[6.3,'fire-burst-3',0.23,.9],[6.55,'fire-burst-1',0.21,1],[6.6,'kit:reverse-whooshes/reverse-whoosh-short-strong',0.21,1],
  [6.86,'ginka-rip-1',0.6,.88],[6.92,'ginka-rip-3',0.41,.85],[6.92,'kit:cinematic-hits/cinematic-drum-massive',0.41,.95],[7.48,'ult-release-2',0.46,.95],[7.5,'kit:booms-and-bass/boom-hit-strong',0.35,.9],[7.55,'fire-burst-2',0.3,.75]]),
 # Homura's ultimate as one shot: arm alight 0.5, dive 1.4, eye 1.8, back out 2.4, spiral of fire 2.6, claw up 4.4, slam 4.95, blast 5.17, dragon 5.4, wings 6.2, white from 7.0
 # Jin's ultimate as one shot: eye lit 1.42, drops hang from 1.5 (the rain stops dead), steps from 3.8, crouch 4.8, cut 5.04 to 5.17, sky torn from 5.3, white from 6.0. Blades are air and tearing, never ringing metal
 'jin':('jin-one-shot',[['1',0,400,-1,1]],lambda h:[[0,'kit:../lavender-cc0-sounds/40-cc0-water-splash-slime-sfx/loop_rain.ogg',4.5,1],[0,'kit:booms-and-bass/bass-rumble-long',.4,1],[.55,'kit:whooshes/whoosh-slow-medium',.55,.9],
  [1.38,'kit:cinematic-hits/cinematic-drum-big',.4,.85],[1.42,'kit:booms-and-bass/bass-sub-drop-medium',.6,1],[2.5,'kit:whooshes/whoosh-slow-medium',.7,.8],[3.0,'jin-rain-1',.35,1],[3.35,'jin-rain-2',.3,.95],
  [3.8,'kit:../lavender-cc0-sounds/100-cc0-sfx-2/sfx100v2_footstep_wet_01.ogg',.9,.8],[4.3,'kit:../lavender-cc0-sounds/100-cc0-sfx-2/sfx100v2_footstep_wet_02.ogg',.9,.8],[4.6,'kit:whooshes/whoosh-medium-soft',.7,.9],[4.05,'kit:risers-and-fallers/riser-1s-strong',.3,.9],
  [4.92,'sword-slash-arc-1',1.4,1],[4.96,'jin-cut-1',1.7,.92],[5.05,'heavy-crescent-slash-1',1.6,.9],[5.2,'kit:impacts/impact-heavy-hard',.8,.85],[5.21,'kit:booms-and-bass/bass-sub-drop-medium',.9,1],
  [5.32,'jin-cut-3',.8,.6],[5.4,'kit:whooshes/whoosh-slow-hard',.9,.7],[5.55,'jin-rain-3',.5,.9],[5.95,'kit:whooshes/whoosh-slow-hard',.9,.6],[6.2,'ult-release-2',.35,.9]]),
 'homura':('homura-one-shot',[['1',0,400,-1,1]],lambda h:[[0,'kit:booms-and-bass/bass-rumble-long',.5,1],[0,'aura-flame-1',.35,.8],[.5,'fire-cast-1',.8,.85],[.62,'aura-flame-1',.75,1],[.95,'fire-burst-3',.45,.9],
  [1.32,'kit:whooshes/whoosh-fast-hard',.8,.9],[1.72,'kit:cinematic-hits/cinematic-drum-big',.95,1],[1.72,'fire-burst-1',.35,.8],[2.3,'kit:whooshes/whoosh-medium-hard',.95,.95],[2.55,'fire-burst-2',.6,.85],[2.7,'aura-flame-1',.8,.9],[2.75,'kit:whooshes/whoosh-slow-medium',.8,.9],[3.4,'kit:whooshes/whoosh-slow-hard',.7,.85],[3.5,'kit:cinematic-hits/cinematic-drum-big',.4,.9],
  [3.95,'kit:risers-and-fallers/riser-1s-strong',.4,.9],[4.35,'fire-cast-2',.6,.8],[4.68,'kit:whooshes/whoosh-fast-hard',1,.9],[4.95,'kit:cinematic-hits/cinematic-metal-big',.55,.85],[4.95,'kit:impacts/impact-heavy-hard',1.1,.9],[4.95,'heavy-impact-burst-1',.9,.9],
  [5.15,'kit:cinematic-hits/cinematic-slam-massive',1,1],[5.17,'fire-burst-2',.9,.8],[5.2,'kit:booms-and-bass/bass-sub-drop-medium',.8,1],[5.45,'aura-flame-1',1,.75],[5.75,'kit:whooshes/whoosh-slow-hard',1,.7],[6.1,'kit:cinematic-hits/cinematic-drum-massive',.8,.9],[6.15,'fire-burst-3',.7,.7],
  [6.6,'ult-release-2',.7,.9],[6.85,'fire-burst-2',.8,.7]])}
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
  if f.startswith('kit:'):f=KIT+f[4:]+('' if f.endswith('.ogg') else '.wav')
  elif not os.path.exists(f):f=f'art/sounds/{f}.ogg'
  return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-af',f'aresample=48000,asetrate={int(48000*speed)},aresample=48000','-f','f32le','-ac','2','-']),np.float32).reshape(-1,2)
def hold(a,t): # a loop that ends at t with a short fade
  a=a[:int(t*48000)].copy();n=min(5000,len(a));a[-n:]*=np.linspace(1,0,n)[:,None];return a
def main(name,out,voice=None):
  fr,hits,snd=shots(name);L=int(len(fr)*2000);tail=0 if not voice or '@' in voice else 36000;mix=np.zeros((L+tail,2),np.float32)
  for t,f,v,s in snd:
    a=wav(f,s)*v;a=hold(a,1.5) if f.endswith('/loop_rain.ogg') else hold(a,5.4) if f.endswith('/eerie_wind.ogg') else a;i=max(0,int(t*48000));a=a[:len(mix)-i];mix[i:i+len(a)]+=a
  if voice:
    env=np.ones(len(mix),np.float32);said=[]
    for v in voice.split(','):
      f,_,t=v.partition('@');a=wav(f);i=int(float(t or .35)*48000);a=a[:len(mix)-i];env[i:i+len(a)]=.6;said.append((i,a))
    mix*=cv2.blur(env.reshape(-1,1),(1,4801))
    for i,a in said:mix[i:i+len(a)]+=a*1.25
  mix=np.tanh(mix*2.1)*.95;n=min(4800,len(mix));mix[-n:]*=np.linspace(1,0,n)[:,None]
  open('/tmp/cut.f32','wb').write(mix.astype(np.float32).tobytes());fr+=[fr[-1]]*(tail//2000)
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x592','-r','24','-i','-','-f','f32le','-ar','48000','-ac','2','-i','/tmp/cut.f32','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
  for f in fr:p.stdin.write(f.tobytes())
  p.stdin.close();p.wait();print(name,len(fr)/24,'s, hits at',[round(h,2) for h in hits],'peak',round(float(np.abs(mix).max()),2))
if __name__=='__main__':main(*sys.argv[1:])
