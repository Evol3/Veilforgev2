"""Build the game's sound effects from real recordings.
Run: python tools/sounds/real.py <clone of github.com/Robj1925/free-sfx-library> [names]
Every source is CC0 (public domain); art/sounds/SOURCES.md lists the files used. A sound is a few recordings laid over each other:
the crack, the body and the tail. Each version picks other recordings, so a hit never sounds the same twice.
Writes art/sounds/<name>-<n>.ogg (to listen to) and dist/art/sfx.js. With names, only those are made and nothing is packed."""
import sys,os,re,json,base64,subprocess,glob,tempfile
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(sys.argv[1],'sounds');ONLY=set(sys.argv[2:]);SR=44100
A=H+'/../../art/sounds/';O=H+'/../../dist/art/';L='lavender-cc0-sounds/';USED={}
# groups of recordings: a pattern under sounds/, and which of its files to use
G=dict(
 punch=L+'kenney_impactsounds/Audio/impactPunch_heavy_*',thud=L+'kenney_impactsounds/Audio/impactPunch_medium_*',soft=L+'kenney_impactsounds/Audio/impactSoft_heavy_*',
 plate=L+'kenney_impactsounds/Audio/impactPlate_heavy_*',clank=L+'kenney_impactsounds/Audio/impactMetal_medium_*',woodl=L+'kenney_impactsounds/Audio/impactWood_light_*',woodm=L+'kenney_impactsounds/Audio/impactWood_medium_*',
 slam=L+'100-CC0-SFX/slam_0[1457]*',crack=L+'25-CC0-bang-sfx/bang_0[14679]*',cannon=L+'25-CC0-bang-sfx/cannon_0[1245]*',crunch=L+'sci-fi-sounds/Audio/explosionCrunch_00[0134]*',lowex=L+'sci-fi-sounds/Audio/lowFrequency_explosion_00*',
 ring=L+'100-CC0-wood-metal-SFX/metal_hit_0[245]*',ping=L+'100-CC0-SFX/metal_[01][21]*',tap=L+'Micro Pack - Kitchen Knives/Big Knife - Tap *',bell=L+'100-CC0-SFX/bell_0*',gong=L+'100-CC0-SFX/gong_0*',hammer='soundkit/sfx/metal-hammer-hit-1*',grate='soundkit/sfx/metallic-grate-hit*',
 blade=L+'80-CC0-RPG-SFX/blade_0*',slice=L+'kenney_rpgaudio/Audio/knifeSlice*',scrape=L+'Micro Pack - Kitchen Knives/Big Knife - Scrape [4678]*',draw=L+'Micro Pack - Kitchen Knives/Small Knife - Unsheath *',serr=L+'Micro Pack - Kitchen Knives/Serrated Knife - Scrape [1345]*',sheet=L+'100-CC0-wood-metal-SFX/metal_sheet_0[1234]*',chain=L+'80-CC0-RPG-SFX/chain_0*',
 swish=L+'Micro Pack - Organic Wooshes/Swish [1236]*',cswish=L+'Micro Pack - Organic Wooshes/Classic Swish *',whf='sfx-kit/whooshes/whoosh-fast-*',whm='sfx-kit/whooshes/whoosh-medium-[hm]*',whs='sfx-kit/whooshes/whoosh-slow-[hm]*',air='soundkit/sfx/air-whoosh*',cloth='soundkit/sfx/fast-cloth-whoosh*',
 rev='sfx-kit/reverse-whooshes/reverse-whoosh-*-strong*',revl='sfx-kit/reverse-whooshes/reverse-whoosh-long-strong*',cymr='soundkit/sfx/cymbal-reverse-riser*',cym='soundkit/sfx/warm-crash-cymbal*',cymlong='soundkit/sfx/long-crash-cymbal*',cymshort='soundkit/sfx/short-crash-cymbal*',rise2='sfx-kit/risers-and-fallers/riser-2s-strong*',rise1='sfx-kit/risers-and-fallers/riser-1s-strong*',fall1='sfx-kit/risers-and-fallers/faller-2s-strong*',strings='soundkit/sfx/orchestral-tension-riser*',
 glass=L+'75-cc0-breaking-falling-hit-sfx/bfh1_glass_breaking_0[2345]*',shard=L+'75-cc0-breaking-falling-hit-sfx/bfh1_glass_falling_0*',rock=L+'75-cc0-breaking-falling-hit-sfx/bfh1_rock_breaking_0*',rubble=L+'75-cc0-breaking-falling-hit-sfx/bfh1_rock_falling_0[1389]*',woodb=L+'75-cc0-breaking-falling-hit-sfx/bfh1_wood_breaking_0*',creak=L+'100-CC0-wood-metal-SFX/wood_cracking_0*',
 fire=L+'80-CC0-RPG-SFX/spell_fire_0[12346]*',flame='redeclipse-ambience/fire_loop*',thunder=L+'100-cc0-sfx-2/sfx100v2_thunder_01*',thun='sfx-kit/cinematic-hits/cinematic-thunder-massive*',elec=L+'Micro Pack - NazdyNate - Electromagnetic Sounds/*',
 water=L+'40-cc0-water-splash-slime-sfx/splash_0[13578]*',flow=L+'40-cc0-water-splash-slime-sfx/loop_water_02*',bubble=L+'40-cc0-water-splash-slime-sfx/bubble_0[13]*',snow=L+'kenney_impactsounds/Audio/footstep_snow_00*',grass=L+'kenney_impactsounds/Audio/footstep_grass_00*',leaf='soundkit/sfx/paper-crumple*',
 roar=L+'80-CC0-RPG-SFX/creature_roar_0[23]*',growl=L+'80-CC0-creature-sfx-2/roar_0*',wind='redeclipse-ambience/eerie_wind*',eerie='redeclipse-ambience/eerie_ambience*',
 slamb='sfx-kit/cinematic-hits/cinematic-slam-massive*',drum='sfx-kit/cinematic-hits/cinematic-drum-massive*',drumb='sfx-kit/cinematic-hits/cinematic-drum-big*',metb='sfx-kit/cinematic-hits/cinematic-metal-massive*',braam='soundkit/sfx/cinematic-braam*',deep='sfx-kit/impacts/impact-deep-hard*',
 harp='soundkit/sfx/shimmering-harp-arpeggio*',glock='soundkit/sfx/glockenspiel-chime*',vibe='soundkit/sfx/vibraphone-sting*',piano='soundkit/sfx/warm-piano-bell*',ding='soundkit/sfx/glass-ding*',shim='soundkit/sfx/glassy-shimmer*',crys='soundkit/sfx/crystal-shimmer*',brass='soundkit/sfx/brass-fanfare-stinger*',revbell='soundkit/sfx/reverse-bell-sweep*',
 click=L+'kenney_interfacesounds/Audio/click_00[1-5]*',switch=L+'kenney_interfacesounds/Audio/switch_00[1-6]*',card=L+'kenney_casinoaudio/Audio/cardPlace*',slide=L+'kenney_casinoaudio/Audio/cardSlide[1-8]*',fan=L+'kenney_casinoaudio/Audio/cardFan*',shuffle=L+'kenney_casinoaudio/Audio/cardShuffle*',flip=L+'kenney_rpgaudio/Audio/bookFlip*',page='soundkit/sfx/book-page-flip*',tear='soundkit/sfx/paper-rip*',coin=L+'kenney_rpgaudio/Audio/handleCoins*',latch=L+'kenney_rpgaudio/Audio/metalLatch*',arrow='soundkit/sfx/fast-metal-whoosh*',string='soundkit/sfx/pizzicato-jingle-6*')
@lru_cache(None)
def files(g):
  f=sorted(glob.glob(os.path.join(R,G[g])));assert f,g+' has no files';return f
@lru_cache(None)
def load(f):
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
  x-=x.mean();x/=np.abs(x).max()+1e-9;e=np.abs(x);on=max(0,int(np.argmax(e>.06))-60);x=x[on:]
  n=len(x);w=441;q=np.sqrt(np.add.reduceat(x*x,np.arange(0,n,w))/w);z=len(q)-int(np.argmax(q[::-1]>q.max()*.01));return x[:min(n,z*w)]
# the strongest tone in a recording, in Hz
def note(x):X=np.abs(np.fft.rfft(x*np.hanning(len(x)),SR*4));return (int(X[800:16000].argmax())+800)/4
def flt(x,lo,hi):
  if lo:x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x)
  if hi:x=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x)
  return x
# one layer: (group, seconds, dB, how). p speed and pitch, hp/lp filters, d longest length, s skip into the recording, pk line its loudest moment up with the time, rv backwards, i which file, x the attack's fade-in
def layer(v,j,l):
  g,at,db,o=(*l,{})[:4];fs=files(g);f=fs[(o['i'] if 'i' in o else v+j)%len(fs)];USED.setdefault(os.path.relpath(f,R),0);x=load(f);p=o.get('p',1)*(1+((v*7+j*3)%5-2)*.012)
  if 'tune' in o:p=o['tune']/note(x)
  if 's' in o:x=x[int(o['s']*SR):]
  if 'd' in o:
    n=int(o['d']*SR*p);x=x[:n].copy();k=min(len(x),int(n*.6));x[-k:]*=np.linspace(1,0,k)**2
  if p!=1:
    q=int(round(1000*p));x=resample_poly(x,1000,q)
  if o.get('rv'):x=x[::-1]
  x=flt(x,o.get('hp'),o.get('lp'))
  if 'x' in o:k=min(len(x),int(o['x']*SR));x[:k]*=np.linspace(0,1,k)**1.5
  x=x/(np.abs(x).max()+1e-9)*10**(db/20);t=int(at*SR)
  if o.get('pk'):
    w=441;q=np.convolve(x*x,np.ones(w)/w,'same');t-=int(q.argmax())
  if t<0:x=x[-t:].copy();k=min(len(x),200);x[:k]*=np.linspace(0,1,k);t=0
  return t,x
def room(size):
  n=int(size*SR);r=np.random.default_rng(5);t=np.arange(n)/SR;ir=r.standard_normal(n)*np.exp(-6.9*t/size);ir=flt(ir,220,5200);d=int(.012*SR);return np.concatenate([np.zeros(d),ir])/np.sqrt((ir**2).sum())
# how loud it feels: the loudest 80 ms, heard through a phone speaker, which has no deep bass
def loud(x):
  y=flt(x,250,None);w=int(.08*SR);y=np.concatenate([y,np.zeros(w)]);return 10*np.log10(np.convolve(y*y,np.ones(w)/w,'same')[::50].max()+1e-12)
def make(name,v):
  r=RECIPE[name];parts=[layer(v,j,l) for j,l in enumerate(r['l'])];n=max(t+len(x) for t,x in parts);rv=r.get('room',.0);m=np.zeros(n+int((rv or .02)*SR))
  for t,x in parts:m[t:t+len(x)]+=x
  if rv:m=m+fftconvolve(m,room(rv))[:len(m)]*r.get('wet',.16)
  m=flt(m,32,None);dr=r.get('drive',1.4);m=np.tanh(m/np.abs(m).max()*dr)
  if 'len' in r:
    k=int(r['len']*SR);m=m[:k];z=min(len(m),int(k*.45));m[-z:]*=np.cos(np.linspace(0,np.pi/2,z))**1.5
  lv=r.get('lv',-15)
  for _ in range(4):
    m*=10**((lv-loud(m))/20);pk=np.abs(m).max()
    if pk<=.93:break
    m=np.tanh(m*1.1)*.93/np.tanh(max(1.1,pk*1.1))
  e=np.abs(m)>.0015;m=m[:len(m)-int(np.argmax(e[::-1]))+200];k=min(400,len(m));m[-k:]*=np.linspace(1,0,k);return m.astype(np.float32)
def S(l,n=3,**k):return dict(l=l,n=n,**k)
# ---- the pieces most sounds are built on
def body(a=0,db=0):return[('punch',a,db),('thud',a,db-5,dict(hp=180)),('slam',a,db-9,dict(hp=250,d=.3))]
def cut(a=0,db=0):return[('slice',a,db-2,dict(pk=1,hp=900)),('blade',a,db-3,dict(pk=1,hp=1500)),('ring',a+.01,db-13,dict(p=.8,hp=1800,d=.45))]
def big(a=0,db=0):return[('crack',a,db-3),('crunch',a,db-3,dict(d=1.4)),('lowex',a,db-1,dict(d=1.6)),('slam',a,db-6),('rubble',a+.1,db-14,dict(p=.85))]
RECIPE={
# taps and small things
'ui-tap':S([('woodl',0,-3,dict(hp=350,d=.09)),('click',0,-9)],5,lv=-27,drive=1),
'ui-no':S([('soft',0,0,dict(d=.16)),('woodm',.0,-8,dict(p=.8)),('woodm',.09,-10,dict(p=.72))],3,lv=-23),
'ui-step':S([('card',0,0,dict(hp=300)),('woodl',0,-8)],4,lv=-28,drive=1),
'ui-page':S([('flip',0,0,dict(hp=400,d=.35)),('slide',.02,-8)],3,lv=-26,drive=1),
'ui-aim':S([('switch',0,0),('latch',0,-8,dict(hp=900))],4,lv=-28,drive=1),
'perfect':S([('ding',0,-4),('ring',0,-6,dict(p=1.3,hp=2500)),('crys',.02,-9,dict(d=.8)),('thud',0,-6)],2,room=.9,lv=-18,len=1.2),
'warn-S':S([('tap',0,0,dict(p=1.1,d=.4)),('whf',0,-12)],2,lv=-24,room=.4),'warn-A':S([('chain',0,0,dict(d=.35)),('whm',.05,-10)],2,lv=-24,room=.4),'warn-B':S([('sheet',0,-4,dict(p=.8,d=.4)),('soft',0,0)],2,lv=-23,room=.5),
'warn-X':S([('growl',0,0,dict(p=.75,d=1)),('drumb',0,-3,dict(d=1.2)),('metb',0,-10,dict(d=1.2))],1,lv=-18,room=1,len=1.6),
'hurt':S([*body(),('cloth',0,-10),('slam',.0,-6,dict(p=.8))],4,lv=-16),
'heart-a':S([('deep',0,0,dict(d=.35)),('punch',0,-3,dict(p=.7,lp=700))],1,lv=-24,drive=2.2),'heart-b':S([('punch',0,0,dict(p=.62,lp=500)),('soft',0,-6,dict(p=.7))],1,lv=-26,drive=2.2),
'temple-bell':S([('gong',0,0,dict(p=.62,i=0)),('bell',0,-14,dict(p=.5,d=.6)),('gong',.01,-6,dict(p=.41,i=0))],1,room=3.2,wet=.3,lv=-20,len=4.2),
'glint':S([('ring',0,-4,dict(p=1.6,hp=3500)),('crys',.02,-3,dict(d=.7,hp=2000)),('draw',0,-10,dict(p=1.4,hp=2500,d=.3))],2,room=1.1,lv=-23,len=1),
'hush':S([('drum',0,0,dict(lp=900,d=2.2)),('wind',0,-9,dict(d=2.4,x=.3)),('revl',1.1,-16,dict(pk=1))],1,room=2,lv=-24,len=2.6),
'rise':S([('strings',2.05,-3,dict(pk=1,i=0)),('rise2',2.1,-5,dict(pk=1)),('cymr',2.15,-8,dict(pk=1,hp=1500))],1,room=1,lv=-19,len=2.5),
'fall':S([('fall1',0,0),('wind',0,-8,dict(d=1.4)),('cloth',.02,-6,dict(p=.8))],1,lv=-20,len=1.6),
'win':S([('brass',0,0),('drumb',0,-5),('cym',0,-10,dict(d=2.2))],1,room=1.6,lv=-16,len=3.4),
'lose':S([('gong',0,-2,dict(p=.5,i=0)),('drum',0,0,dict(d=2.4)),('wind',.1,-10,dict(d=2.6,x=.4)),('piano',.25,-9,dict(p=.6))],1,room=2.4,wet=.25,lv=-20,len=3.4),
'thunder-far':S([('thunder',0,0,dict(lp=1400)),('thun',.1,-8,dict(lp=900,d=3.5))],2,lv=-26,len=4.5,room=1.5),
'armour-break':S([('plate',0,-3),('glass',.0,-6,dict(p=.75)),('sheet',.02,-4,dict(p=.8)),('chain',.12,-9),('rubble',.1,-10,dict(hp=900))],3,room=.6,lv=-15,len=1),
# blades and blows
'arrow-whoosh':S([('whf',.1,0,dict(pk=1)),('swish',.1,-3,dict(pk=1))],5,lv=-22,len=.45),
'sword-slash-arc':S([('swish',.07,-2,dict(pk=1)),*cut(.09)],6,lv=-17,len=.6,room=.35),
'hit-spark':S([*body(),('ring',0,-10,dict(hp=1800,p=1.1,d=.25))],6,lv=-16,len=.45),
'blade-hit':S([*cut(.02,-1),*body(.02,-2),('leaf',.02,-16,dict(p=1.5,hp=1500,d=.2))],6,lv=-15,len=.65,room=.3),
'claw-hit':S([('serr',.03,-3,dict(pk=1,p=1.35,hp=1200,d=1)),('slice',.03,-3,dict(pk=1,p=1.2)),('slice',.075,-5,dict(pk=1,p=1.35)),('slice',.12,-6,dict(pk=1,p=1.05)),('tear',.03,-9,dict(p=1.5,d=.35)),*body(.03,-3)],6,lv=-15,len=.6,room=.3),
'katana-draw':S([('draw',0,0),('ring',.18,-8,dict(p=1.1,hp=2200))],2,room=.8,lv=-20,len=.9),
'heavy-hit':S([*body(0,0),('plate',0,-6),('crack',0,-9,dict(d=.35)),('deep',0,-5,dict(d=.5))],5,lv=-14,len=.8,room=.5),
'wood-hit':S([('woodm',0,0),*body(0,-2),('cloth',0,-10)],4,lv=-16,len=.5),
'heavy-crescent-slash':S([('whm',.12,0,dict(pk=1)),('swish',.1,-3,dict(pk=1,p=.8)),*cut(.13,-1),('scrape',.15,-13,dict(p=.8,pk=1,d=1.2))],4,room=.7,lv=-16,len=1),
'double-x-slash':S([('swish',.06,-3,dict(pk=1)),*cut(.07,-2),('whf',.24,-2,dict(pk=1)),*cut(.26,0),*body(.27,-2)],4,room=.6,lv=-15,len=1),
'critical-hit-flash':S([*cut(.01,-3),*body(0,0),('crack',0,-3),('hammer',0,-9,dict(hp=900,d=.7)),('deep',0,-3)],4,room=.9,lv=-13,len=1.2),
'clash':S([('hammer',0,-3,dict(d=.8)),('ring',0,-3,dict(p=.75)),('ping',.005,-5,dict(d=.5)),('plate',0,-6),('scrape',.03,-14,dict(p=1.1,d=.6))],5,room=.8,lv=-15,len=1.1),
'heavy-impact-burst':S(big(),4,room=1.2,lv=-13,len=1.8),
'arrow-release':S([('woodl',0,-2,dict(p=.7)),('string',0,-8,dict(d=.12,p=.6)),('arrow',.05,-1),('cswish',.04,-6,dict(p=1.3))],3,lv=-19,len=.45),'arrow-hit':S([('woodm',0,0,dict(p=1.2)),('thud',0,-2),('slice',0,-9,dict(pk=1))],4,lv=-17,len=.35),'spirit-arrow':S([('arrow',.08,0,dict(pk=1)),('shim',0,-8,dict(d=.6)),('whm',.1,-5,dict(pk=1))],2,room=.8,lv=-18,len=.9),
# the elements
'fire-cast':S([('fire',0,0,dict(p=.85)),('whm',.15,-7,dict(pk=1)),('flame',0,-10,dict(d=.9,x=.1))],3,lv=-18,len=1.1),'fire-hit':S([('fire',0,-1),('crunch',0,-5,dict(d=.7)),*body(0,-2),('flame',.05,-13,dict(d=.7))],5,lv=-15,len=.95),
'fire-burst':S([('fire',0,0,dict(p=.75,i=2)),*big(0,-2),('flame',.1,-10,dict(d=1.3))],3,room=1,lv=-13,len=1.7),
'ice-cast':S([('shard',0,0,dict(p=1.1)),('snow',0,-4,dict(p=.8)),('whm',.1,-8,dict(pk=1,hp=900)),('crys',.05,-11,dict(d=.8))],3,room=.9,lv=-19,len=1.1),'ice-hit':S([('glass',0,-1,dict(p=.9)),('rock',0,-6,dict(p=1.2)),*body(0,-3),('shard',.08,-9)],5,room=.6,lv=-15,len=.95),'ice-shard-burst':S([('glass',0,0,dict(p=.7)),('glass',.05,-3,dict(p=1.1)),('rock',0,-4),('lowex',0,-4,dict(d=.8)),('shard',.15,-7)],3,room=1.1,lv=-14,len=1.5),
'tide-cast':S([('water',0,0,dict(p=.8)),('bubble',.02,-7),('whm',.12,-8,dict(pk=1,lp=2500))],3,room=.5,lv=-19,len=1.1),'tide-hit':S([('water',0,0),*body(0,-2),('water',.06,-7,dict(p=.7))],5,room=.4,lv=-15,len=1),
'nature-cast':S([('grass',0,-2,dict(p=.8)),('leaf',0,-6,dict(d=.6)),('creak',.05,-5,dict(d=.6)),('swish',.1,-4,dict(pk=1))],3,room=.5,lv=-20,len=1),'nature-hit':S([('woodb',0,-1,dict(d=.7)),*body(0,-1),('grass',.02,-6)],5,lv=-15,len=.85),'nature-thorn-bloom':S([('creak',0,-4),('woodb',.12,0),('rubble',.1,-6),('leaf',.1,-9,dict(d=.8)),*body(.12,-3)],3,room=.7,lv=-15,len=1.3),
'lightning-cast':S([('elec',0,-9,dict(d=.6,hp=700)),('crack',.02,-3,dict(hp=1200,d=.3,p=1.4)),('whf',.1,-5,dict(pk=1))],3,lv=-18,len=.8),'lightning-hit':S([('crack',0,0,dict(p=1.35,hp=500,d=.5)),('sheet',0,-10,dict(p=1.5,hp=2500,d=.2)),*body(0,-3),('thunder',.03,-9,dict(s=.7,d=.9))],5,lv=-14,len=1),'lightning-strike':S([('crack',0,0,dict(p=1.2)),('crack',.07,-5,dict(p=1.5,hp=900)),('thunder',.02,-2,dict(s=.7,d=2)),('lowex',0,-3)],3,room=1.6,lv=-13,len=2.2),
'light-cast':S([('harp',0,-4,dict(d=1.2)),('ding',.0,-8),('whs',.3,-14,dict(pk=1,hp=1200))],2,room=1.4,lv=-21,len=1.5),'light-hit':S([('bell',0,-7,dict(p=.8)),*body(0,-1),('crys',0,-9,dict(d=.7)),('cymshort',0,-13,dict(d=.7))],4,room=.9,lv=-16,len=1),'holy-pillar':S([('cym',0,-6,dict(d=1.5)),('harp',0,-7,dict(d=1.4)),*big(0,-4)],2,room=1.6,lv=-15,len=2),
'void-cast':S([('revl',.75,-3,dict(pk=1,p=.8)),('growl',.1,-7,dict(p=.6,d=1)),('gong',0,-9,dict(p=.4,i=0,rv=1))],3,room=1.2,lv=-19,len=1.2),'void-hit':S([('crunch',0,0,dict(p=.7,d=1)),*body(0,-1),('gong',0,-8,dict(p=.45,i=1)),('rev',.0,-14)],5,room=1,lv=-15,len=1.2),'void-rift':S([('tear',0,-4,dict(p=.7)),('sheet',0,-5,dict(p=.55)),*big(.05,-2),('growl',.1,-9,dict(p=.5,d=1.4)),('glass',.08,-10,dict(p=.6))],3,room=1.8,lv=-14,len=2.2),
# powering up
'charge-up':S([('rise1',1.05,-1,dict(pk=1)),('fire',.1,-7,dict(p=.7)),('drumb',0,-8,dict(d=.6)),('cymr',1.1,-12,dict(pk=1,hp=2500))],2,lv=-18,len=1.35),
'buff-power-up':S([('whs',.35,-2,dict(pk=1)),('harp',.05,-8,dict(d=1.1)),('drumb',0,-6,dict(d=.7))],2,room=1,lv=-19,len=1.4),'debuff-curse':S([('growl',0,-2,dict(p=.65,d=1)),('gong',0,-4,dict(p=.45,i=1)),('fall1',0,-10,dict(d=1.1))],2,room=1.2,lv=-19,len=1.5),
'aura-flame':S([('flame',0,0,dict(d=3,x=.4)),('fire',.0,-6,dict(p=.7)),('rise2',2.6,-14,dict(pk=1))],1,lv=-22,len=3),'aura-tide':S([('flow',0,0,dict(d=4,x=.4)),('bubble',.2,-10,dict(p=.7)),('water',.0,-9,dict(p=.6))],1,lv=-22,len=3.5),'aura-holy':S([('harp',0,-6),('shim',.1,-6),('wind',0,-6,dict(d=3.5,x=.6,hp=500))],1,room=1.6,lv=-23,len=3.5),'aura-void':S([('eerie',0,0,dict(d=4,x=.5)),('growl',.1,-9,dict(p=.5)),('wind',0,-5,dict(d=4,p=.7,x=.5))],1,room=1.6,lv=-22,len=3.6),
'battle-aura-gold':S([('whs',.4,0,dict(pk=1)),('fire',0,-5,dict(p=.8)),('cym',.1,-14,dict(d=1.3))],2,room=.9,lv=-19,len=1.6),
'beam-charge':S([('rise1',1.2,0,dict(pk=1)),('elec',0,-12,dict(d=1.3,hp=400,x=.5))],1,lv=-19,len=1.4),'beam-sustain':S([('flame',0,0,dict(p=1.4,d=2.2,x=.1)),('lowex',0,-3,dict(d=2)),('whs',.4,-6,dict(pk=1))],1,lv=-18,len=2),'beam-end':S([('fall1',0,-4,dict(d=.9)),('crunch',0,0,dict(d=.8))],1,room=.8,lv=-18,len=1.1),'radiant-beam':S([('cannon',0,-2),('fire',0,-4,dict(p=.8)),('cymshort',0,-11),*body(0,-4)],2,room=1.1,lv=-15,len=1.4),
# summons
'reveal-spark':S([('slide',0,-2),('card',.12,0),('ding',.13,-12)],3,room=.7,lv=-21,len=.9),'reveal-blaze':S([('card',.05,-3),('whm',.1,-6,dict(pk=1)),('vibe',.06,-5,dict(d=1.3)),('crys',.08,-9,dict(d=1))],2,room=1.1,lv=-19,len=1.6),
'reveal-nova':S([('drumb',0,-3),('harp',.05,-4),('cym',0,-10,dict(d=1.8)),('card',0,-6)],2,room=1.7,lv=-17,len=2.4),'reveal-eclipse':S([('drum',0,0),('slamb',0,-5),('brass',.12,-6),('cymlong',0,-8,dict(d=3)),('harp',.5,-10)],1,room=2.4,lv=-15,len=3.8),
'summon-portal':S([('drum',0,-1),('whs',.4,-4,dict(pk=1)),('revbell',.0,-10),('wind',.1,-9,dict(d=2.4)),('cym',.05,-13,dict(d=2))],1,room=2.2,lv=-17,len=2.8),
# ultimates
'ult-cutin-sting':S([('cymr',.42,-9,dict(pk=1,hp=1200,p=1.6)),('drum',.42,0,dict(d=1.3)),('draw',.44,-6),('hammer',.42,-11,dict(p=.8))],2,room=1.2,lv=-16,len=1.7),
'ult-charge':S([('rise2',2.0,-1,dict(pk=1)),('strings',2.0,-7,dict(pk=1)),('fire',.2,-9,dict(p=.6)),('drumb',0,-6),('drumb',.7,-6),('drumb',1.25,-5),('drumb',1.65,-4)],1,room=.9,lv=-17,len=2.4),'ult-chant-bed':S([('eerie',0,0,dict(d=2.7,x=.4)),('strings',2.3,-6,dict(pk=1))],1,room=1.5,lv=-23,len=2.6),
'ult-release':S([('slamb',0,0),('metb',0,-7),*big(0,0),('thunder',.1,-9,dict(s=.7,d=2.2)),('cymlong',0,-13,dict(d=2))],2,room=2.2,lv=-11.5,len=2.8),'ult-aftermath':S([('rubble',0,0,dict(p=.8)),('rubble',.35,-5),('wind',0,-5,dict(d=2.6)),('rubble',.8,-8,dict(p=1.2))],2,room=1.6,lv=-22,len=2.6),
'chain-hit':S([('chain',0,-3),('clank',0,-4),*body(0,-1),('chain',.09,-8)],5,room=.3,lv=-15,len=.6),
'magic-hit':S([('fire',0,-9,dict(p=1.4,d=.4)),*body(0,0),('ding',0,-13,dict(p=.7,d=.6)),('whf',.05,-8,dict(pk=1))],5,room=.6,lv=-16,len=.8),
'shot':S([('crack',0,0),('cannon',0,-4,dict(d=.7)),('latch',.22,-16)],4,room=.7,lv=-14,len=.9),
'ash-away':S([('fire',0,-3,dict(p=.8)),('leaf',.05,-9,dict(d=.8)),('wind',0,-6,dict(d=1.4,x=.2,s=1))],3,room=.8,lv=-21,len=1.4),
'orb':S([('ding',0,-2,dict(d=.4)),('ring',0,-8,dict(p=1.4,hp=2500,d=.25))],2,room=.5,lv=-23,len=.5),
# a small bell tuned to E7, so the game can play it in the key of the summon song
'star-note':S([('ding',0,0,dict(tune=2637)),('bell',0,-20,dict(p=1.2,d=.3))],1,room=1.6,wet=.25,lv=-23,len=1.6),
'big-boom':S([('slamb',0,-1),*big(0,0),('cannon',0,-4)],3,room=1.9,lv=-12,len=2.4),
# Saeka: claws, wind and wolf. Aoi: one katana and fire
'ginka-claw':S([('serr',.03,-2,dict(pk=1,p=1.3,hp=1000,d=1)),('slice',.03,-2,dict(pk=1)),('slice',.08,-4,dict(pk=1,p=1.25)),('slice',.13,-5,dict(pk=1,p=1.1)),('swish',.05,-4,dict(pk=1)),*body(.04,-4)],5,room=.4,lv=-15,len=.8),
'ginka-rip':S([('serr',.05,-2,dict(pk=1,p=.95,hp=700)),('serr',.12,-3,dict(pk=1,p=1.2,hp=900,i=2)),('tear',.03,-4,dict(p=.8)),('sheet',.02,-7,dict(p=.7)),('growl',0,-9,dict(p=.95,d=.9)),*body(.05,-2)],3,room=.9,lv=-13.5,len=1.5),
'wolf-growl':S([('growl',0,0,dict(p=.85,d=1.4)),('wind',0,-12,dict(d=1.6))],2,room=1.2,lv=-19,len=1.8),
'aoi-claw':S([('fire',0,-3,dict(p=1.15,d=.7)),*cut(.03,0),('swish',.05,-4,dict(pk=1)),*body(.04,-4)],5,room=.4,lv=-15,len=.85),
'aoi-rip':S([('draw',0,-7),*cut(.04,0),('whm',.12,-3,dict(pk=1)),('fire',.05,-3,dict(p=.8)),('scrape',.1,-11,dict(p=.75))],2,room=1.1,lv=-13.5,len=1.6),
# the sealed card before a reveal: it lands, its seal beats (each beat fuller than the last), it breaks
'seal-land':S([('slam',0,-4),('drumb',0,-2),('card',0,-6,dict(p=.7)),('sheet',.02,-12,dict(p=.7))],1,room=1.3,lv=-17,len=1.4),
'seal-beat-a':S([('drumb',0,0,dict(p=.8)),('drumb',.17,-6,dict(p=.75)),('crys',.02,-16,dict(d=.6))],1,room=1.2,lv=-19,len=1),
'seal-beat-b':S([('drumb',0,0,dict(p=.9)),('drumb',.17,-5,dict(p=.84)),('shard',.02,-12),('strings',.75,-14,dict(pk=1,d=.8))],1,room=1.3,lv=-17,len=1.1),
'seal-beat-c':S([('drum',0,0),('drumb',.17,-3),('glass',.02,-11),('rise1',.8,-8,dict(pk=1))],1,room=1.5,lv=-15,len=1.2),
'seal-break':S([('glass',0,-2),('shard',.05,-6),('harp',.06,-8),('cym',0,-12,dict(d=1.2)),*body(0,-4)],2,room=1.3,lv=-15,len=1.8),
'seal-shatter':S([('slamb',0,-2),('glass',0,-2),('glass',.06,-5,dict(p=.8,i=1)),('shard',.12,-7),('drum',0,-3),('cymlong',0,-11,dict(d=2)),('harp',.2,-10)],2,room=2,lv=-12.5,len=2.6),
# under the blow of a UR or LR ultimate
'ult-quake':S([('slamb',0,0),('drum',0,-1),('braam',0,-5,dict(d=2)),*big(.02,-2),('thunder',.05,-9,dict(p=.8,d=2))],2,room=2.4,lv=-11.5,len=3),
'aoi-blast':S([('fire',0,-1,dict(p=.65,i=2)),*big(0,0),('cannon',.02,-3),('flame',.1,-9,dict(d=1.7))],2,room=1.7,lv=-12,len=2.3),
}
if __name__=='__main__':
  os.makedirs(A,exist_ok=True);todo=[(k,i) for k in RECIPE if not ONLY or k in ONLY for i in range(RECIPE[k]['n'])]
  def one(q):
    k,i=q;x=make(k,i);b=x.tobytes();o=A+f'{k}-{i+1}.ogg';I=['-f','f32le','-ar',str(SR),'-ac','1','-i','-']
    subprocess.run(['ffmpeg','-v','error','-y',*I,'-c:a','libvorbis','-q:a','4',o],input=b,check=True)
    with tempfile.NamedTemporaryFile(suffix='.m4a') as t:
      subprocess.run(['ffmpeg','-v','error','-y',*I,'-c:a','aac','-b:a','72k','-movflags','+faststart',t.name],input=b,check=True);d=open(t.name,'rb').read()
    return k,i,'data:audio/mp4;base64,'+base64.b64encode(d).decode(),len(x)/SR,loud(x),20*np.log10(np.abs(x).max())
  N={}
  with ThreadPoolExecutor(4) as ex:
    for k,i,u,d,l,p in ex.map(one,todo):N.setdefault(k,dict(l=[],g=0,cd=40 if RECIPE[k]['n']>3 else 60,at=0))['l'].append(u);print(f'{k}-{i+1} {d:.2f}s {l:.1f} dB peak {p:.1f}')
  if not ONLY:
    open(O+'sfx.js','w').write('ART.x='+json.dumps(N));print(len(N),'sounds',len(todo),'versions',os.path.getsize(O+'sfx.js')//1024,'KB')
    src=''.join(f'- `{f}`\n' for f in sorted(USED));open(A+'SOURCES.md','w').write('# Where the sounds come from\n\nEvery sound effect is built by `tools/sounds/real.py` from these recordings. All of them are CC0 (public domain): free to use, change and sell, no credit needed. They were taken from github.com/Robj1925/free-sfx-library, which keeps each licence text in `licenses/`. Thanks to Kenney (kenney.nl), rubberduck (OpenGameArt), Ben Burnes, Wyzowl, Soundza, NazdyNate and garsipal.\n\n'+src)
