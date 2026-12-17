
import build as B, json, sys
from build import *
R=range
cfg=dict(name='Homura Infernum',element='flame',role='Vanguard',pivot_norm=0.4564,
 stagehand={'framing':'art/presentation/framing/framing.json','key':'revamp.kael','pivot_norm':[0.4564,0.9801]},
 strips={'idle':('kael-idle2',2,4,'green',1.0),'walk':('kael-walk2',2,4,'green',1.0),'hurt':('kael-hurt2',3,4,'green',0.86),
  'hook':('kael-hook2',2,4,'green',1.0),'chop':('kael-chop',2,4,'green',1.0),'rake':('kael-rake',2,4,'green',1.0),
  'skill':('kael-skill2',3,4,'green',0.88),'ultA':('kael-ultA',3,4,'green',0.88),'ultB':('kael-ultB',3,4,'green',0.88),'vic':('kael-victory',2,4,'green',1.0)},
 cutin=('kael-cutin','green',0))
cfg['prop']=load_prop('kael-sword','green',300)
EMB=('fx-kael-ember',2,4); LAVA=('fx-kael-lava',3,4); CHG=('fx-kael-charge',3,4); SLAM=('fx-kael-slam',2,4)
A={}
A['idle']=dict(label='Idle: showboat, sword on shoulder',kit='-',src=[('idle',i) for i in R(8)],fps=8,loop=True,moves_ref='MOVES.md kael Stance and idle')
A['move']=dict(label='Walk: heavy royal stride',kit='-',src=[('walk',i) for i in R(8)],fps=12,loop=True)
A['hurt']=dict(label='Hurt',kit='-',src=[('hurt',0),('hurt',1),('hurt',2),('idle',0)],fps=12,loop=False)
A['ko']=dict(label='KO: drops to a knee on the planted sword, falls',kit='-',src=[('hurt',i) for i in (3,4,5,6,7,8,9)],fps=10,loop=False,hold_last=True,holds={6:2})
A['victory']=dict(label='Victory: sword up, then onto the shoulder',kit='-',src=[('vic',i) for i in R(8)],fps=8,loop=False,hold_last=True,loop_from=6)
A['basic-a']=dict(label='Shoulder drop',kit='basic',moves_ref='MOVES.md kael Basics (B)',src=[('chop',i) for i in R(8)],fps=14,loop=False,hit=[4],holds={4:1},
  fx_cues=[dict(frame=4,fx='impacts/heavy-impact-burst',at='target',fx_hit_frames=[1])],sfx_cues=[dict(frame=3,sfx='kael/shoulder-drop-swing'),dict(frame=4,sfx='impacts/heavy-impact-burst')])
A['basic-b']=dict(label='Royal backhand (dragon-claw rake)',kit='basic',moves_ref='MOVES.md kael Basics (C)',src=[('rake',i) for i in R(8)],fps=14,loop=False,hit=[3],holds={7:2},
  fx_cues=[dict(frame=3,fx='impacts/hit-spark',at='target',fx_hit_frames=[1])],sfx_cues=[dict(frame=2,sfx='kael/backhand-whoosh'),dict(frame=3,sfx='impacts/hit-spark')])
A['skill-ember-fist']=dict(label='Ember Fist',kit='s0',moves_ref='MOVES.md kael Skill 1',src=[('hook',i) for i in R(7)]+[('idle',0)],fps=14,loop=False,hit=[4],holds={1:1,4:2},
  offsets={2:[8,0],3:[20,0],4:[28,0],5:[20,0],6:[8,0]},
  fx=[dict(layer='front',strip=EMB,map={3:1,4:3,5:4,6:5,7:6},at=[180,-230],anchor=[0.12,0.5],scale=1.7)],
  fx_cues=[dict(frame=4,fx='magic/fire-burst',at='target',fx_hit_frames=[1])],sfx_cues=[dict(frame=3,sfx='kael/ember-fist-swing'),dict(frame=4,sfx='magic/fire-burst')])
A['skill-thrones-decree']=dict(label='Throne’s Decree',kit='s1',moves_ref='MOVES.md kael Skill 2',src=[('skill',i) for i in R(12)],fps=14,loop=False,hit=[6],holds={6:1,11:3},
  fx=[dict(layer='back',strip=LAVA,map={i:i for i in R(12)},at=[40,10],anchor=[0.5,0.95],scale=1.5)],
  fx_cues=[dict(frame=6,fx='magic/fire-burst',at='target',fx_hit_frames=[1],note='all enemies; burn chance')],sfx_cues=[dict(frame=2,sfx='kael/decree-drag'),dict(frame=6,sfx='magic/fire-burst'),dict(frame=8,sfx='kael/sword-plant')],
  notes='Ends with the sword planted like a throne he leans on (drawn on the body layer).')
usrc=[('ultA',i) for i in (0,1,2,3,4,5,6,8,9,10)]+[('ultB',i) for i in R(12)]
A['ult']=dict(label='Dragonwake',kit='ult',moves_ref='MOVES.md kael Ult',src=usrc,fps=14,loop=False,hit=[9],holds={6:2,9:3,21:6},hold_last=True,
  offsets={3:[0,-16],4:[0,-32],5:[0,-48],6:[0,-56],7:[0,-56],8:[0,-36]},
  fx=[dict(layer='back',strip='PROP',map={i:0 for i in R(1,17)},at=[150,14],anchor=[0.5,1.0]),
      dict(layer='back',strip=CHG,map={i:i-1 for i in R(1,10)},at=[0,6],anchor=[0.5,0.97],scale=1.5),
      dict(layer='front',strip=SLAM,map={i:i-9 for i in R(9,17)},at=[230,8],anchor=[0.5,0.9],scale=1.3)],
  fx_cues=[dict(frame=1,fx='abilities/buff-power-up',at='self'),dict(frame=9,fx='signature/homura-infernum/dragonwake',at='target',fx_hit_frames=[2,4],note='under the whole enemy line; burns and breaks guard')],
  sfx_cues=[dict(frame=1,sfx='abilities/buff-power-up'),dict(frame=4,sfx='kael/ult-lift-roar'),dict(frame=9,sfx='signature/homura-infernum/dragonwake'),dict(frame=21,sfx='kael/ult-point')],
  notes='AIR: offsets 3-8 lift him on the pillar, feet stay on the ground line. The greatsword is planted as a prop on fx-back for frames 1-16 (charge and slam use the dragon arm) and is back on his shoulder from frame 17.')
cfg['anims']=A
cfg['game']={'idle':('idle',[0,1,2,3,5,6]),'walk':('move',list(range(8))),'atk':('basic-a',[0,1,2,3,4,5,7]),
 'cast':('skill-ember-fist',[1,2,3,4,5,7]),'cast2':('skill-thrones-decree',[1,3,5,6,8,11]),'ult':('ult',[0,2,5,7,9,13,17,21]),
 'hurt':('hurt',[0,1,2]),'ko':('ko',[0,1,2,3,5,6])}
cfg['fscale']={('ultA',0):1.3,('skill',0):1.15,('skill',1):1.12}
man,qa=B.build('kael',cfg)
for k,v in qa.items(): print(k,v)
print('game scale',man['game_export']['scale'])
