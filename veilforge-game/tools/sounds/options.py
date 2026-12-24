"""Three versions of each sound the owner sent back on 24 December 2026, for him to choose from.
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
P={
'ui-tap':['Steel tick','Glass tick','Soft modern click',
 S([('mbtn',0,0,D(hp=500,d=.12)),('ml',0,-9,D(hp=1500,d=.1))],1,lv=-27,drive=1,len=.16),S([('gtouch',0,0,D(hp=700)),('gl',0,-6,D(hp=1500,d=.12,p=1.2))],1,lv=-28,drive=1,len=.22),S([('tapc',0,0),('hover',0,-5),('snapc',0,-6)],1,lv=-28,drive=1)],
'ui-open':['Sheath slides, steel click','Glass slides, bright tap','Quick air and a soft pop',
 S([('draw',.0,-3,D(hp=900,d=.22)),('latchl',.16,0,D(hp=300)),('lit',.16,-7)],1,lv=-25,drive=1,len=.42),S([('gslide',0,-3,D(hp=600,d=.25)),('gl',.16,0,D(hp=900,d=.3))],1,lv=-26,drive=1,len=.5,room=.4),S([('sws',.1,-1,D(pk=1)),('kopen',.03,-3,D(i=0)),('lits',.12,-6)],1,lv=-26,drive=1,len=.4)],
'ui-back':['Steel click, lower','Glass tap, lower','Air pulls away',
 S([('latchl',0,0,D(p=.8,hp=250)),('ml',0,-10,D(p=.8,d=.12,hp=900))],1,lv=-27,drive=1,len=.22),S([('gtouch',0,0,D(p=.75,hp=500)),('gl',0,-6,D(p=.75,hp=900,d=.15))],1,lv=-28,drive=1,len=.25),S([('sws',.06,0,D(pk=1,p=1.15,rv=1)),('kclose',.02,-4,D(i=0))],1,lv=-27,drive=1,len=.3)],
'ui-toggle':['Heavy switch','Two glass taps','Clean snap',
 S([('swit',0,0,D(hp=300)),('mbtn',0,-5,D(hp=900,d=.1))],1,lv=-25,drive=1,len=.25),S([('gl',0,-4,D(hp=1200,d=.09)),('gl',.07,0,D(hp=1200,d=.2,p=1.25))],1,lv=-27,drive=1,len=.3),S([('ton',0,0),('snapc',0,-4)],1,lv=-26,drive=1)],
'ui-step':['Boot on stone','Crystal step','Soft low pulse',
 S([('conc',0,0,D(hp=150)),('istone',0,-9,D(hp=900,d=.15))],1,lv=-24,drive=1,len=.3),S([('lits',0,-2),('gl',0,-3,D(hp=1500,d=.25,p=.9))],1,lv=-26,drive=1,len=.35,room=.4),S([('lits',0,0),('tick',0,-6)],1,lv=-25,drive=1,len=.25)],
'buy':['Coins slammed on steel','Coins and glass','Heavy coin, deep thump',
 S([('coin',0,0,D(d=.4)),('plm',.2,-3,D(d=.3)),('stack',.2,-3),('hard',.2,-5)],1,lv=-19,len=.75,room=.3,hit=1),S([('coin',0,-2,D(d=.35)),('gm',.2,-2,D(hp=700,d=.4)),('stack',.2,-3)],1,lv=-21,len=.8,room=.5),S([('drop',0,0,D(d=.35)),('sub808',.12,-1,D(d=.4)),('firm',.12,-2),('pour',.12,-8,D(d=.4))],1,lv=-19,len=.75,hit=1)],
'level':['Blade up, drum down','Crystal cracks open','Air rush, deep hit',
 S([('arrow',.16,-4,D(pk=1)),('drumb',.18,0,D(d=.6)),('hammer',.18,-8,D(p=1.1,hp=900,d=.5)),('hard',.18,-3)],1,lv=-17,len=.95,room=.6,hit=1),S([('rev',.2,-7,D(pk=1)),('gh',.22,0,D(hp=500)),('gm',.22,-4,D(p=1.2,hp=900)),('hard',.22,-4)],1,lv=-18,len=1,room=.8,hit=1),S([('whf',.16,-3,D(pk=1)),('boomm',.18,0,D(d=.6)),('swh',.2,-6,D(pk=1)),('snapf',.18,-6)],1,lv=-17,len=.9,room=.5,hit=1)],
'rank-up':['Two drums, then steel','Crystal shatters into light','Pulled in, then a huge drop',
 S([('drumb',0,-5,D(d=.3)),('drumb',.22,-3,D(d=.3)),('rev',.46,-7,D(pk=1)),('drum',.48,0,D(d=1.4)),('hammer',.48,-6,D(p=.75,d=1)),('boomh',.48,-3),('metbig',.48,-12)],1,lv=-15,len=2,room=1.2,hit=1),S([('revl',.5,-5,D(pk=1)),('gh',.52,0,D(p=.8)),('shard',.6,-6,D(hp=900)),('boomh',.52,-2),('cymshort',.52,-13)],1,lv=-16,len=1.9,room=1.4,hit=1),S([('rvi',.55,-5,D(pk=1)),('bdrop',.57,0),('subm',.57,-3,D(d=1)),('crack',.57,-6,D(d=.4))],1,lv=-15,len=1.9,room=1,hit=1)],
'melt':['Hammered to scrap in the fire','Shatters into pieces','Burned away in one blast',
 S([('hammer',0,-2,D(p=.8,d=.4)),('plate',0,-2),('fire',.1,-1,D(d=.8)),('chain',.2,-8,D(d=.4))],1,lv=-17,len=1.1,room=.4,hit=1),S([('gh',0,0),('sheet',0,-4,D(p=1.1,d=.4)),('shard',.08,-5),('pour',.3,-6,D(d=.5))],1,lv=-18,len=1.1,room=.4,hit=1),S([('thr',0,-5,D(d=.6)),('fire',0,0,D(p=.8,i=1)),('boomm',.02,-4),('pour',.35,-6,D(d=.5))],1,lv=-17,len=1.1,hit=1)],
'unlock':['Chain falls, iron gate slams','Seal of glass breaks','Lock snaps, deep hit',
 S([('chain',0,-3,D(d=.4)),('lock',.12,-2),('door',.38,0,D(d=1)),('mh',.38,-6)],1,lv=-16,len=1.5,room=1,hit=1),S([('lockl',0,-4),('gh',.25,0),('shard',.32,-7),('drumb',.25,-3,D(d=.8))],1,lv=-17,len=1.4,room=.9,hit=1),S([('lock',0,-1),('snapf',.26,-4),('boomh',.28,0,D(d=.9)),('rel',.3,-9,D(d=.6))],1,lv=-16,len=1.4,room=.6,hit=1)],
'drink':['Heartbeat and a blade of air','Glass bottle, a deep breath of air','Power surges up, thump',
 S([('drumb',0,-2,D(d=.2,p=.9)),('drumb',.17,-3,D(d=.4,p=.85)),('whf',.42,0,D(pk=1)),('hard',.42,-4)],1,lv=-19,len=.9,room=.4,hit=1),S([('gtouch',0,-2),('gm',0,-3,D(hp=700,d=.2)),('air',.3,-4,D(pk=1)),('lit',.32,-3)],1,lv=-21,len=.8,room=.4),S([('rise1',.45,-4,D(pk=1,d=.9)),('firm',.47,0),('sub808',.47,-3,D(d=.4))],1,lv=-19,len=.95,hit=1)],
'ui-place':['Armour locks in','Glass piece set down','Swish and thump',
 S([('plm',0,0,D(d=.25)),('latchh',.03,-4),('hard',0,-4)],1,lv=-20,len=.45,room=.25,hit=1),S([('gm',0,0,D(hp=500,d=.3)),('lit',0,-1)],1,lv=-23,len=.45,room=.3),S([('swm',.07,-3,D(pk=1)),('firm',.08,0),('snapf',.08,-7)],1,lv=-20,len=.4,hit=1)],
'ui-choose':['Seal pressed: one low drum','One clear glass strike','Low pulse with a breath of air',
 S([('drumb',0,0,D(d=.7)),('istone',0,-7,D(d=.2)),('ml',0,-14,D(hp=1500))],1,lv=-20,len=.9,room=.7),S([('gh',0,0,D(p=.8,hp=300,d=.6)),('lit',0,-4)],1,lv=-22,len=.9,room=.9),S([('heart',0,0),('sub808',0,-5,D(d=.4)),('sws',.12,-7,D(pk=1))],1,lv=-20,len=.7)],
'card-throw':['Thrown like a blade','Cracks like glass','Snaps down, deep hit',
 S([('swh',.08,-3,D(pk=1)),('slice',.09,-2,D(pk=1,hp=900)),('hard',.1,0),('ring',.1,-12,D(d=.25,hp=1500))],1,lv=-17,len=.5,room=.3,hit=1),S([('swm',.07,-4,D(pk=1)),('gm',.09,0,D(hp=500)),('hard',.09,-2)],1,lv=-18,len=.5,room=.4,hit=1),S([('whf',.08,-2,D(pk=1)),('ftouch',.1,-6),('boomm',.1,0,D(d=.4)),('snapf',.1,-4)],1,lv=-17,len=.5,hit=1)],
'ui-card':['Knife edge lifts','Glass flick','Clean snap',
 S([('tap',0,-3,D(d=.15,hp=900)),('slice',.03,0,D(pk=1,hp=900,d=.2)),('lit',0,-6)],1,lv=-23,len=.25,drive=1),S([('gl',0,0,D(hp=900,d=.2)),('ftouch',0,-3)],1,lv=-25,len=.28,drive=1),S([('snapf',0,0),('sws',.06,-3,D(pk=1)),('lits',0,-5)],1,lv=-24,len=.28,drive=1)],
'seal-beat-a':['One deep drum, far away','Deep hit, a crack in glass','A real heartbeat',
 S([('drum',0,0,D(d=.8,p=.85)),('drumb',.17,-3,D(d=.5))],1,lv=-19,len=1.1,room=1.4),S([('heart',0,0),('drumb',0,-3,D(d=.5)),('gl',.03,-8,D(hp=1500,p=.8))],1,lv=-19,len=1,room=1),S([('punch',0,0,D(p=.6,lp=600)),('sub808',0,-3,D(d=.25)),('punch',.2,-4,D(p=.52,lp=450)),('sub808',.2,-7,D(d=.3))],1,lv=-19,len=.8,room=.4)],
'seal-beat-b':['Two drums, stone gives','Harder, glass splits','Heartbeat, faster and louder',
 S([('drum',0,0,D(d=1)),('drumb',.17,-2,D(d=.6)),('rock',.03,-9,D(d=.6)),('rise1',.8,-13,D(pk=1))],1,lv=-17,len=1.15,room=1.4),S([('drumb',0,0,D(d=.7)),('hard',0,-3),('gm',.02,-4,D(p=.85)),('shard',.1,-13)],1,lv=-17,len=1.1,room=1.1),S([('punch',0,0,D(p=.65,lp=900)),('sub808',0,-2,D(d=.25)),('hard',0,-6),('punch',.17,-2,D(p=.6,lp=700)),('sub808',.17,-4,D(d=.35)),('rev',.75,-12,D(pk=1))],1,lv=-17,len=1,room=.5)],
'seal-shatter':['The seal you kept, twice the size','A whole window comes down','Silence is torn, then bass',
 S([('glass',0,-1),('shard',.06,-6),('hard',0,0),('boomh',0,-1),('drum',0,-3),('mh',0,-9)],1,lv=-13,len=2.1,room=1.3,hit=1),S([('gh',0,-1,D(p=.8)),('glass',.02,0,D(p=.8)),('glass',.12,-5),('shard',.2,-3),('shard',.45,-7,D(p=.85)),('boomh',0,-3)],1,lv=-13.5,len=2.2,room=1.2,hit=1),S([('gun',0,-2,D(d=1)),('bdrop',0,0),('crack',0,-1,D(d=.5)),('glass',.03,-6),('rubble',.2,-13)],1,lv=-13,len=2.2,room=1,hit=1)],
'reveal-blaze':['Card slams, blade rings','Glass card strikes','Air rush, clean hit',
 S([('swh',.08,-4,D(pk=1)),('drumb',.1,0,D(d=.6)),('hard',.1,-2),('ring',.1,-8,D(d=.6,hp=1000))],1,lv=-18,len=1,room=.8,hit=1),S([('swm',.08,-4,D(pk=1)),('gh',.1,0,D(hp=400)),('hard',.1,-2),('drumb',.1,-6,D(d=.5))],1,lv=-18,len=1,room=.8,hit=1),S([('whf',.1,-2,D(pk=1)),('boomm',.12,0),('snapf',.12,-5)],1,lv=-18,len=.95,room=.5,hit=1)],
'reveal-nova':['Drum, steel, a crash','Glass bursts over a drum','Pulled in, deep blast',
 S([('rev',.28,-6,D(pk=1)),('drum',.3,0,D(d=1.6)),('boomh',.3,-3),('hammer',.3,-9,D(p=.7,d=1)),('cym',.3,-12,D(d=1.6))],1,lv=-16,len=2.1,room=1.3,hit=1),S([('drum',0,0,D(d=1.4)),('gh',0,-3,D(p=.8)),('glass',.02,-6),('shard',.12,-9),('boomh',0,-4)],1,lv=-16,len=2,room=1.3,hit=1),S([('rvi',.35,-5,D(pk=1)),('bdrop',.37,0),('slamb',.37,-3),('gun',.37,-7,D(d=1))],1,lv=-16,len=2.1,room=1,hit=1)],
'ginka-rip':['Two huge claw swipes, one slam','Steel ripped open','Claws, a roar, thunder',
 S([('swh',.05,-3,D(pk=1)),('slice',.06,0,D(pk=1)),('slice',.1,-2,D(pk=1,p=1.2)),('slice',.14,-3,D(pk=1,p=1.1)),('whm',.3,-3,D(pk=1)),('slice',.32,1,D(pk=1,p=.9)),('slice',.36,-1,D(pk=1,p=1.1)),('slice',.4,-2,D(pk=1)),('boomh',.34,0),('hard',.34,0),('crack',.34,-5,D(d=.4))],1,lv=-13,len=1.5,room=.8,hit=1),S([('serr',.06,0,D(pk=1,p=.8,hp=500)),('sheet',.06,-2,D(p=.8,d=.6)),('plate',.06,-3),('serr',.3,0,D(pk=1,p=.95,hp=600,i=2)),('sheet',.3,-1,D(p=.65)),('slamb',.32,-2),('hard',.32,0)],1,lv=-13,len=1.6,room=.7,hit=1),S([('roar',0,-3,D(p=.95,d=.9)),('slice',.1,0,D(pk=1)),('slice',.15,-2,D(pk=1,p=1.2)),('slice',.2,-2,D(pk=1,p=1.05)),('boomh',.22,-1),('thunder',.24,-5,D(s=.7,d=1.2)),('hard',.22,0)],1,lv=-13,len=1.7,room=.9,hit=1)],
'charge-full':['Drum and a blade flash','Crystal locks, hard hit','Everything pulls in, bass hit',
 S([('rev',.2,-6,D(pk=1)),('drum',.22,0,D(d=.8)),('hammer',.22,-5,D(p=1,d=.6,hp=700)),('hard',.22,-1)],1,lv=-16,len=1.2,room=.7,hit=1),S([('rev',.16,-6,D(pk=1)),('gh',.18,0),('mh',.18,-4),('drumb',.18,-1,D(d=.6)),('hard',.18,-2)],1,lv=-16,len=1.1,room=.7,hit=1),S([('rvi',.3,-3,D(pk=1)),('subm',.32,0,D(d=.7)),('boomh',.32,-1,D(d=.7)),('snapf',.32,-5),('swh',.34,-5,D(pk=1))],1,lv=-16,len=1.2,room=.4,hit=1)],
'awaken':['Drums build, then the big blow','Crystal cocoon bursts','A roar of fire',
 S([('drumb',0,-7,D(d=.25)),('drumb',.22,-5,D(d=.25)),('drumb',.4,-3,D(d=.25)),('rev',.6,-6,D(pk=1)),('boomh',.62,0),('slamb',.62,-3),('drum',.62,-2),('metb',.62,-12)],1,lv=-14,len=2.6,room=1.4,hit=1),S([('gm',0,-9),('gm',.25,-6,D(p=.9)),('revl',.6,-6,D(pk=1)),('glass',.62,0,D(p=.8)),('gh',.62,-1),('shard',.75,-6),('boomh',.62,0)],1,lv=-14,len=2.5,room=1.4,hit=1),S([('rvi',.5,-5,D(pk=1)),('fire',.52,0,D(p=.65,i=2)),('thr',.52,-7,D(d=1.2)),('boomh',.52,0),('roar',.55,-8,D(p=.7,d=1.2)),('flame',.6,-9,D(d=1.4))],1,lv=-14,len=2.6,room=1.1,hit=1)],
'tide-hit':['A wave slams down','A sharp slap of water','Deep plunge',
 S([('bspl',0,0,D(p=.6,i=0)),('bspl',.03,-2,D(p=.75,i=4)),('boomm',0,-5,D(d=.6)),('flow',.1,-10,D(d=.8,x=.05))],1,lv=-15,len=1.3,room=.5),S([('bspl',0,0,D(i=2)),('spl2',0,-3,D(i=0)),('crack',0,-9,D(d=.12,hp=1200)),('bspl',.12,-6,D(p=1.25,i=6))],1,lv=-15,len=.8,room=.2),S([('spl2',0,0,D(p=.65,i=1)),('heart',0,-2),('sub808',0,-5,D(d=.4)),('bubble',.2,-8,D(p=.6)),('bspl',.02,-4,D(p=.55,i=7))],1,lv=-15,len=1.2,room=.6)],
'nature-hit':['Roots burst out of the ground','A vine whips and cracks','A storm of leaves, a hard knock',
 S([('rock',0,0,D(d=.6)),('woodb',.02,-1,D(p=.8)),('boomm',0,-4,D(d=.5)),('creak',.1,-6,D(d=.5)),('stone',.15,-8,D(d=.5))],1,lv=-15,len=1.1,room=.4),S([('whip',.09,0,D(pk=1)),('crack',.1,-3,D(d=.15,hp=900,p=1.4)),('woodb',.1,-2,D(d=.4,p=1.1)),('grass',.14,-6)],1,lv=-15,len=.75,room=.3),S([('swh',.08,-3,D(pk=1)),('grass',0,-3,D(p=.7)),('grass',.08,-2),('leaf',.05,-5,D(d=.6)),('plank',.1,0),('hard',.1,-4),('grass',.25,-7,D(p=1.2))],1,lv=-16,len=.95,room=.3)],
'fire-hit':['A fireball explodes','It catches, then roars','A quick burst of flame',
 S([('cannon',0,-3,D(d=.6)),('fire',0,0,D(p=.7,i=2)),('boomh',0,-3,D(d=.7)),('flame',.1,-10,D(d=.8,x=.05))],1,lv=-14,len=1.3,room=.5),S([('whf',.12,-6,D(pk=1)),('fire',.08,0,D(i=1)),('thr',.1,-6,D(d=.8,x=.03)),('flame',.1,-7,D(d=1,x=.05))],1,lv=-15,len=1.2),S([('fire',0,0,D(p=1.05,i=3,d=.5)),('crunch',0,-6,D(d=.3)),('swh',.05,-5,D(pk=1)),('hard',0,-6)],1,lv=-15,len=.65,room=.2)],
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
