"""Build the game's sound effects from real recordings.
Run: python tools/sounds/real.py <clone of github.com/Robj1925/free-sfx-library> [names]
Every source is CC0 (public domain); art/sounds/SOURCES.md lists the files used. A sound is a few recordings laid over each other:
the crack, the body and the tail. Each version picks other recordings, so a hit never sounds the same twice.
Writes art/sounds/<name>-<n>.ogg (to listen to) and dist/art/sfx.js. With names, only those are made and nothing is packed."""
import sys,os,re,json,base64,subprocess,glob,tempfile
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(sys.argv[1],'sounds');ONLY=set(sys.argv[2:]);SR=44100;sys.path.insert(0,H)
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
 ding='soundkit/sfx/glass-ding*',shim='soundkit/sfx/glassy-shimmer*',crys='soundkit/sfx/crystal-shimmer*',revbell='soundkit/sfx/reverse-bell-sweep*',
 click=L+'kenney_interfacesounds/Audio/click_00[1-5]*',switch=L+'kenney_interfacesounds/Audio/switch_00[1-6]*',card=L+'kenney_casinoaudio/Audio/cardPlace*',slide=L+'kenney_casinoaudio/Audio/cardSlide[1-8]*',fan=L+'kenney_casinoaudio/Audio/cardFan*',shuffle=L+'kenney_casinoaudio/Audio/cardShuffle*',flip=L+'kenney_rpgaudio/Audio/bookFlip*',page='soundkit/sfx/book-page-flip*',tear='soundkit/sfx/paper-rip*',coin=L+'kenney_rpgaudio/Audio/handleCoins*',latch=L+'kenney_rpgaudio/Audio/metalLatch*',arrow='soundkit/sfx/fast-metal-whoosh*',string='soundkit/sfx/pizzicato-jingle-6*',
 glow='sfx-kit/shimmers/shimmer-medium-soft*',glows='sfx-kit/shimmers/shimmer-short-soft*',hard='sfx-kit/impacts/impact-heavy-hard*',firm='sfx-kit/impacts/impact-medium-firm*',boomh='sfx-kit/booms-and-bass/boom-hit-strong*',dropb='sfx-kit/booms-and-bass/bass-sub-drop-short*',
 touch='sfx-kit/foley/foley-wood-touch*',latchs='sfx-kit/interface/click-latch-soft*',latchh='sfx-kit/mechanical/mechanical-latch-heavy*',lock='sfx-kit/mechanical/mechanical-lock-heavy*',swit='sfx-kit/mechanical/mechanical-switch-heavy*',cslide='sfx-kit/foley/foley-card-slide*',swipe='sfx-kit/swipes/swipe-fast-soft*',swishs='sfx-kit/swishes-and-zips/swish-*',
 # chosen by the owner on 24 December 2026
 mbtn=L+'metal_interactions/metal_button_press*',latchl='sfx-kit/mechanical/mechanical-latch-light*',ml=L+'kenney_impactsounds/Audio/impactMetal_light_*',mh=L+'kenney_impactsounds/Audio/impactMetal_heavy_*',conc=L+'kenney_impactsounds/Audio/footstep_concrete_*',tapc='sfx-kit/interface/click-tap-soft*',snapc='sfx-kit/interface/click-snap-soft*',snapf='sfx-kit/interface/click-snap-firm*',hover='sfx-kit/interface/click-hover-soft*',kopen=L+'kenney_interfacesounds/Audio/open_00*',lits='sfx-kit/impacts/impact-light-soft*',boomm='sfx-kit/booms-and-bass/boom-hit-medium*',bdrop='sfx-kit/booms-and-bass/boom-drop-strong*',swh='sfx-kit/swishes-and-zips/swish-hard*',sws='sfx-kit/swishes-and-zips/swish-soft*',swm='sfx-kit/swishes-and-zips/swish-medium*',ftouch='sfx-kit/foley/foley-card-touch*',stone=L+'80-CC0-RPG-SFX/stones_0*',istone=L+'80-CC0-RPG-SFX/item_stone_0*',bspl=L+'40-cc0-water-splash-slime-sfx/splash_*',spl2=L+'100-CC0-SFX/splash_*',metbig='sfx-kit/cinematic-hits/cinematic-metal-big*',rvi='soundkit/sfx/reverse-impact-riser*',gun='soundkit/sfx/explosive-impact-whoosh*',
 stack='sfx-kit/money/money-coin-stack*',pour='sfx-kit/money/money-coins-pour*',drop='sfx-kit/money/money-coin-drop*',leather=L+'kenney_rpgaudio/Audio/handleSmallLeather*',belt=L+'kenney_rpgaudio/Audio/beltHandle*',setdown=L+'kenney_rpgaudio/Audio/dropLeather*',gem=L+'80-CC0-RPG-SFX/item_gem_0*')
@lru_cache(None)
def files(g):
  f=sorted(glob.glob(os.path.join(R,G[g]),recursive=True));assert f,g+' has no files';return f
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
# what makes a blow read clearly: the boxy middle (350 to 650 Hz) steps back and the first instant stands out from the tail
def shape(x):
  x=x-.38*sosfilt(butter(1,[350,650],'band',fs=SR,output='sos'),x);e=np.abs(x);f=lambda t:sosfilt(butter(1,1/(2*np.pi*t),fs=SR,output='sos'),e)
  return x*np.clip((f(.004)+1e-5)/(f(.06)+1e-5),.75,1.9)**.7
# a phone can't play the deepest tones: they only eat up the loudness. So they step back and leave their overtones, which the ear hears as the same deep blow
def bass(x):
  lo=sosfiltfilt(butter(3,130,'low',fs=SR,output='sos'),x);k=np.abs(lo).max()+1e-9;h=flt(np.tanh(lo/k*5)*k,140,900);return x-.72*lo+.8*h
def make(name,v):
  r=RECIPE[name];parts=[layer(v,j,l) for j,l in enumerate(r['l'])];n=max(t+len(x) for t,x in parts);rv=r.get('room',.0);m=np.zeros(n+int((rv or .02)*SR))
  for t,x in parts:m[t:t+len(x)]+=x
  if rv:m=m+fftconvolve(m,room(rv))[:len(m)]*r.get('wet',.16)
  m=flt(m,32,None)
  if r.get('hit'):m=shape(m)
  m=bass(m);dr=r.get('drive',1.15);m=np.tanh(m/np.abs(m).max()*dr)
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
def body(a=0,db=0):return[('punch',a,db),('hard',a,db-3),('thud',a,db-8,dict(hp=180,d=.25))]
# one soft note, always from the same two (E and B), so nothing the menus do can clash with the music or with itself
def tone(a=0,db=-12,f=1319,d=.7):return('ding',a,db,dict(tune=f,d=d,x=.004))
def cut(a=0,db=0):return[('slice',a,db-2,dict(pk=1,hp=900)),('blade',a,db-3,dict(pk=1,hp=1500)),('ring',a+.01,db-13,dict(p=.8,hp=1800,d=.45))]
def big(a=0,db=0):return[('crack',a,db-2,dict(d=.5)),('boomh',a,db-1),('crunch',a,db-6,dict(d=.9)),('rubble',a+.12,db-16,dict(p=.85))]
RECIPE={
# taps and small things
'ui-tap':S([('tapc',0,0),('hover',0,-5),('snapc',0,-6)],1,lv=-28,drive=1),
'ui-no':S([('firm',0,0,dict(p=.8,lp=1800)),('firm',.1,-3,dict(p=.68,lp=1500))],2,lv=-24,len=.35),
'ui-step':S([('conc',0,0,dict(hp=150)),('istone',0,-9,dict(hp=900,d=.15))],3,lv=-24,drive=1,len=.3),
'ui-page':S([('flip',0,0,dict(hp=400,d=.35)),('slide',.02,-8)],3,lv=-26,drive=1),
'ui-aim':S([('switch',0,0),('latch',0,-8,dict(hp=900))],4,lv=-28,drive=1),
'perfect':S([('hammer',0,-4,dict(p=1.25,hp=900,d=.5)),('hard',0,-3),tone(0,-10,1976,.6)],2,room=.7,lv=-18,len=.9,hit=1),
'warn-S':S([('tap',0,0,dict(p=1.1,d=.4)),('whf',0,-12)],2,lv=-24,room=.4),'warn-A':S([('chain',0,-3,dict(d=.35,lp=6000)),('whm',.05,-6),('firm',0,-3)],2,lv=-24,room=.4),'warn-B':S([('sheet',0,-4,dict(p=.8,d=.4)),('soft',0,0)],2,lv=-23,room=.5),
'warn-X':S([('growl',0,0,dict(p=.75,d=1)),('drumb',0,-3,dict(d=1.2)),('metb',0,-10,dict(d=1.2))],1,lv=-18,room=1,len=1.6),
'hurt':S([*body(),('cloth',0,-10),('slam',.0,-6,dict(p=.8))],4,lv=-16,hit=1),
'heart-a':S([('deep',0,0,dict(d=.35)),('punch',0,-3,dict(p=.7,lp=700))],1,lv=-24,drive=2.2),'heart-b':S([('punch',0,0,dict(p=.62,lp=500)),('soft',0,-6,dict(p=.7))],1,lv=-26,drive=2.2),
'temple-bell':S([('gong',0,0,dict(p=.62,i=0)),('bell',0,-14,dict(p=.5,d=.6)),('gong',.01,-6,dict(p=.41,i=0))],1,room=3.2,wet=.3,lv=-20,len=4.2),
'glint':S([('draw',0,0,dict(hp=1200,lp=7000,d=.35)),('glows',.03,-4)],2,room=.8,lv=-25,len=.8),
'hush':S([('drum',0,0,dict(lp=900,d=2.2)),('wind',0,-9,dict(d=2.4,x=.3)),('revl',1.1,-16,dict(pk=1))],1,room=2,lv=-24,len=2.6),
'rise':S([('strings',2.05,-3,dict(pk=1,i=0)),('rise2',2.1,-5,dict(pk=1)),('cymr',2.15,-8,dict(pk=1,hp=1500))],1,room=1,lv=-19,len=2.5),
'fall':S([('fall1',0,0),('wind',0,-8,dict(d=1.4)),('cloth',.02,-6,dict(p=.8))],1,lv=-20,len=1.6),
'win':S([('drumb',0,-5,dict(d=.5)),('drumb',.2,-3,dict(d=.5)),('drum',.42,0),('boomh',.42,-4),('hammer',.42,-15,dict(p=.7,d=1)),('cym',.42,-12,dict(d=2.4)),('glow',.45,-15)],1,room=1.6,lv=-17,len=3),
'lose':S([('drum',0,0,dict(d=2.4)),('gong',0,-6,dict(p=.5,i=0)),('dropb',.05,-6),('wind',.1,-11,dict(d=2.4,x=.4))],1,room=2,lv=-21,len=3),
'thunder-far':S([('thunder',0,0,dict(lp=1400)),('thun',.1,-8,dict(lp=900,d=3.5))],2,lv=-26,len=4.5,room=1.5),
'armour-break':S([('plate',0,-3),('glass',.0,-6,dict(p=.75)),('sheet',.02,-4,dict(p=.8)),('chain',.12,-9),('rubble',.1,-10,dict(hp=900))],3,room=.6,lv=-15,len=1,hit=1),
# what the menus do, each with a sound of the thing itself: coins for money, a buckle for gear, a hammer for the forge
'ui-back':S([('latchl',0,0,dict(p=.8,hp=250)),('ml',0,-10,dict(p=.8,d=.12,hp=900))],1,lv=-27,drive=1,len=.22),
'ui-open':S([('sws',.1,-1,dict(pk=1)),('kopen',.03,-3,dict(i=0)),('lits',.12,-6)],1,lv=-26,drive=1,len=.4),
'ui-toggle':S([('swit',0,0,dict(hp=300)),('mbtn',0,-5,dict(hp=900,d=.1))],1,lv=-25,drive=1,len=.25),
'ui-card':S([('snapf',0,0),('sws',.06,-3,dict(pk=1)),('lits',0,-5)],2,lv=-24,len=.28,drive=1),
'ui-equip':S([('belt',0,-4,dict(d=.3)),('latchh',.12,0),('ring',.13,-14,dict(d=.25,hp=2000))],3,lv=-23,len=.5,room=.2),
'ui-place':S([('swm',.07,-3,dict(pk=1)),('firm',.08,0),('snapf',.08,-7)],2,lv=-20,len=.4,hit=1),
'ui-choose':S([('drumb',0,0,dict(d=.7)),('istone',0,-7,dict(d=.2)),('ml',0,-14,dict(hp=1500))],1,lv=-20,len=.9,room=.7),
'claim':S([('coin',0,0,dict(d=.45,lp=8000)),('leather',0,-5,dict(d=.25)),tone(.08,-9,1319),tone(.17,-10,1976)],3,room=.6,lv=-22,len=.9),
'buy':S([('stack',0,0),('touch',0,-3),('latchh',.3,-4),tone(.31,-14,988)],2,room=.4,lv=-21,len=.9),
'level':S([('whf',.12,-6,dict(pk=1)),('firm',.13,0),('fire',.12,-13,dict(d=.4)),('glows',.14,-10),tone(.14,-12,1319)],3,room=.6,lv=-20,len=.9),
'rank-up':S([('drumb',0,-5,dict(d=.3)),('drumb',.22,-3,dict(d=.3)),('rev',.46,-7,dict(pk=1)),('drum',.48,0,dict(d=1.4)),('hammer',.48,-6,dict(p=.75,d=1)),('boomh',.48,-3),('metbig',.48,-12)],1,lv=-15,len=2,room=1.2,hit=1),
'forge':S([('hammer',0,0,dict(p=.9,d=.45)),('punch',0,-3),('hammer',.24,-1,dict(p=1,d=.6)),('punch',.24,-2),('fire',.25,-12,dict(d=.5))],3,room=.5,lv=-19,len=1),
'melt':S([('hammer',0,-2,dict(p=.8,d=.4)),('plate',0,-2),('fire',.1,-1,dict(d=.8)),('chain',.2,-8,dict(d=.4))],1,lv=-17,len=1.1,room=.4,hit=1),
'unlock':S([('lock',0,0),('drumb',.3,-3,dict(d=1)),('glow',.32,-11)],2,room=1,lv=-20,len=1.5),
'drink':S([('bubble',0,-2),('water',.05,-8,dict(p=1.3,d=.3)),('glows',.12,-9)],2,lv=-23,len=.8),
'set-out':S([('draw',0,-5),('drumb',.14,0),('cloth',.02,-8)],2,room=.9,lv=-19,len=1.2),
# in a fight: an ability card thrown down, the charge reaching its top, a fighter awakening
'card-throw':S([('whf',.08,-2,dict(pk=1)),('ftouch',.1,-6),('boomm',.1,0,dict(d=.4)),('snapf',.1,-4)],3,lv=-17,len=.5,hit=1),
'card-slam':S([('whf',.09,-5,dict(pk=1)),('card',.1,-3),('drumb',.1,0,dict(d=.8)),('ring',.1,-13,dict(p=.8,d=.4))],2,room=.7,lv=-17,len=1,hit=1),
'charge-full':S([('draw',0,-6),('hard',.04,0),('drumb',.04,-2,dict(d=.8)),('fire',.04,-7,dict(d=.7))],2,room=.7,lv=-17,len=1.1,hit=1),
'awaken':S([('drumb',0,-7,dict(d=.25)),('drumb',.22,-5,dict(d=.25)),('drumb',.4,-3,dict(d=.25)),('rev',.6,-6,dict(pk=1)),('boomh',.62,0),('slamb',.62,-3),('drum',.62,-2),('metb',.62,-12)],1,lv=-14,len=2.6,room=1.4,hit=1),
# blades and blows
'arrow-whoosh':S([('whf',.1,0,dict(pk=1)),('swish',.1,-3,dict(pk=1))],5,lv=-22,len=.45),
'sword-slash-arc':S([('swish',.07,-2,dict(pk=1)),*cut(.09)],6,lv=-17,len=.6,room=.35),
'hit-spark':S([*body(),('ring',0,-14,dict(hp=1800,p=1.1,d=.18))],6,lv=-17,len=.35,hit=1),
'blade-hit':S([*cut(.02,-1),*body(.02,-1)],6,lv=-15,len=.5,room=.25,hit=1),
'claw-hit':S([('slice',.03,-2,dict(pk=1,p=1.2)),('slice',.07,-4,dict(pk=1,p=1.35)),('slice',.11,-5,dict(pk=1,p=1.05)),('tear',.03,-11,dict(p=1.5,d=.25)),*body(.03,-1)],6,lv=-15,len=.5,room=.25,hit=1),
'katana-draw':S([('draw',0,0),('ring',.18,-8,dict(p=1.1,hp=2200))],2,room=.8,lv=-20,len=.9),
'heavy-hit':S([('punch',0,0),('boomh',0,-6,dict(d=.5)),('hard',0,-2),('plate',0,-12)],5,lv=-14,len=.6,room=.35,hit=1),
'wood-hit':S([('woodm',0,0),*body(0,-2),('cloth',0,-10)],4,lv=-16,len=.5,hit=1),
'heavy-crescent-slash':S([('whm',.12,0,dict(pk=1)),('swish',.1,-3,dict(pk=1,p=.8)),*cut(.13,-1),('scrape',.15,-13,dict(p=.8,pk=1,d=1.2))],4,room=.7,lv=-16,len=1,hit=1),
'double-x-slash':S([('swish',.06,-3,dict(pk=1)),*cut(.07,-2),('whf',.24,-2,dict(pk=1)),*cut(.26,0),*body(.27,-2)],4,room=.6,lv=-15,len=1,hit=1),
'critical-hit-flash':S([*cut(.01,-4),*body(0,0),('crack',0,-3,dict(d=.35)),('hammer',0,-12,dict(hp=900,d=.5)),('boomh',0,-6,dict(d=.6))],4,room=.6,lv=-13.5,len=.9,hit=1),
'clash':S([('hammer',0,-3,dict(d=.8)),('ring',0,-3,dict(p=.75)),('ping',.005,-5,dict(d=.5)),('plate',0,-6),('scrape',.03,-14,dict(p=1.1,d=.6))],5,room=.8,lv=-15,len=1.1,hit=1),
'heavy-impact-burst':S(big(),4,room=1.2,lv=-13,len=1.8,hit=1),
'arrow-release':S([('woodl',0,-2,dict(p=.7)),('string',0,-8,dict(d=.12,p=.6)),('arrow',.05,-1),('cswish',.04,-6,dict(p=1.3))],3,lv=-19,len=.45),'arrow-hit':S([('woodm',0,0,dict(p=1.2)),('thud',0,-2),('slice',0,-9,dict(pk=1))],4,lv=-17,len=.35,hit=1),'spirit-arrow':S([('arrow',.08,0,dict(pk=1)),('shim',0,-8,dict(d=.6)),('whm',.1,-5,dict(pk=1))],2,room=.8,lv=-18,len=.9),
# the elements
'fire-cast':S([('fire',0,0,dict(p=.85)),('whm',.15,-7,dict(pk=1)),('flame',0,-10,dict(d=.9,x=.1))],3,lv=-18,len=1.1),'fire-hit':S([('fire',0,-1),('crunch',0,-5,dict(d=.7)),*body(0,-2),('flame',.05,-13,dict(d=.7))],5,lv=-15,len=.95,hit=1),
'fire-burst':S([('fire',0,0,dict(p=.75,i=2)),*big(0,-2),('flame',.1,-10,dict(d=1.3))],3,room=1,lv=-13,len=1.7,hit=1),
'ice-cast':S([('shard',0,0,dict(p=1.1)),('snow',0,-4,dict(p=.8)),('whm',.1,-8,dict(pk=1,hp=900)),('crys',.05,-11,dict(d=.8))],3,room=.9,lv=-19,len=1.1),'ice-hit':S([('glass',0,-1,dict(p=.9)),('rock',0,-6,dict(p=1.2)),*body(0,-3),('shard',.08,-9)],5,room=.6,lv=-15,len=.95,hit=1),'ice-shard-burst':S([('glass',0,0,dict(p=.7)),('glass',.05,-3,dict(p=1.1)),('rock',0,-4),('lowex',0,-4,dict(d=.8)),('shard',.15,-7)],3,room=1.1,lv=-14,len=1.5),
'tide-cast':S([('water',0,0,dict(p=.8)),('bubble',.02,-7),('whm',.12,-8,dict(pk=1,lp=2500))],3,room=.5,lv=-19,len=1.1),'tide-hit':S([('bspl',0,0,dict(i=2)),('spl2',0,-3,dict(i=0)),('crack',0,-9,dict(d=.12,hp=1200)),('bspl',.12,-6,dict(p=1.25,i=6))],3,lv=-15,len=.8,room=.2),
'nature-cast':S([('grass',0,-2,dict(p=.8)),('leaf',0,-6,dict(d=.6)),('creak',.05,-5,dict(d=.6)),('swish',.1,-4,dict(pk=1))],3,room=.5,lv=-20,len=1),'nature-hit':S([('rock',0,0,dict(d=.6)),('woodb',.02,-1,dict(p=.8)),('boomm',0,-4,dict(d=.5)),('creak',.1,-6,dict(d=.5)),('stone',.15,-8,dict(d=.5))],3,lv=-15,len=1.1,room=.4),'nature-thorn-bloom':S([('creak',0,-4),('woodb',.12,0),('rubble',.1,-6),('leaf',.1,-9,dict(d=.8)),*body(.12,-3)],3,room=.7,lv=-15,len=1.3),
'lightning-cast':S([('elec',0,-9,dict(d=.6,hp=700)),('crack',.02,-3,dict(hp=1200,d=.3,p=1.4)),('whf',.1,-5,dict(pk=1))],3,lv=-18,len=.8),'lightning-hit':S([('crack',0,0,dict(p=1.35,hp=500,d=.5)),('sheet',0,-10,dict(p=1.5,hp=2500,d=.2)),*body(0,-3),('thunder',.03,-9,dict(s=.7,d=.9))],5,lv=-14,len=1,hit=1),'lightning-strike':S([('crack',0,0,dict(p=1.2)),('crack',.07,-5,dict(p=1.5,hp=900)),('thunder',.02,-2,dict(s=.7,d=2)),('lowex',0,-3)],3,room=1.6,lv=-13,len=2.2),
'light-cast':S([('glows',.0,-3),('whs',.22,-9,dict(pk=1,hp=700)),tone(.04,-11)],2,room=.9,lv=-25,len=.9),'light-hit':S([('bell',0,-7,dict(p=.8)),*body(0,-1),('crys',0,-9,dict(d=.7)),('cymshort',0,-13,dict(d=.7))],4,room=.9,lv=-16,len=1,hit=1),'holy-pillar':S([('cym',0,-9,dict(d=1.3)),('glow',0,-9),*big(0,-2)],2,room=1.3,lv=-15,len=1.8),
'void-cast':S([('revl',.75,-3,dict(pk=1,p=.8)),('growl',.1,-7,dict(p=.6,d=1)),('gong',0,-9,dict(p=.4,i=0,rv=1))],3,room=1.2,lv=-19,len=1.2),'void-hit':S([('crunch',0,0,dict(p=.7,d=1)),*body(0,-1),('gong',0,-8,dict(p=.45,i=1)),('rev',.0,-14)],5,room=1,lv=-15,len=1.2,hit=1),'void-rift':S([('tear',0,-4,dict(p=.7)),('sheet',0,-5,dict(p=.55)),*big(.05,-2),('growl',.1,-9,dict(p=.5,d=1.4)),('glass',.08,-10,dict(p=.6))],3,room=1.8,lv=-14,len=2.2),
# powering up
'charge-up':S([('rise1',1.05,-1,dict(pk=1)),('fire',.1,-7,dict(p=.7)),('drumb',0,-8,dict(d=.6)),('cymr',1.1,-12,dict(pk=1,hp=2500))],2,lv=-18,len=1.35),
'buff-power-up':S([('whs',.3,-2,dict(pk=1)),('firm',.3,-4,dict(p=.8)),('glows',.3,-11)],2,room=.6,lv=-22,len=.9),'debuff-curse':S([('growl',0,-2,dict(p=.65,d=1)),('gong',0,-4,dict(p=.45,i=1)),('fall1',0,-10,dict(d=1.1))],2,room=1.2,lv=-19,len=1.5),
'aura-flame':S([('flame',0,0,dict(d=3,x=.4)),('fire',.0,-6,dict(p=.7)),('rise2',2.6,-14,dict(pk=1))],1,lv=-22,len=3),'aura-tide':S([('flow',0,0,dict(d=4,x=.4)),('bubble',.2,-10,dict(p=.7)),('water',.0,-9,dict(p=.6))],1,lv=-22,len=3.5),'aura-holy':S([('glow',0,-6),('glow',1.1,-8),('wind',0,-4,dict(d=3.5,x=.6,hp=500))],1,room=1.4,lv=-25,len=3.2),'aura-void':S([('eerie',0,0,dict(d=4,x=.5)),('growl',.1,-9,dict(p=.5)),('wind',0,-5,dict(d=4,p=.7,x=.5))],1,room=1.6,lv=-22,len=3.6),
'battle-aura-gold':S([('whs',.4,0,dict(pk=1)),('fire',0,-5,dict(p=.8)),('cym',.1,-14,dict(d=1.3))],2,room=.9,lv=-19,len=1.6),
'beam-charge':S([('rise1',1.2,0,dict(pk=1)),('elec',0,-12,dict(d=1.3,hp=400,x=.5))],1,lv=-19,len=1.4),'beam-sustain':S([('flame',0,0,dict(p=1.4,d=2.2,x=.1)),('lowex',0,-3,dict(d=2)),('whs',.4,-6,dict(pk=1))],1,lv=-18,len=2),'beam-end':S([('fall1',0,-4,dict(d=.9)),('crunch',0,0,dict(d=.8))],1,room=.8,lv=-18,len=1.1),'radiant-beam':S([('cannon',0,-2),('fire',0,-4,dict(p=.8)),('cymshort',0,-11),*body(0,-4)],2,room=1.1,lv=-15,len=1.4),
# summons
'reveal-spark':S([('swishs',.05,-6,dict(pk=1)),('card',.06,0),('thud',.06,-9)],3,room=.4,lv=-22,len=.5),'reveal-blaze':S([('swishs',.06,-5,dict(pk=1)),('card',.08,-2),('firm',.08,-2),('glows',.09,-10),tone(.09,-13)],2,room=.9,lv=-20,len=1.1),
'reveal-nova':S([('rvi',.35,-5,dict(pk=1)),('bdrop',.37,0),('slamb',.37,-3),('gun',.37,-7,dict(d=1))],1,lv=-16,len=2.1,room=1,hit=1),'reveal-eclipse':S([('drum',0,0),('slamb',0,-4),('boomh',0,-3),('dropb',.03,-5),('metb',0,-13),('cym',0,-13,dict(d=2.4)),('gong',.02,-13,dict(p=.5,i=0))],1,room=2,lv=-15,len=3.2,hit=1),
'summon-portal':S([('drum',0,-1),('whs',.4,-4,dict(pk=1)),('wind',.1,-9,dict(d=2.2)),('dropb',.05,-8)],1,room=1.8,lv=-19,len=2.4),
# ultimates
'ult-cutin-sting':S([('rev',.4,-7,dict(pk=1)),('drum',.42,0,dict(d=1)),('hard',.42,-3),('draw',.44,-9)],2,room=.9,lv=-17,len=1.4),
'ult-charge':S([('rise2',2.0,-1,dict(pk=1)),('strings',2.0,-7,dict(pk=1)),('fire',.2,-9,dict(p=.6)),('drumb',0,-6),('drumb',.7,-6),('drumb',1.25,-5),('drumb',1.65,-4)],1,room=.9,lv=-17,len=2.4),'ult-chant-bed':S([('eerie',0,0,dict(d=2.7,x=.4)),('strings',2.3,-6,dict(pk=1))],1,room=1.5,lv=-23,len=2.6),
'ult-release':S([('boomh',0,0),('slamb',0,-3),('crack',0,-3,dict(d=.5)),('metb',0,-12),('rubble',.15,-17)],2,room=1.6,lv=-12,len=2.2,hit=1),'ult-aftermath':S([('rubble',0,0,dict(p=.8)),('rubble',.35,-5),('wind',0,-5,dict(d=2.6)),('rubble',.8,-8,dict(p=1.2))],2,room=1.6,lv=-22,len=2.6),
'chain-hit':S([('chain',0,-3),('clank',0,-4),*body(0,-1),('chain',.09,-8)],5,room=.3,lv=-15,len=.6,hit=1),
'magic-hit':S([('fire',0,-9,dict(p=1.4,d=.4)),*body(0,0),('ding',0,-13,dict(p=.7,d=.6)),('whf',.05,-8,dict(pk=1))],5,room=.6,lv=-16,len=.8,hit=1),
'shot':S([('crack',0,0),('cannon',0,-4,dict(d=.7)),('latch',.22,-16)],4,room=.7,lv=-14,len=.9,hit=1),
'ash-away':S([('fire',0,-3,dict(p=.8)),('leaf',.05,-9,dict(d=.8)),('wind',0,-6,dict(d=1.4,x=.2,s=1))],3,room=.8,lv=-21,len=1.4),
'orb':S([('ding',0,0,dict(tune=1319,d=.35,lp=6000)),('latchs',0,-8)],2,room=.4,lv=-24,len=.4),
# a small bell tuned to E7, so the game can play it in the key of the summon song
'star-note':S([('ding',0,0,dict(tune=2637)),('bell',0,-20,dict(p=1.2,d=.3))],1,room=1.6,wet=.25,lv=-23,len=1.6),
'big-boom':S([('boomh',0,0),('slamb',0,-4),('crack',0,-4,dict(d=.5)),('rubble',.12,-15)],3,room=1.4,lv=-13,len=1.9,hit=1),
# Saeka: claws, wind and wolf. Aoi: one katana and fire
'ginka-rip':S([('swh',.05,-3,dict(pk=1)),('slice',.06,0,dict(pk=1)),('slice',.1,-2,dict(pk=1,p=1.2)),('slice',.14,-3,dict(pk=1,p=1.1)),('whm',.3,-3,dict(pk=1)),('slice',.32,1,dict(pk=1,p=.9)),('slice',.36,-1,dict(pk=1,p=1.1)),('slice',.4,-2,dict(pk=1)),('boomh',.34,0),('hard',.34,0),('crack',.34,-5,dict(d=.4))],3,lv=-13,len=1.5,room=.8,hit=1),
'wolf-growl':S([('growl',0,0,dict(p=.85,d=1.4)),('wind',0,-12,dict(d=1.6))],2,room=1.2,lv=-19,len=1.8),
'aoi-claw':S([('fire',0,-3,dict(p=1.15,d=.7)),*cut(.03,0),('swish',.05,-4,dict(pk=1)),*body(.04,-4)],5,room=.4,lv=-15,len=.85,hit=1),
'aoi-rip':S([('draw',0,-7),*cut(.04,0),('whm',.12,-3,dict(pk=1)),('fire',.05,-3,dict(p=.8)),('scrape',.1,-11,dict(p=.75))],2,room=1.1,lv=-13.5,len=1.6,hit=1),
# the sealed card before a reveal: it lands, its seal beats (each beat fuller than the last), it breaks
'seal-land':S([('slam',0,-4),('drumb',0,-2),('card',0,-6,dict(p=.7)),('sheet',.02,-12,dict(p=.7))],1,room=1.3,lv=-17,len=1.4),
'seal-beat-a':S([('drum',0,0,dict(d=.8,p=.85)),('drumb',.17,-3,dict(d=.5))],1,lv=-19,len=1.1,room=1.4),
'seal-beat-b':S([('drum',0,0,dict(d=1)),('drumb',.17,-2,dict(d=.6)),('rock',.03,-9,dict(d=.6)),('rise1',.8,-13,dict(pk=1))],1,lv=-17,len=1.15,room=1.4),
'seal-beat-c':S([('drum',0,0),('drumb',.17,-3),('glass',.02,-11),('rise1',.8,-8,dict(pk=1))],1,room=1.5,lv=-15,len=1.2),
'seal-break':S([('glass',0,-2),('shard',.05,-7),('hard',0,0),('boomh',0,-6)],2,room=1,lv=-15,len=1.3,hit=1),
'seal-shatter':S([('glass',0,-1),('shard',.06,-6),('hard',0,0),('boomh',0,-1),('drum',0,-3),('mh',0,-9)],1,lv=-13,len=2.1,room=1.3,hit=1),
# under the blow of a UR or LR ultimate
'ult-quake':S([('drum',0,0),('dropb',0,-1),('lowex',0,-4,dict(d=1.6)),('thunder',.08,-13,dict(p=.8,d=1.8,lp=2500))],2,room=2,lv=-13,len=2.4),
'aoi-blast':S([('fire',0,-1,dict(p=.65,i=2)),*big(0,0),('cannon',.02,-3),('flame',.1,-9,dict(d=1.7))],2,room=1.7,lv=-12,len=2.3,hit=1),
}
# ---- made for one fighter, and for moments of a fight (25 December 2026). Stereo: see stereo.py
D=dict
# more recordings: a saw's flick and a steel sword for claws, stomps and big drums for weight, a real wolf
G.update(flick=L+'bb - Japanese Pull Saw (Oct 2021)/Flick 0*',sawsc=L+'bb - Japanese Pull Saw (Oct 2021)/Scrape 0*',cutp=L+'Micro Pack - Paper Cutter/Cut Paper [1-8]*',howl=L+'80-CC0-creature-SFX/howl*',beast=L+'beast_or_animal/Growl*',stomp=L+'80-CC0-creature-sfx-2/stomp_01*',
 subl='sfx-kit/booms-and-bass/bass-sub-drop-medium*',subL='sfx-kit/booms-and-bass/bass-sub-drop-long*',rumb='sfx-kit/booms-and-bass/bass-rumble-medium*',rumL='sfx-kit/booms-and-bass/bass-rumble-long*',hvs='sfx-kit/impacts/impact-heavy-*',revs='sfx-kit/reverse-whooshes/reverse-whoosh-short-strong*',slowr='soundkit/sfx/reverse-reverbed-breath-whoosh*',subc='soundkit/sfx/cinematic-sub-drop*',anvil='stargate-sample-pack/**/*jewelers_anvil*',mdrum='stargate-sample-pack/**/*medieval_drum_2*',rods='stargate-sample-pack/**/*big_metal_rods*')
# three claws through the air and through armour: k is how hard. They travel from side a to side b
def rake(at,k=0,a=-.7,b=.6,p=1):
  return [('swh',at+.0,-3+k,D(pk=1,pan=a,to=b,p=p)),*[(g,at+.022*i,[-1,-2,-3][i]+k,D(pk=1,p=p*[1,1.17,.88][i],pan=a+(b-a)*i/2,hp=700)) for i,g in enumerate(['slice','flick','slice'])],('cutp',at+.01,-7+k,D(pk=1,p=.8*p,hp=1200,pan=b*.5)),('serr',at+.02,-12+k,D(p=1.2*p,hp=2200,d=.35,pan=a,to=b))]
# the body of a blow: what cracks, what you feel, what falls
def blow(at,k=0):return[('punch',at,-1+k),('hvs',at,-3+k,D(i=1)),('mdrum',at,-5+k,D(d=.3,p=.8)),('crack',at,-8+k,D(d=.16,hp=900))]
RECIPE.update({
'ginka-claw':S([*rake(.05),('punch',.055,-5),('hvs',.055,-8,D(i=0,d=.25))],6,room=.45,wet=.14,lv=-16,len=.75,hit=1),
'ginka-spark':S([*blow(0),('subl',0,-9,D(d=.4)),('clank',.004,-13,D(hp=1500,d=.25,pan=.3)),('plate',.01,-13,D(d=.3,pan=-.3))],5,room=.55,wet=.15,lv=-15.5,len=.8,hit=1),
'ginka-slam':S([('whm',.04,-8,D(pk=1)),('slamb',.05,-1),('stomp',.05,-3,D(p=.7)),('cannon',.05,-4,D(d=.9)),('subL',.05,-7,D(d=1.5)),('crack',.052,-3,D(hp=700,d=.4)),('rock',.06,-3,D(p=.8,pan=-.4)),('rock',.1,-7,D(p=.65,pan=.5)),('rubble',.2,-11,D(p=.8,pan=-.6)),('rubble',.34,-14,D(p=.95,pan=.6)),('shard',.12,-17,D(p=.8))],3,room=1.5,wet=.2,lv=-13,len=2.3,hit=1),
'ginka-aura':S([('beast',.0,-3,D(p=.62,d=1.6)),('growl',.08,-5,D(p=.7,d=1.5)),('flame',0,-7,D(d=1.8,x=.35,p=.75)),('whs',.55,-6,D(pk=1,pan=-.6,to=.6)),('rumb',.05,-6,D(x=.2)),('mdrum',.5,-6,D(p=.6,d=.8))],2,room=1.3,wet=.2,lv=-18,len=2.1),
# effects that had no sound at all until 25 December: Aoi's hit, Toma's ink, Jin's rain cuts, Homura's dragon
'aoi-spark':S([*blow(0,-1),('hammer',.002,-9,D(p=1.15,hp=1400,d=.4,pan=.25)),('fire',.0,-9,D(p=1.2,d=.4,pan=-.25)),('subl',0,-10,D(d=.4))],5,room=.5,wet=.15,lv=-15.5,len=.75,hit=1),
'aoi-eyes':S([('draw',0,0,D(hp=1000,d=.4)),('fire',.02,-9,D(p=.9,d=.6)),('hvs',0,-9,D(i=1))],1,room=.8,lv=-20,len=.9),
'toma-map':S([('flip',0,0,D(pan=-.5,to=.4)),('fan',.05,-6,D(d=.4)),('whm',.2,-5,D(pk=1,pan=-.6,to=.6)),('mdrum',.2,-7,D(d=.4))],1,room=.5,lv=-20,len=.9),
'toma-line':S([('whf',.08,0,D(pk=1,pan=-.8,to=.8)),('swh',.06,-3,D(pk=1,pan=-.6,to=.7)),('slice',.1,-4,D(pk=1,hp=900,pan=.4)),('crack',.1,-12,D(p=1.5,hp=1500,d=.12))],3,room=.5,lv=-18,len=.6),
'toma-x':S([('swh',.05,-2,D(pk=1,pan=-.7,to=.6)),*cut(.06,-1),('swh',.2,-2,D(pk=1,pan=.7,to=-.6)),*cut(.22,0),*blow(.22,-1),('crack',.23,-6,D(p=1.4,hp=900,d=.3))],3,room=.7,lv=-15,len=1.1,hit=1),
'toma-slam':S([('stomp',0,-2,D(p=.8)),*blow(0),('crack',0,-3,D(p=1.2,d=.4)),('thunder',.03,-9,D(s=.7,d=.9)),('rock',.02,-7,D(p=.8,pan=.4)),('subl',0,-6),('rubble',.15,-14,D(pan=-.5))],2,room=1.1,lv=-14,len=1.6,hit=1),
'jin-cut':S([('draw',0,-7,D(d=.25)),('swh',.05,-3,D(pk=1,pan=-.8,to=.8)),*cut(.06,0),('sheet',.06,-9,D(p=1.2,hp=1500,d=.5)),('water',.09,-9,D(p=1.2,d=.4,pan=.4)),*blow(.06,-3)],4,room=1,wet=.2,lv=-15,len=1.2,hit=1),
'jin-rain':S([('water',0,-3,D(p=1.2,d=.6,pan=-.5)),('water',.06,-5,D(p=1.4,d=.6,pan=.5)),('whm',.15,-3,D(pk=1,pan=.6,to=-.6)),('thud',0,-8)],3,room=.7,lv=-19,len=1),
'kael-dragon':S([('growl',0,0,D(p=.55,d=2)),('roar',.05,-1,D(p=.6,d=2)),('beast',.1,-6,D(p=.5,d=2)),('flame',0,-6,D(d=2.4,x=.2,p=.8)),('fire',.05,-4,D(p=.6)),('rumb',0,-7),('whs',.6,-6,D(pk=1,pan=-.7,to=.7))],1,room=1.7,wet=.24,lv=-14.5,len=2.6),
# moments of the new combat. A clash: two beams meet, push for up to 3.4 seconds, one side wins
'clash-start':S([('revs',.2,-7,D(pk=1)),('boomh',.22,0),('cannon',.22,-3,D(d=.8,pan=-.4)),('crack',.225,-3,D(d=.5,pan=.4)),('rods',.22,-10,D(d=1)),('fire',.24,-6,D(p=.7)),('subL',.22,-5,D(d=1.2))],1,room=1.4,wet=.2,lv=-14,len=1.8,hit=1),
'clash-strain':S([('flame',0,-1,D(p=1.35,d=9,pan=-.55)),('flame',.05,-1,D(p=1.1,d=9,pan=.55)),('rumL',0,-2),('rumL',1.1,-2),('rumL',2.2,-2),('elec',.1,-11,D(d=1.2,hp=600,pan=-.5)),('elec',1.4,-11,D(d=1.2,hp=600,pan=.5)),('elec',2.6,-11,D(d=1.2,hp=600,pan=-.2))],1,lv=-19,len=9,loop=1),
'clash-win':S([('revs',.24,-5,D(pk=1)),('slamb',.26,0),('boomh',.26,-1),('cannon',.27,-3,D(d=1.2)),('whs',.42,-4,D(pk=1,pan=-.8,to=.9)),('fire',.28,-4,D(p=.65)),('subL',.26,-3),('rubble',.5,-13,D(pan=.5)),('mdrum',.26,-3,D(p=.7))],1,room=1.7,wet=.22,lv=-12.5,len=2.5,hit=1),
'clash-lose':S([('sheet',0,-4,D(p=.6)),('crack',0,-2,D(d=.5)),('stomp',.05,-2,D(p=.7)),('whs',.3,-5,D(pk=1,pan=.9,to=-.8,p=.85)),('subL',.05,-3),('drum',.05,-4,D(p=.8)),('rubble',.4,-13,D(pan=-.5))],1,room=1.6,wet=.24,lv=-14,len=2.2,hit=1),
'ask':S([('snapf',0,-4),('lits',0,0),('sws',.05,-9,D(pk=1))],1,lv=-25,len=.3),
'launch':S([*blow(.0,-1),('whm',.12,-1,D(pk=1,p=1.1)),('cswish',.16,-6,D(pk=1,p=1.2,pan=-.4,to=.4)),('stone',.05,-11,D(p=1.1)),('subl',0,-8,D(d=.4))],3,room=.7,lv=-15,len=1,hit=1),
'slam-down':S([('whf',.05,-6,D(pk=1)),('stomp',.06,-1,D(p=.75)),('slamb',.06,-3,D(d=1)),('punch',.06,-2),('rock',.07,-6,D(p=.8,pan=.4)),('subl',.06,-4),('rubble',.18,-13,D(pan=-.5))],3,room=1,lv=-13.5,len=1.6,hit=1),
'expected':S([('plate',0,-2,D(p=.75,lp=3500)),('thud',0,0),('hvs',0,-3,D(i=2)),('chain',.05,-15,D(d=.3))],3,room=.35,lv=-17,len=.5,hit=1),
})
# these go through stereo.py. The menus stay as Rafael picked them
MONO=re.compile(r'^(ui-|warn-|heart-|orb$|star-note|claim|buy|level|rank-up|forge|melt|unlock|drink|set-out|glint|temple-bell|hush|rise$|fall$|win$|lose$|seal-|reveal-|summon-portal|thunder-far|perfect$)')
import stereo,fight,rings;stereo.bind(sys.modules[__name__])
# the fights have a set of their own, in fight.py. Older recipes of the same name above are not used any more
G.update(fight.groups(L));_new=fight.build(S);RECIPE.update(_new)
FIGHT={k for k in RECIPE if k in _new or not MONO.match(k)}
# The sounds are spread over several files: a page with hundreds of data: addresses in one file can't be opened by people outside the owner's organization
PARTS=8;LIMIT=9
# MP3, never M4A: the public page is reviewed file by file, and M4A can't be reviewed, which locks everyone else out
def pack(N):
  k=sorted(N,key=lambda q:-sum(map(len,N[q]['l'])));P=[{} for _ in range(PARTS)]
  for q in k:min(P,key=lambda d:sum(len(x)for v in d.values()for x in v['l']))[q]=N[q]
  t=0
  for i,d in enumerate(P):
    f=O+f'sfx-{i+1}.js';open(f,'w').write('ART.x='+json.dumps(d));t+=os.path.getsize(f)
  return t
if __name__=='__main__':
  os.makedirs(A,exist_ok=True);todo=[(k,i) for k in RECIPE if not ONLY or k in ONLY for i in range(RECIPE[k]['n'])]
  def one(q):
    k,i=q;st=k in FIGHT;x=stereo.make(k,i) if st else make(k,i);b=x.tobytes();o=A+f'{k}-{i+1}.ogg';I=['-f','f32le','-ar',str(SR),'-ac','2' if st else '1','-i','-']
    subprocess.run(['ffmpeg','-v','error','-y',*I,'-c:a','libvorbis','-q:a','4',o],input=b,check=True)
    with tempfile.NamedTemporaryFile(suffix='.mp3') as t:
      subprocess.run(['ffmpeg','-v','error','-y',*I,'-c:a','libmp3lame','-b:a','112k' if st else '64k',t.name],input=b,check=True);d=open(t.name,'rb').read()
    return k,i,'data:audio/mpeg;base64,'+base64.b64encode(d).decode(),len(x)/SR,stereo.loud(x) if st else loud(x),20*np.log10(np.abs(x).max()),rings.ring(x)
  N={}
  with ThreadPoolExecutor(4) as ex:
    for k,i,u,d,l,p,g in ex.map(one,todo):N.setdefault(k,dict(l=[],cd=40 if RECIPE[k]['n']>3 else 60,big=int(RECIPE[k].get('lv',-15)>=-14),**({'cut':1} if RECIPE[k].get('cut') else {})))['l'].append(u);print(f'{k}-{i+1} {d:.2f}s {l:.1f} dB peak {p:.1f} ring {g:.0f}'+('  RINGS' if k in FIGHT and g>LIMIT else ''))
  if not ONLY:
    print(len(N),'sounds',len(todo),'versions',pack(N)//1024,'KB')
    src=''.join(f'- `{f}`\n' for f in sorted(USED));open(A+'SOURCES.md','w').write('# Where the sounds come from\n\nEvery sound effect is built by `tools/sounds/real.py` from these recordings. All of them are CC0 (public domain): free to use, change and sell, no credit needed. They were taken from github.com/Robj1925/free-sfx-library, which keeps each licence text in `licenses/`. Thanks to Kenney (kenney.nl), rubberduck (OpenGameArt), Ben Burnes, Wyzowl, Soundza, NazdyNate and garsipal.\n\n'+src)
