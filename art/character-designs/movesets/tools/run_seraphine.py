
import build as B, json, sys
from build import *
R=range
cfg=dict(name='Seraphine Shion',element='bloom',role='Warden',pivot_norm=0.5369,
 stagehand={'framing':'art/presentation/framing/framing.json','key':'revamp.seraphine','pivot_norm':[0.5369,0.9801]},
 strips={'idle':('sera-idle',2,4,'magenta',1.0),'walk':('sera-walk',2,4,'magenta',1.0),'hurt':('sera-hurt-ko',3,4,'magenta',1.0),
  'prick':('sera-prick2',2,4,'magenta',1.0),'stop':('sera-fullstop',2,4,'magenta',1.0),'line':('sera-underline',2,4,'magenta',1.0),
  'skill':('sera-skill',3,4,'magenta',1.0),'ultA':('sera-ultA',3,4,'magenta',1.0),'ultB':('sera-ultB',3,4,'magenta',1.0),'vic':('sera-victory',2,4,'magenta',1.0)},
 cutin=('sera-cutin','magenta',0))
GLY=('fx-sera-glyph',2,4); UND=('fx-sera-underline',2,4); PAG=('fx-sera-pages',3,4); PET=('fx-sera-petals',2,4)
A={}
A['idle']=dict(label='Idle: writes notes in the air, adjusts her glasses',kit='-',moves_ref='MOVES.md seraphine Stance and idle',src=[('idle',i) for i in R(8)],fps=8,loop=True,
  fx=[dict(layer='front',strip=GLY,map={1:1,2:2,3:3,4:6,5:7},at=[150,-250],anchor=[0.5,0.5],scale=0.55)],notes='Glyph fades on fx-front 1-5; glasses adjust 5-6.')
A['move']=dict(label='Walk: unhurried scholar glide, book floating',kit='-',src=[('walk',i) for i in R(8)],fps=12,loop=True)
A['hurt']=dict(label='Hurt',kit='-',src=[('hurt',0),('hurt',1),('hurt',2),('idle',0)],fps=12,loop=False)
A['ko']=dict(label='KO: sinks to her knees, book falls, lies down',kit='-',src=[('hurt',i) for i in (3,5,6,7,8,9,10,11)],fps=10,loop=False,hold_last=True)
A['victory']=dict(label='Victory: closes the book, small smile',kit='-',src=[('vic',i) for i in R(8)],fps=8,loop=False,hold_last=True,loop_from=6)
A['basic-a']=dict(label='Ink prick',kit='basic',moves_ref='MOVES.md seraphine Basics (A)',src=[('prick',i) for i in (0,1,2,3,4,5,7)],fps=14,loop=False,hit=[4],holds={4:2},
  fx_cues=[dict(frame=4,fx='impacts/hit-spark',at='target',fx_hit_frames=[1])],sfx_cues=[dict(frame=3,sfx='seraphine/ink-prick-jab'),dict(frame=4,sfx='impacts/hit-spark')])
A['basic-b']=dict(label='Full stop',kit='basic',moves_ref='MOVES.md seraphine Basics (C)',src=[('stop',i) for i in R(8)],fps=14,loop=False,hit=[2,4,5,6],holds={6:2},
  fx_cues=[dict(frame=6,fx='impacts/hit-spark',at='target',fx_hit_frames=[1])],sfx_cues=[dict(frame=2,sfx='seraphine/dot-tap'),dict(frame=4,sfx='seraphine/dot-tap'),dict(frame=5,sfx='seraphine/dot-tap'),dict(frame=6,sfx='seraphine/full-stop')])
A['skill-mending-margin']=dict(label='Mending Margin',kit='s0',moves_ref='MOVES.md seraphine Skill 1',src=[('skill',i) for i in R(12)],fps=14,loop=False,hit=[9],holds={9:2,11:2},
  fx=[dict(layer='front',strip=GLY,map={i:i-2 for i in R(2,10)},at=[170,-300],anchor=[0.5,0.5],scale=0.9)],
  fx_cues=[dict(frame=9,fx='status/heal-sparkle',at='allies',fx_hit_frames=[3],note='heal and regen on the squad')],sfx_cues=[dict(frame=2,sfx='seraphine/quill-scratch'),dict(frame=7,sfx='seraphine/margin-tear'),dict(frame=9,sfx='status/heal-sparkle')],
  notes='She writes the margin note in the air (fx-front glyph), it breaks loose and drifts to the squad; hand to chest as the heal lands.')
A['skill-unwritten-line']=dict(label='Unwritten Line',kit='s1',moves_ref='MOVES.md seraphine Skill 2',src=[('line',i) for i in R(8)],fps=14,loop=False,hit=[4],holds={2:1,4:2,7:2},
  offsets={3:[16,0],4:[24,0],5:[24,0],6:[12,0]},
  fx=[dict(layer='front',strip=UND,map={3:1,4:3,5:4,6:5,7:6},at=[300,-140],anchor=[0.5,0.5],scale=1.2)],
  fx_cues=[dict(frame=4,fx='abilities/debuff-curse',at='target',note='silence; the line seals shut')],sfx_cues=[dict(frame=3,sfx='seraphine/line-stroke'),dict(frame=6,sfx='seraphine/line-seal')],
  notes='DASH: the engine rushes her through the target; the sprite plays in place.')
usrc=[('ultA',i) for i in R(10)]+[('ultB',i) for i in (0,1,2,3,4,5,6,7,9,10,11)]
A['ult']=dict(label='Unwritten End',kit='ult',moves_ref='MOVES.md seraphine Ult',src=usrc,fps=14,loop=False,hit=[12],holds={5:2,12:3,20:6},hold_last=True,
  fx=[dict(layer='back',strip=PAG,map={i:i-1 for i in R(1,13)},at=[0,-200],anchor=[0.5,0.5],scale=1.35),
      dict(layer='front',strip=PET,map={i:i-14 for i in R(14,21)},at=[0,-230],anchor=[0.5,0.5],scale=1.2)],
  fx_cues=[dict(frame=1,fx='abilities/charge-up',at='self'),dict(frame=12,fx='signature/seraphine-shion/unwritten-end',at='target',fx_hit_frames=[3],note='all enemies, weakens'),dict(frame=16,fx='status/heal-sparkle',at='allies',fx_hit_frames=[3],note='heal and cleanse')],
  sfx_cues=[dict(frame=1,sfx='abilities/charge-up'),dict(frame=6,sfx='seraphine/calligraphy'),dict(frame=12,sfx='signature/seraphine-shion/unwritten-end'),dict(frame=16,sfx='status/heal-sparkle'),dict(frame=17,sfx='seraphine/book-close')],
  notes='Charge: ledger opens, pages spiral (fx-back 1-12). Release 11-12: the written ending drops on the enemy line. Finisher: book closed with one finger, ink-tipped petals (fx-front 14-20), slight bow.')
cfg['anims']=A
cfg['game']={'idle':('idle',[0,1,2,4,5,6]),'walk':('move',list(range(8))),'atk':('basic-a',[0,1,2,3,4,5,6]),
 'cast':('skill-mending-margin',[1,2,3,5,6,9]),'cast2':('skill-unwritten-line',[1,2,3,4,5,6]),'ult':('ult',[0,2,4,7,11,12,16,19]),
 'hurt':('hurt',[0,1,2]),'ko':('ko',[1,2,3,4,5,7])}
man,qa=B.build('seraphine',cfg)
for k,v in qa.items(): print(k,v)
print('game scale',man['game_export']['scale'])
