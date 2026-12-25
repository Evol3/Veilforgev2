"""Every sound of a fight, rebuilt on 25 December 2026 to sound like an action game. Rafael on the set before: "pan rattling sounds", "the tinks at the end need to go".
So: no struck metal, no glass, no bells, no cymbals, no chains here. Steel is heard as air being cut and a dry bite, never as a ring. Weight comes from guns, blasts and drums of real games
(Warfork, CC0) and from the designed whooshes and impacts of sfx-kit. stereo.py takes out what still rings; rings.py measures it, and real.py marks a fight sound that rings with RINGS: fix it before it goes out.
A blow is always built the same way: air before it, a snap, a body, a deep push, and a short tail of its element."""
D=dict
def groups(L):
  W=L+'warfork-cc0/sounds/weapons/';C=L+'sci-fi-sounds/Audio/'
  return D(wair=W+'blade_strike*',wcut=W+'bladegun_strong_hit_*',wall=W+'blade_hitwall*',flesh=W+'blade_hitflsh*',snap=W+'machinegun_fire*',shotg=W+'riotgun_strong_hit*',riot=W+'riotgun_fire_strong*',pexp=W+'plasmagun_strong_explosion*',plas=W+'plasmagun_strong[123]*',insta=W+'instagun_strong*',ebolt=W+'electrobolt_strong*',rexp=W+'rocket_strong_explosion*',gexp=W+'gren_strong_explosion*',rfire=W+'rocket_fire_strong*',rfly=W+'rocket_fly_strong*',pfly=W+'plasmagun_strong_fly*',lstop=W+'laser_strong_stop*',jump=L+'warfork-cc0/sounds/world/launchpad*',
   laser=C+'laserLarge_00*',thr=C+'thrusterFire_00*',boomx=C+'explosionCrunch_00*',lowx=C+'lowFrequency_explosion_00*',thump=C+'impactMetal_00[0-3]*',chop='cc0-motion/cc_chop*',hit2='cc0-motion/cc_impact2*',zin='sfx-kit/swishes-and-zips/zip-in-hard*',hitn=L+'100-CC0-SFX/hit_0*',expl=L+'50-cc0-sci-fi-sfx/explosion_01*',roar2=L+'80-CC0-creature-sfx-2/roar_0*')
def air(t,k=0,a=-.7,b=.7,p=1):return[('wair',t,-3+k,D(pk=1,pan=a,to=b,p=p)),('whf',t,-3+k,D(pk=1,pan=a,to=b,p=p))]
# steel through armour: a dry bite, gone in a quarter of a second
def bite(t,k=0,pan=0,p=1):return[('wcut',t,-2+k,D(pk=1,d=.28,p=p,hp=900,pan=pan)),('hitn',t,-7+k,D(i=0,hp=700,p=p,d=.15))]
def body(t,k=0,p=1):return[('snap',t,-3+k,D(d=.18,p=p)),('punch',t,-2+k,D(p=p)),('hvs',t,-2+k,D(i=0,p=p)),('pexp',t,-3+k,D(p=p))]
def heavy(t,k=0,p=1):return[*body(t,k,.88*p),('shotg',t,-6+k,D(pk=1,p=p)),('hit2',t,-3+k,D(p=.85*p)),('boomx',t,-7+k,D(d=.7,i=0))]
def blast(t,k=0,p=1):return[('snap',t,-3+k,D(d=.2)),('gexp',t,-1+k,D(pk=1,p=p)),('rexp',t+.03,-3+k,D(s=.25,p=p,d=1.3)),('boomx',t,-3+k,D(p=p,d=1.3)),('hit2',t,-3+k,D(p=.7)),('rubble',t+.16,-17+k,D(p=.7,pan=-.5,lp=5000)),('rubble',t+.24,-19+k,D(p=.6,pan=.5,lp=5000))]
# what each element leaves behind, over the first half second
def el(e,t,k=0,d=.6):
  return dict(fire=[('fire',t,-4+k,D(p=.85,pan=-.3,d=d+.2)),('flame',t+.02,-9+k,D(d=d+.3,x=.05,pan=.4))],
   ice=[('rock',t,-5+k,D(p=1.5,hp=900,d=d,pan=.3)),('snow',t,-5+k,D(p=.8,pan=-.4)),('snow',t+.07,-8+k,D(p=1.1,pan=.4)),('insta',t,-9+k,D(p=1.5,hp=1500,d=.4))],
   tide=[('bspl',t,-3+k,D(i=2,pan=-.3)),('water',t+.04,-6+k,D(p=.8,pan=.4)),('spl2',t,-6+k,D(i=0))],
   nature=[('woodb',t,-5+k,D(p=.75,pan=.3)),('rock',t,-5+k,D(p=.8,d=d,pan=-.3)),('leaf',t+.05,-13+k,D(d=.5))],
   storm=[('ebolt',t,-3+k,D(p=1.15,hp=250)),('crack',t,-5+k,D(p=1.4,hp=900,d=.25)),('thunder',t+.03,-9+k,D(s=.7,d=d+.3)),('insta',t,-9+k,D(p=1.4,hp=1200,d=.5,pan=.5))],
   light=[('laser',t,-3+k,D(p=1.1)),('insta',t,-6+k,D(p=1.2,hp=500,d=.6)),('lstop',t,-9+k,D(p=1.3))],
   void=[('laser',t,-4+k,D(p=.6)),('rexp',t,-7+k,D(p=.6,s=.3,d=.9)),('growl',t+.02,-13+k,D(p=.5,d=.8))])[e]
def build(S):
  H=D(hit=1);R={}
  def s(name,l,n,lv,ln,room=.5,hit=1,**k):R[name]=S(l,n,lv=lv,len=ln,room=room,wet=k.pop('wet',.15),**({'hit':1} if hit else {}),**k)
  # moving
  s('arrow-whoosh',[('whf',.1,0,D(pk=1,pan=-.6,to=.6)),('wair',.1,-7,D(pk=1,pan=-.5,to=.5))],5,-23,.4,0,0)
  s('fall',[('fall1',0,0),('whs',.4,-5,D(pk=1,p=.8))],1,-21,1.4,.5,0)
  # blows
  s('hit-spark',body(0),6,-16,.4,.35)
  s('blade-hit',[*air(.05,-5),*bite(.055),*body(.055,-2)],6,-15,.5,.35)
  s('sword-slash-arc',[*air(.07),*bite(.09,-6),('snap',.09,-9,D(d=.15))],6,-18,.5,.35)
  s('claw-hit',[*air(.04,-4),*bite(.04,-1,-.4,1.1),*bite(.075,-2,0,1.2),*bite(.11,-3,.4,1),*body(.045,-3)],6,-15,.55,.35)
  s('heavy-hit',heavy(0),5,-14,.7,.5)
  s('wood-hit',[*body(0),('woodb',0,-7,D(p=.8,d=.3))],4,-16,.5,.35)
  s('heavy-crescent-slash',[('whm',.12,0,D(pk=1,pan=-.8,to=.8)),*air(.12,-2),*bite(.14),*heavy(.14,-4)],4,-15,.85,.6)
  s('double-x-slash',[*air(.05,-3),*bite(.06,-3,-.5,1.1),*air(.2,-2,.7,-.7),*bite(.22,-1,.5),*body(.22)],4,-15,.8,.45)
  s('critical-hit-flash',[('revs',.09,-9,D(pk=1)),*heavy(.1),*bite(.1,-3),('insta',.1,-6,D(hp=300,d=.7)),('expl',.1,-8,D(d=.8))],4,-13,1,.8)
  s('heavy-impact-burst',blast(0),4,-13,1.6,1)
  s('big-boom',blast(0,0,.85),3,-13,1.9,1.3)
  s('clash',[*body(0,-1,1.1),('wall',0,-3,D(pk=1,d=.25,hp=1200)),('zin',.0,-12,D(rv=1)),('laser',0,-7,D(p=1.3,d=.4))],5,-15,.6,.5)
  s('chain-hit',[*air(.05,-4),*body(.05),('hitn',.09,-7,D(p=.8,d=.2)),('stone',.06,-9,D(d=.25))],5,-15,.55,.35)
  s('armour-break',[('snap',0,-3,D(d=.18)),*body(0,-1,.85),('rock',.0,-2,D(p=.9,d=.7)),('wall',.01,-7,D(pk=1,d=.3,p=.7)),('boomx',0,-5,D(d=.7)),('stone',.12,-10,D(p=.8,pan=.5)),('stone',.2,-13,D(pan=-.5))],3,-15,1,.6)
  s('magic-hit',[*body(0,-1),*el('light',0,-1)],5,-15,.7,.6)
  s('hurt',[*body(0,-1,.85),('cloth',0,-10)],4,-16,.45,.3)
  s('shot',[('riot',.0,0,D(s=.12)),('snap',0,-2)],4,-14,.8,.6)
  s('arrow-release',[('chop',0,-8,D(p=1.6,d=.12)),('whf',.05,0,D(pk=1,pan=-.6,to=.7,p=1.2)),('zin',.02,-9,D(rv=1,d=.15))],3,-20,.4,.3)
  s('arrow-hit',[('hitn',0,-3,D(i=1,d=.15)),*body(0,-1,1.15)],4,-17,.35,.3)
  s('spirit-arrow',[('plas',0,-2,D(p=1.2)),('whf',.08,-2,D(pk=1,pan=-.8,to=.8)),('laser',0,-8,D(p=1.4,d=.4))],2,-18,.6,.6,0)
  s('expected',[('thump',0,0,D(i=0)),('punch',0,-2,D(p=.8)),('snap',0,-8,D(p=.8,d=.15))],3,-17,.4,.3)
  s('launch',[*heavy(0,-1),('whm',.13,-1,D(pk=1,p=1.1,pan=-.3,to=.3)),('jump',.02,-5,D(p=1.1))],3,-15,.95,.6)
  s('slam-down',[('whf',.05,-6,D(pk=1)),*heavy(.06,0,.8),('boomx',.06,-3,D(p=.8,d=1)),('rock',.07,-6,D(p=.7,pan=.4)),('rubble',.18,-16,D(pan=-.5,lp=5000,p=.7))],3,-13.5,1.4,.9)
  # a well timed tap: the blow goes through. A quick breath in, a hard snap, a deep push. No note
  s('perfect',[('revs',.07,-10,D(pk=1,d=.3)),('snap',.08,0,D(d=.18)),('chop',.08,-2),('insta',.08,-5,D(hp=250,d=.45,p=1.15)),('pexp',.08,-3)],2,-17,.6,.4)
  # the elements: thrown, and landing
  for e,c,h in(('fire','fire-cast','fire-hit'),('ice','ice-cast','ice-hit'),('tide','tide-cast','tide-hit'),('nature','nature-cast','nature-hit'),('storm','lightning-cast','lightning-hit'),('light','light-cast','light-hit'),('void','void-cast','void-hit')):
    s(c,[('whm',.16,-1,D(pk=1,pan=-.6,to=.6)),*el(e,.04,-2,.5),('pfly',0,-9,D(d=.5))],3,-19,.9,.6,0);s(h,[*body(0,-1),*el(e,0,0)],5,-15,.9,.6)
  s('fire-burst',[*blast(0),*el('fire',0,1,1)],3,-13,1.7,1);s('ice-shard-burst',[*blast(0,-2),*el('ice',0,2,.8),*el('ice',.12,-3)],3,-13.5,1.4,1);s('nature-thorn-bloom',[*heavy(.06,-1,.8),*el('nature',0,1,.8),('rock',.14,-5,D(p=.6,pan=.5))],3,-14.5,1.3,.7)
  s('lightning-strike',[*blast(.02,-2),*el('storm',0,2,1.2),('ebolt',.09,-5,D(p=.9,pan=-.5))],3,-13,1.9,1.4);s('holy-pillar',[*blast(.03,-2),*el('light',0,2),('laser',.1,-3,D(p=.75,pan=-.4)),('whs',.3,-6,D(pk=1))],2,-14,1.6,1.2);s('void-rift',[('revs',.14,-6,D(pk=1)),*blast(.15,-1,.75),*el('void',.15,1,1)],3,-14,2,1.5)
  s('radiant-beam',[('laser',0,0,D(p=.8)),('insta',0,-1),*blast(0,-5),('rfire',.02,-6)],2,-14.5,1.3,1)
  s('ash-away',[('fire',0,-3,D(p=.8)),('whs',.5,-3,D(pk=1,pan=-.5,to=.7)),('leaf',.05,-14,D(d=.8))],3,-22,1.2,.7,0)
  # gathering power
  s('charge-up',[('thr',.0,-5,D(d=1.1,x=.5,p=.8)),('rise1',1.05,-5,D(pk=1,lp=5000)),('pfly',0,-6,D(p=.8)),('hit2',0,-6,D(p=.8))],2,-19,1.25,.5,0)
  s('charge-full',[('revs',.14,-6,D(pk=1)),*heavy(.15),('insta',.15,-3,D(d=.8)),('laser',.15,-5,D(p=.8))],2,-15,1,.7)
  s('orb',[('chop',0,0,D(p=1.5,d=.12)),('snap',0,-9,D(d=.1))],2,-24,.2,0,0)
  s('buff-power-up',[('whs',.3,-1,D(pk=1,pan=-.5,to=.5)),('jump',.12,-4),('hit2',.3,-4),('laser',.28,-11,D(p=.9))],2,-20,.85,.5,0);s('debuff-curse',[('laser',0,-1,D(p=.5)),('growl',0,-6,D(p=.6,d=.9)),('fall1',0,-9,D(d=1)),('hit2',0,-4,D(p=.7))],2,-19,1.2,.8,0);s('battle-aura-gold',[('whs',.4,-1,D(pk=1)),('fire',0,-5,D(p=.8)),('jump',.1,-5,D(p=.8))],2,-19,1.2,.7,0)
  s('aura-holy',[('thr',0,-4,D(d=3,x=.5,p=1.1,pan=-.3)),('wind',0,-3,D(d=3.2,x=.6,hp=300)),('pfly',.3,-9)],1,-24,3,1,0)
  s('beam-charge',[('rise1',1.2,-2,D(pk=1,lp=6000)),('thr',0,-4,D(d=1.3,x=.6))],1,-19,1.4,.5,0);s('beam-sustain',[('thr',0,0,D(d=2,x=.05,pan=-.4)),('rfly',0,-4,D(pan=.4)),('rfly',.9,-4),('lowx',0,-5)],1,-18,2,.5,0);s('beam-end',[('lstop',0,-3),('boomx',0,0,D(d=.8)),('fall1',0,-9,D(d=.8))],1,-18,1,.7)
  # cards and ultimates
  s('card-throw',[('whf',.08,-2,D(pk=1,pan=-.5,to=.3)),*body(.1,-1,1.1)],3,-17,.45,.3);s('card-slam',[('whf',.09,-4,D(pk=1)),*heavy(.1),('insta',.1,-8,D(d=.5))],2,-16,.9,.6)
  s('awaken',[('hit2',0,-8,D(p=.9)),('hit2',.22,-6,D(p=.9)),('hit2',.4,-4,D(p=.9)),('revs',.59,-5,D(pk=1)),*blast(.6),('insta',.6,-3),('laser',.62,-6,D(p=.6))],1,-13.5,2.3,1.2)
  s('ult-cutin-sting',[('revs',.4,-4,D(pk=1)),*heavy(.42,0,.85),('insta',.42,-3),('whm',.5,-5,D(pk=1,pan=-.8,to=.8))],2,-16,1.2,.8)
  s('ult-release',[*blast(0,0,.8),('riot',0,-4,D(s=.12,p=.8)),('insta',0,-4,D(p=.8))],2,-12.5,2,1.3)
  s('ult-quake',[('rexp',0,0,D(s=.2,p=.65)),('lowx',0,-2),('hit2',0,-2,D(p=.6)),('thunder',.08,-13,D(p=.8,d=1.6,lp=2500))],2,-15,2.2,1.4)
  s('glint',[('revs',.12,-3,D(pk=1,d=.3)),('wair',.14,-3,D(pk=1,pan=-.5,to=.6)),('insta',.14,-8,D(p=1.3,hp=400,d=.4))],2,-23,.6,.5,0);s('katana-draw',[('zin',0,0,D(p=.8)),*air(.2,-1),('hvs',.2,-9,D(i=0))],2,-20,.6,.5,0)
  s('ult-chant-bed',[('thr',0,-2,D(d=2.5,x=.5,p=.6)),('rumL',0,-3),('rise2',2.3,-8,D(pk=1,lp=4000))],1,-23,2.5,.8,0);s('ult-charge',[('rise2',2,-3,D(pk=1,lp=6000)),('thr',0,-3,D(d=2.2,x=.6,p=.8)),('rfly',.4,-7),*[('hit2',t,k,D(p=.8)) for t,k in((0,-6),(.7,-6),(1.25,-5),(1.65,-4))]],1,-17,2.3,.7,0);s('ult-aftermath',[('rubble',0,-4,D(p=.7,lp=5000)),('whs',.4,-3,D(pk=1)),('wind',0,-7,D(d=1.6,x=.3,lp=2500))],2,-23,1.7,.9,0)
  # Saeka
  s('ginka-claw',[*air(.05,-3),*bite(.05,0,-.6,1.12),*bite(.085,-1,0,1.25),*bite(.12,-1,.6,1),('flesh',.09,-7,D(pk=1,hp=300,d=.3)),*body(.055,-5)],6,-15.5,.6,.4)
  s('ginka-spark',[*body(0),('insta',0,-9,D(p=1.3,hp=400,d=.4)),('shotg',0,-7,D(pk=1))],5,-15.5,.6,.45)
  s('ginka-slam',[('whm',.04,-8,D(pk=1)),*blast(.05,1,.8),('rock',.06,-5,D(p=.7,pan=-.4)),('rock',.1,-7,D(p=.6,pan=.5)),('insta',.05,-7,D(p=.8))],3,-13,1.9,1.2)
  s('ginka-rip',[*air(.06,-1,-.9,.8),*bite(.06,0,-.5,1.1),*bite(.1,-1,0,1.2),*bite(.14,-1,.5),*air(.31,0,.9,-.8),*bite(.32,1,.5,.95),*bite(.36,0,0,1.1),*bite(.4,0,-.5),*blast(.34,-1),('insta',.34,-3,D(p=.85))],3,-13,1.6,.9)
  s('ginka-aura',[('beast',0,-2,D(p=.65,d=1.5)),('roar2',.05,-6,D(p=.7,d=1.3)),('thr',0,-6,D(d=1.5,x=.3,pan=-.4)),('whs',.5,-5,D(pk=1,pan=-.6,to=.6)),('jump',.1,-7,D(p=.7))],2,-18,1.8,.9,0)
  # Aoi, Homura, Toma, Jin
  s('aoi-claw',[*air(.05,-2),*bite(.06),*body(.06,-3),*el('fire',.05,-3,.4)],5,-15,.75,.45);s('aoi-spark',[*body(0),*el('fire',0,-4,.3),('shotg',0,-7,D(pk=1))],5,-15.5,.65,.45)
  s('aoi-rip',[('whm',.12,-1,D(pk=1,pan=-.9,to=.9)),*bite(.13,0),*heavy(.13,-1),*el('fire',.1,0,.8)],2,-13.5,1.4,.8);s('aoi-blast',[*blast(0,0,.85),*el('fire',0,2,1.3),('rfire',0,-5)],2,-12.5,2.1,1.3);s('aoi-eyes',[('revs',.2,-3,D(pk=1)),('hit2',.21,0),('insta',.21,-5,D(d=.5))],1,-19,.8,.6)
  s('kael-dragon',[('growl',0,0,D(p=.55,d=2)),('roar',.05,-1,D(p=.6,d=2)),('beast',.1,-6,D(p=.5,d=2)),('thr',0,-5,D(d=2.2,x=.2,p=.7)),('fire',.05,-4,D(p=.6)),('rexp',.1,-9,D(p=.6)),('whs',.6,-6,D(pk=1,pan=-.7,to=.7))],1,-14.5,2.5,1.5,0)
  s('toma-map',[('whm',.2,-2,D(pk=1,pan=-.6,to=.6)),('flip',0,-6,D(pan=-.4,to=.4)),('hit2',.2,-6)],1,-20,.8,.5,0);s('toma-line',[*air(.08,0,-.8,.8),*bite(.1,-5),('ebolt',.1,-12,D(p=1.4,hp=800,d=.3))],3,-18,.5,.45);s('toma-x',[*air(.05,-2),*bite(.06,-1,-.5),*air(.2,-1,.8,-.7),*bite(.22,0,.5),*body(.22),*el('storm',.22,-4,.4)],3,-15,.95,.6);s('toma-slam',[*heavy(0,0,.85),*el('storm',0,-1,.8),('rock',.02,-7,D(p=.7,pan=.4))],2,-14,1.4,.9)
  s('jin-cut',[('whm',.06,-2,D(pk=1,pan=-.9,to=.9)),*air(.06,-1),*bite(.07,0),*body(.07,-2),('water',.09,-10,D(p=1.2,d=.35,pan=.4))],4,-15,.8,.6);s('jin-rain',[('water',0,-3,D(p=1.2,d=.5,pan=-.5)),('water',.06,-5,D(p=1.4,d=.5,pan=.5)),('whm',.15,-2,D(pk=1,pan=.6,to=-.6)),('hit2',0,-8)],3,-19,.8,.5,0)
  # two ultimates meeting
  s('clash-start',[('revs',.2,-5,D(pk=1)),*blast(.22),('laser',.22,-1,D(p=.7,pan=-.4)),('insta',.22,-2,D(pan=.4)),('ebolt',.24,-6)],1,-14,1.7,1.1)
  s('clash-strain',[*[('thr',2.2*i,-1,D(d=2.9,x=.3,i=i,pan=-.5+i*.33)) for i in range(4)],*[('rfly',1.3*i,-5,D(p=.8+.05*i,pan=.5-i*.17)) for i in range(7)],('rumL',0,-6),('rumL',3.5,-6)],1,-19,8,.4,0,loop=1)
  s('clash-win',[('revs',.24,-4,D(pk=1)),*blast(.26,1,.85),('laser',.26,-3,D(p=.6)),('whs',.45,-3,D(pk=1,pan=-.9,to=.9)),('rfire',.27,-5),('jump',.3,-6)],1,-12.5,2.3,1.4)
  s('clash-lose',[*heavy(0,0,.75),('lstop',0,-3,D(p=.7)),('whs',.3,-4,D(pk=1,pan=.9,to=-.9,p=.85)),('fall1',.05,-9),('rexp',.05,-6,D(p=.65))],1,-14,1.9,1.3)
  # the fight's own calls: a warning before a blow, and how it ends
  s('warn-S',[('whf',.1,0,D(pk=1)),('chop',.1,-8,D(p=1.4,d=.15))],2,-23,.3,.3,0);s('warn-A',[('whm',.2,0,D(pk=1)),('hit2',.2,-5)],2,-22,.5,.4,0);s('warn-B',[('whm',.22,-2,D(pk=1,p=.85)),('hit2',.22,-2,D(p=.8)),('thump',.22,-5,D(i=0))],2,-21,.6,.5,0)
  s('warn-X',[('growl',0,-2,D(p=.65,d=1.1)),('hit2',0,0,D(p=.65)),('hit2',.35,-2,D(p=.65)),('rexp',.02,-8,D(p=.6))],1,-17.5,1.5,1,0)
  s('win',[('hit2',0,-5),('hit2',.2,-3),*heavy(.42,0,.8),('drum',.42,-2),('rexp',.42,-6,D(p=.8)),('whs',.7,-9,D(pk=1))],1,-16,2.2,1.2);s('lose',[('drum',0,0,D(d=2)),('hit2',0,-3,D(p=.6)),('fall1',.05,-5),('wind',.1,-11,D(d=2.2,x=.4,lp=2000))],1,-20,2.6,1.3,0)
  return R
