"""Three versions of each sound the owner sent back, for him to choose from. His first picks (24 December 2026) are in real.py already.
Run: python3 tools/sounds/options.py <clone of github.com/Robj1925/free-sfx-library> <out.json>
Out: {"s": {"<sound>~a|b|c": sound}, "t": the names on the page}. Move the version he picks (and its groups) to real.py under the plain name, give it more versions, and run real.py."""
import sys,os,json,base64,subprocess,tempfile,numpy as np
from concurrent.futures import ThreadPoolExecutor
T=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,T);LIB,OUT=sys.argv[1:3];sys.argv=[T+'/real.py',LIB]
import real as Q
from real import S,body,cut,big,tone,make,loud,SR
L=Q.L;I=L+'kenney_impactsounds/Audio/'
Q.G.update(mbtn=L+'metal_interactions/metal_button_press*',latchl='sfx-kit/mechanical/mechanical-latch-light*',switl='sfx-kit/mechanical/mechanical-switch-light*',lockl='sfx-kit/mechanical/mechanical-lock-light*',ratch='sfx-kit/mechanical/mechanical-ratchet-heavy*',
 gtouch='sfx-kit/foley/foley-glass-touch*',gslide='sfx-kit/foley/foley-glass-slide*',gl=I+'impactGlass_light_*',gm=I+'impactGlass_medium_*',gh=I+'impactGlass_heavy_*',ml=I+'impactMetal_light_*',mh=I+'impactMetal_heavy_*',pll=I+'impactPlate_light_*',plm=I+'impactPlate_medium_*',mine=I+'impactMining_*',bellh=I+'impactBell_heavy_*',tin=I+'impactTin_medium_*',conc=I+'footstep_concrete_*',plank=I+'impactPlank_medium_*',
 tapc='sfx-kit/interface/click-tap-soft*',snapc='sfx-kit/interface/click-snap-soft*',snapf='sfx-kit/interface/click-snap-firm*',ton='sfx-kit/interface/click-toggle-on-medium*',hover='sfx-kit/interface/click-hover-soft*',kopen=L+'kenney_interfacesounds/Audio/open_00*',kclose=L+'kenney_interfacesounds/Audio/close_00*',tick=L+'kenney_interfacesounds/Audio/tick_00*',ksel=L+'kenney_interfacesounds/Audio/select_00[1-4]*',
 lit='sfx-kit/impacts/impact-light-firm*',lits='sfx-kit/impacts/impact-light-soft*',deeps='sfx-kit/impacts/impact-deep-firm*',sub808='sfx-kit/booms-and-bass/bass-808-short*',subm='sfx-kit/booms-and-bass/bass-808-medium*',boomm='sfx-kit/booms-and-bass/boom-hit-medium*',bdrop='sfx-kit/booms-and-bass/boom-drop-strong*',swh='sfx-kit/swishes-and-zips/swish-hard*',sws='sfx-kit/swishes-and-zips/swish-soft*',swm='sfx-kit/swishes-and-zips/swish-medium*',
 bright='sfx-kit/shimmers/shimmer-medium-bright*',ftouch='sfx-kit/foley/foley-card-touch*',stone=L+'80-CC0-RPG-SFX/stones_0*',istone=L+'80-CC0-RPG-SFX/item_stone_0*',bspl=L+'40-cc0-water-splash-slime-sfx/splash_*',spl2=L+'100-CC0-SFX/splash_*',ff=L+'sci-fi-sounds/Audio/forceField_00*',door='sfx-kit/cinematic-hits/cinematic-slam-big*',metbig='sfx-kit/cinematic-hits/cinematic-metal-big*',heart='sfx-kit/impacts/impact-deep-soft*',thr=L+'sci-fi-sounds/Audio/thrusterFire_00*',wfall=L+'100-CC0-wood-metal-SFX/wood_falling_0*',whip='soundkit/sfx/light-rope-whoosh*',rel='soundkit/sfx/compressed-air-whoosh*',keys=L+'100-CC0-wood-metal-SFX/keys_0*',rvi='soundkit/sfx/reverse-impact-riser*',tele='soundkit/sfx/fast-metal-whoosh*',gun='soundkit/sfx/explosive-impact-whoosh*')
D=dict
# A: steel, stone and drum, like the sounds he kept. B: real glass and crystal. C: clean and modern, air and deep bass. No tunes, no sparkle beds
G2=dict(regis='sfx-kit/money/money-register*',till='soundkit/sfx/cash-register-closing*',key=L+'100-CC0-SFX/key_open_0*',lopen=L+'100-cc0-sfx-2/sfx100v2_lock_open_01*',mopen=L+'100-CC0-wood-metal-SFX/metal_open_01*',box='sfx-kit/everyday-props/props-box-open*',ratl='sfx-kit/mechanical/mechanical-ratchet-light*',shut='sfx-kit/mechanical/mechanical-shutter-heavy*',slidh='sfx-kit/mechanical/mechanical-slider-heavy*',note1='sfx-kit/money/money-notes*',thb='sfx-kit/cinematic-hits/cinematic-thunder-big*',flame2=L+'80-CC0-RPG-SFX/spell_fire_0[57]*',rovr='soundkit/sfx/low-reversed-crash*');Q.G.update(G2)
# second round, 24 December: the seven where none of the first three fitted
P={
'buy':['Shop till closes','Contract sealed: stamp and thump','Purse of coins, hammer tap',
 S([('regis',0,0),('firm',.02,-7)],1,lv=-20,len=.9,room=.2),S([('snapf',0,-6),('sws',.1,-5,D(pk=1)),('firm',.14,0),('mbtn',.14,-5,D(hp=500)),('drumb',.14,-5,D(d=.4))],1,lv=-19,len=.6,room=.3,hit=1),S([('coin',0,-1,D(d=.4,lp=8000)),('leather',0,-7,D(d=.2)),('hammer',.3,-3,D(p=.9,d=.4)),('punch',.3,-4)],1,lv=-19,len=.85,room=.4,hit=1)],
'level':['Three steel strikes, each higher','Three drums, each harder','Power rushes up, sharp ring',
 S([('hammer',0,-6,D(p=.8,d=.2)),('hammer',.13,-4,D(p=.95,d=.2)),('hammer',.26,0,D(p=1.2,d=.7)),('hard',.26,-3),('punch',.26,-4)],1,lv=-17,len=1,room=.5,hit=1),S([('drumb',0,-8,D(p=.85,d=.18)),('drumb',.13,-5,D(p=.95,d=.18)),('drumb',.26,0,D(p=1.1,d=.7)),('hard',.26,-3),('crack',.26,-10,D(d=.3))],1,lv=-17,len=.95,room=.6,hit=1),S([('rise1',.5,-3,D(pk=1,d=.95)),('hammer',.52,-3,D(p=1.25,hp=800,d=.5)),('hard',.52,0),('snapf',.52,-6)],1,lv=-17,len=1.2,room=.5,hit=1)],
'unlock':['Key turns, heavy lock opens','Stone gate grinds open','Sword drawn, one drum',
 S([('key',0,-2),('lopen',.28,0,D(p=.85)),('latchh',.42,-3),('drumb',.42,-6,D(d=.6))],1,lv=-18,len=1.2,room=.5),S([('hard',0,-6),('slidh',.02,-2,D(p=.55)),('rubble',.05,-4,D(p=.6,d=.7)),('door',.6,0,D(d=.9))],1,lv=-16,len=1.6,room=.8,hit=1),S([('draw',0,0),('ring',.2,-9,D(hp=1500,d=.4)),('drum',.3,0,D(d=1)),('hard',.3,-4)],1,lv=-17,len=1.4,room=.8,hit=1)],
'drink':['Fast surge, clean snap','A gauge clicks full and locks','Short charge into a low drum',
 S([('whf',.12,0,D(pk=1)),('swh',.18,-4,D(pk=1)),('snapf',.2,-2),('lit',.2,-2)],1,lv=-20,len=.5,hit=1),S([('ratl',0,-4,D(d=.35)),('latchh',.36,0),('firm',.36,-3)],1,lv=-20,len=.65,room=.2,hit=1),S([('rise1',.55,-2,D(pk=1,d=.95)),('drumb',.57,0,D(d=.7)),('hard',.57,-5)],1,lv=-18,len=1.2,room=.6,hit=1)],
'reveal-blaze':['Your SSR sound, smaller','Quick card flip, then one drum','Snap, then steel rings out',
 S([('rvi',.22,-5,D(pk=1,d=2)),('boomm',.24,0),('hard',.24,-3)],1,lv=-18,len=1.2,room=.6,hit=1),S([('swishs',.05,-5,D(pk=1)),('card',.06,0),('drumb',.2,0,D(d=.8)),('hard',.2,-5)],1,lv=-18,len=1.1,room=.8,hit=1),S([('swh',.07,-4,D(pk=1)),('snapf',.09,0),('hammer',.09,-3,D(p=.85,d=.9)),('punch',.09,-3)],1,lv=-18,len=1.1,room=.6,hit=1)],
'charge-full':['Two fast drums, thunder cracks','Steel locks shut, blade rings','A breath in, one huge drum',
 S([('drumb',0,-5,D(d=.14)),('drumb',.12,-3,D(d=.14)),('drum',.25,0,D(d=.9)),('thb',.25,-3,D(d=1.1)),('hard',.25,-2)],1,lv=-16,len=1.3,room=.6,hit=1),S([('latchh',0,-3),('plate',.1,0),('lock',.1,-4),('hammer',.12,-3,D(p=1.15,d=.7)),('hard',.1,-2)],1,lv=-16,len=1,room=.5,hit=1),S([('rev',.4,-3,D(pk=1)),('drum',.42,0,D(d=1.2)),('slamb',.42,-4,D(d=1)),('hard',.42,-2)],1,lv=-16,len=1.5,room=.8,hit=1)],
'fire-hit':['A real blaze flares up','Blast first, then it burns','A whip of flame cracks',
 S([('flame',0,-2,D(p=.8,d=1.1,x=.03)),('flame',0,0,D(p=1.1,d=1.1,x=.02,hp=1800)),('whm',.12,-3,D(pk=1,lp=2500)),('thud',0,-6),('flame2',.02,-9,D(p=.8))],1,lv=-15,len=1.2),S([('crack',0,0,D(d=.35)),('punch',0,-2),('crunch',0,-5,D(p=.8,d=.6)),('flame',.1,-5,D(p=1.05,d=1.1,x=.08)),('flame',.08,-1,D(d=1.1,x=.06,hp=1800))],1,lv=-14,len=1.3,room=.2,hit=1),S([('swh',.08,-2,D(pk=1)),('flame',.02,-3,D(p=1.3,d=.5,x=.04)),('flame',.02,-1,D(p=1.2,d=.55,x=.04,hp=2000)),('crack',.1,-3,D(d=.15,hp=700)),('punch',.1,-3)],1,lv=-15,len=.7,hit=1)],
}
R={}
for k,(a,b,c,*r) in P.items():
  for x,q in zip('abc',r):Q.RECIPE[k+'~'+x]=q
def enc(x):
  with tempfile.NamedTemporaryFile(suffix='.m4a') as t:
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','64k','-movflags','+faststart',t.name],input=x.tobytes(),check=True);return 'data:audio/mp4;base64,'+base64.b64encode(open(t.name,'rb').read()).decode()
def meas(x):
  X=np.abs(np.fft.rfft(x))**2;q=np.fft.rfftfreq(len(x),1/SR);E=X.sum();b=lambda a,c:100*X[(q>=a)&(q<c)].sum()/E
  e=np.sqrt(np.convolve(x*x,np.ones(220)/220,'same'));pk=e.argmax();t20=np.argmax(e[pk:]<e.max()*.1)/SR
  return '%.2f pk%.2f t%.2f | %3.0f %3.0f %3.0f %3.0f %3.0f | L%.1f'%(len(x)/SR,pk/SR,t20,b(0,150),b(150,600),b(600,2500),b(2500,6000),b(6000,2e4),loud(x))
if __name__=='__main__':
  def one(n):
    x=make(n,0);return n,enc(x),meas(x)
  with ThreadPoolExecutor(4) as ex:
    for n,u,m in ex.map(one,[k+'~'+x for k in P for x in 'abc']):R[n]=u;print('%-16s'%n,m)
  json.dump({'s':R,'t':{k:v[:3] for k,v in P.items()}},open(OUT,'w'));print(sum(map(len,R.values()))//1024,'KB')
