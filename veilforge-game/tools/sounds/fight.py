"""Every sound of a fight, rebuilt on 25 December 2026 to sound like an action game. Rafael on the set before: "pan rattling sounds", "the tinks at the end need to go".
So: no struck metal, no glass, no bells, no cymbals, no chains here. Steel is heard as air being cut and a dry bite, never as a ring. Weight comes from guns, blasts and drums of real games
(Warfork, CC0) and from the designed whooshes and impacts of sfx-kit. stereo.py takes out what still rings; rings.py measures it, and real.py marks a fight sound that rings with RINGS: fix it before it goes out.
A blow is always built the same way: air before it, a snap, a body, a deep push, and a short tail of its element.
Round three, after "She sounds like she's playing the drums, where is the slashes": a blade is NOT a blow. In action games the swing and the cut are the sound, 150 to 300 ms of bright air whose tone climbs and falls,
the contact is a thin bite after it, and a push from below belongs to the last or heaviest hit only. So slash(), rip() and claws() carry every blade, with cut=1, and what lands with them (the -spark sounds, hit-spark) stays small."""
D=dict
def groups(L):
  W=L+'warfork-cc0/sounds/weapons/';C=L+'sci-fi-sounds/Audio/'
  return D(wair=W+'blade_strike*',wcut=W+'bladegun_strong_hit_*',wall=W+'blade_hitwall*',flesh=W+'blade_hitflsh*',snap=W+'machinegun_fire*',shotg=W+'riotgun_strong_hit*',riot=W+'riotgun_fire_strong*',pexp=W+'plasmagun_strong_explosion*',plas=W+'plasmagun_strong[123]*',insta=W+'instagun_strong*',ebolt=W+'electrobolt_strong*',rexp=W+'rocket_strong_explosion*',gexp=W+'gren_strong_explosion*',rfire=W+'rocket_fire_strong*',rfly=W+'rocket_fly_strong*',pfly=W+'plasmagun_strong_fly*',lstop=W+'laser_strong_stop*',jump=L+'warfork-cc0/sounds/world/launchpad*',
   laser=C+'laserLarge_00*',thr=C+'thrusterFire_00*',boomx=C+'explosionCrunch_00*',lowx=C+'lowFrequency_explosion_00*',thump=C+'impactMetal_00[0-3]*',chop='cc0-motion/cc_chop*',hit2='cc0-motion/cc_impact2*',zin='sfx-kit/swishes-and-zips/zip-in-hard*',hitn=L+'100-CC0-SFX/hit_0*',expl=L+'50-cc0-sci-fi-sfx/explosion_01*',roar2=L+'80-CC0-creature-sfx-2/roar_0*',
   edge=L+'kenney_rpgaudio/Audio/drawKnife[12]*',knife=L+'kenney_rpgaudio/Audio/knifeSlice*',airw='soundkit/sfx/air-whoosh*',rippp='soundkit/sfx/paper-tear-8*',ripc='soundkit/sfx/cover-paper-tear*',swing='plinkfx/world/swing-*.wav')
def air(t,k=0,a=-.7,b=.7,p=1):return[('wair',t,-3+k,D(pk=1,pan=a,to=b,p=p)),('whf',t,-3+k,D(pk=1,pan=a,to=b,p=p))]
# a blade going by, its top at t. a and b: where it comes from and goes to; p above 1 is a smaller, faster blade; f: how long it takes to die away
def slash(t,k=0,a=-.8,b=.8,p=1,f=.24):
  q=D(pan=a,to=b,alt=1,vary=.045)
  return[('whf',t-.01,1+k,D(q,p=p,env=(.09,f*.8),sw=(330*p,950*p,330*p))),('swing',t,-2+k,D(q,p=p,env=(.07,f*.9),sw=(1100*p,3600*p,1200*p))),
   ('airw',t,-4+k,D(q,p=p,env=(.06,f),sw=(1800*p,6500*p,2200*p))),('edge',t+.01,-3+k,D(q,p=p,hp=1200,env=(.025,f),sw=(3000*p,6000*p,2300*p)))]
# one claw or edge tearing through something: starts hard, roughens, stops
def rip(t,k=0,pan=0,p=1,f=.16):
  q=D(pan=pan,alt=1,vary=.04)
  return[('rippp',t,k,D(q,p=p,env=(.008,f),sw=(5200*p,3800*p,1500*p))),('ripc',t,-4+k,D(q,p=p,hp=500,env=(.008,f*.9),sw=(2600*p,1900*p,900*p))),('knife',t,-6+k,D(q,p=p,hp=1500,env=(.006,f*.7),sw=(6000*p,5000*p,2600*p)))]
def claws(t,k=0,a=-.7,b=.7,p=1,gap=.055):return[*slash(t-.03,k-6,a,b,p,.2),*rip(t+.012,k,a*.8,1.15*p,.075),*rip(t+.012+gap,k+1,0,p,.085),*rip(t+.012+2*gap,k+2,b*.8,.85*p,.24)] # three claws: three tears you can count
# a push felt more than heard, under a cut: only the bottom of a blast, over in a fifth of a second. No note and no skin, so it isn't a drum
def push(t,k=0):return[('gexp',t,-2+k,D(pk=1,lp=130,d=.22)),('pexp',t,-5+k,D(lp=150,d=.16))]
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
  # Rafael, 25 December: "still feel this is weak". What hits or cuts stands 2 dB further out than the numbers below say
  def s(name,l,n,lv,ln,room=.5,hit=1,**k):
    if hit or k.get('cut'):lv+=2
    R[name]=S(l,n,lv=lv,len=ln,room=room,wet=k.pop('wet',.15),**({'hit':1} if hit else {}),**k)
  # moving
  s('arrow-whoosh',[*slash(.1,0,-.6,.6,.85,.16)],5,-25,.35,0,0,cut=1)
  s('fall',[('fall1',0,0),('whs',.4,-5,D(pk=1,p=.8))],1,-21,1.4,.5,0)
  # blows
  s('hit-spark',[('flesh',0,-1,D(pk=1,d=.2,hp=250)),*bite(0,-3),('hvs',0,-9,D(i=0,p=1.1))],6,-20,.3,.3,0)
  s('blade-hit',[*push(0.085,-3),*slash(.07,-1),*rip(.085,0,.2),*bite(.085,-6),('flesh',.09,-7,D(pk=1,d=.25,hp=250)),('hvs',.085,-12,D(i=0))],6,-15,.5,.35,0,cut=1,deep=.9)
  s('sword-slash-arc',[*push(0.1,-6),*slash(.09,0,-.9,.9,1,.3),*rip(.1,-5,.2,1.1,.14)],6,-15.5,.6,.4,0,cut=1,deep=.9)
  s('claw-hit',[*push(0.12,-3),*claws(.07),('flesh',.1,-8,D(pk=1,d=.25,hp=250)),('hvs',.08,-12,D(i=0))],6,-15,.55,.35,0,cut=1,deep=.9)
  s('heavy-hit',heavy(0),5,-14,.7,.5)
  s('wood-hit',[*body(0),('woodb',0,-7,D(p=.8,d=.3))],4,-16,.5,.35)
  s('heavy-crescent-slash',[*push(0.18,1),*slash(.16,1,-1,1,.68,.45),*slash(.17,-3,-.7,.9,1,.35),*rip(.18,-2,.3,.8,.28),*heavy(.18,-10)],4,-14.5,.95,.6,0,cut=1,deep=.9)
  s('double-x-slash',[*push(0.25,0),*slash(.07,-1,-.9,.8,1.12),*rip(.08,-3,-.4,1.1),*slash(.24,1,.9,-.8,.9,.32),*rip(.25,0,.4,.95,.24),*body(.25,-10)],4,-14.5,.85,.45,0,cut=1,deep=.9)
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
  s('fire-burst',[*blast(0),*el('fire',0,1,1)],3,-13,1.7,1);s('ice-shard-burst',[*body(0,-7,1.2),*el('ice',0,2,.8),*el('ice',.12,-1),*rip(.01,0,.3,1.2,.2)],3,-15.5,1.2,.9,0);s('nature-thorn-bloom',[*heavy(.06,-1,.8),*el('nature',0,1,.8),('rock',.14,-5,D(p=.6,pan=.5))],3,-14.5,1.3,.7)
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
  s('glint',[('revs',.12,-3,D(pk=1,d=.3)),('wair',.14,-3,D(pk=1,pan=-.5,to=.6)),('insta',.14,-8,D(p=1.3,hp=400,d=.4))],2,-23,.6,.5,0);s('katana-draw',[*slash(.16,0,-.5,.8,1.1,.3),('edge',.13,-1,D(p=.9,hp=900,env=(.12,.1),sw=(1800,5500,5500)))],2,-19,.6,.5,0,cut=1)
  s('ult-chant-bed',[('thr',0,-2,D(d=2.5,x=.5,p=.6)),('rumL',0,-3),('rise2',2.3,-8,D(pk=1,lp=4000))],1,-23,2.5,.8,0);s('ult-charge',[('rise2',2,-3,D(pk=1,lp=6000)),('thr',0,-3,D(d=2.2,x=.6,p=.8)),('rfly',.4,-7),*[('hit2',t,k,D(p=.8)) for t,k in((0,-6),(.7,-6),(1.25,-5),(1.65,-4))]],1,-17,2.3,.7,0);s('ult-aftermath',[('rubble',0,-4,D(p=.7,lp=5000)),('whs',.4,-3,D(pk=1)),('wind',0,-7,D(d=1.6,x=.3,lp=2500))],2,-23,1.7,.9,0)
  # Saeka. Water lands with most of her hits, so it splashes and doesn't thump
  s('tide-hit',[*body(0,-9),*el('tide',0,0)],5,-17,.8,.6,0)
  s('ginka-claw',[*push(0.17,-2),*claws(.06,0,-.8,.8),('flesh',.1,-3,D(pk=1,hp=180,d=.25))],6,-14.5,.6,.4,0,cut=1,deep=.9)
  s('ginka-spark',[('flesh',.02,0,D(pk=1,hp=300,d=.25)),*bite(.02,-3),('bspl',.02,-7,D(i=2,hp=500,d=.3)),('hvs',.02,-12,D(i=0))],5,-21,.4,.4,0)
  s('ginka-slam',[*slash(.1,0,-.9,.8,.8,.35),*claws(.1,2,-.8,.8,.9,.05),*blast(.11,-6,.8),('rock',.13,-9,D(p=.7,pan=-.4)),('rock',.17,-11,D(p=.6,pan=.5))],3,-13,1.6,1,0,cut=1,deep=.8)
  s('ginka-rip',[*push(0.4,2),*claws(.1,-1,-1,.9,1.05),*claws(.36,1,1,-.9,.82,.075),*slash(.37,1,.9,-1,.62,.6),*blast(.4,-9),('insta',.38,-12,D(p=.85))],3,-13,1.6,.9,0,cut=1,deep=.9)
  s('ginka-aura',[('beast',0,-2,D(p=.65,d=1.5)),('roar2',.05,-6,D(p=.7,d=1.3)),('thr',0,-6,D(d=1.5,x=.3,pan=-.4)),('whs',.5,-5,D(pk=1,pan=-.6,to=.6)),('jump',.1,-7,D(p=.7))],2,-18,1.8,.9,0)
  # Aoi, Homura, Toma, Jin
  s('aoi-claw',[*push(0.18,-2),*claws(.07,0,-.8,.8,.94),*el('fire',.08,-7,.4)],5,-14.5,.7,.45,0,cut=1,deep=.9);s('aoi-spark',[('flesh',.02,-1,D(pk=1,hp=300,d=.25)),*bite(.02,-4),*el('fire',0,-4,.3),('hvs',.02,-11,D(i=0))],5,-20.5,.55,.45,0)
  s('aoi-rip',[*push(0.18,2),*slash(.15,1,-1,1,.7,.5),*claws(.16,2,-.9,.9,.88,.07),*heavy(.18,-9),*el('fire',.14,-4,.8)],2,-13.5,1.4,.8,0,cut=1,deep=.9);s('aoi-blast',[*blast(0,0,.85),*el('fire',0,2,1.3),('rfire',0,-5)],2,-12.5,2.1,1.3);s('aoi-eyes',[('revs',.2,-3,D(pk=1)),('hit2',.21,0),('insta',.21,-5,D(d=.5))],1,-19,.8,.6)
  s('kael-dragon',[('growl',0,0,D(p=.55,d=2)),('roar',.05,-1,D(p=.6,d=2)),('beast',.1,-6,D(p=.5,d=2)),('thr',0,-5,D(d=2.2,x=.2,p=.7)),('fire',.05,-4,D(p=.6)),('rexp',.1,-9,D(p=.6)),('whs',.6,-6,D(pk=1,pan=-.7,to=.7))],1,-14.5,2.5,1.5,0)
  s('toma-map',[('whm',.2,-2,D(pk=1,pan=-.6,to=.6)),('flip',0,-6,D(pan=-.4,to=.4)),('hit2',.2,-6)],1,-20,.8,.5,0);s('toma-line',[*slash(.09,0,-.9,.9,1.15,.22),('ebolt',.1,-14,D(p=1.4,hp=800,d=.3))],3,-17,.5,.45,0,cut=1);s('toma-x',[*push(0.25,0),*slash(.07,-1,-.9,.8,1.15),*rip(.08,-3,-.4,1.15),*slash(.24,1,.9,-.8,.95,.32),*rip(.25,0,.4,1,.22),*body(.25,-10),*el('storm',.25,-9,.4)],3,-14.5,.95,.6,0,cut=1,deep=.9);s('toma-slam',[*heavy(0,0,.85),*el('storm',0,-1,.8),('rock',.02,-7,D(p=.7,pan=.4))],2,-14,1.4,.9)
  s('jin-cut',[*push(0.14,-1),*slash(.12,1,-1,1,.85,.42),*slash(.13,-3,-.8,.9,1.2,.3),*rip(.14,-4,.2,1,.2),('water',.15,-12,D(p=1.2,d=.35,pan=.4)),('hvs',.14,-12,D(i=0))],4,-14.5,.85,.6,0,cut=1,deep=.9);s('jin-rain',[('water',0,-3,D(p=1.2,d=.5,pan=-.5)),('water',.06,-5,D(p=1.4,d=.5,pan=.5)),('whm',.15,-2,D(pk=1,pan=.6,to=-.6)),('hit2',0,-8)],3,-19,.8,.5,0)
  # Seraphine: a brush full of ink, torn pages. Her three strikes come 160 ms and 300 ms apart, so a stroke is short
  s('seraphine-line',[*push(0.09,-5),*slash(.08,0,-.9,.9,.9,.26),*rip(.09,-4,.2,.9,.16),('bspl',.1,-8,D(i=2,hp=500,d=.3,pan=.4))],4,-15.5,.6,.45,0,cut=1,deep=.9)
  s('seraphine-page',[*[('page',.05+.13*i,-2-i,D(pan=-.7+.45*i,d=.5)) for i in range(4)],*slash(.3,-5,-.9,.9,.7,.5),*rip(.02,-5,-.3,1,.14)],3,-19,1,.6,0)
  s('seraphine-stroke',[*slash(.4,1,-1,1,.6,.7),*slash(.42,0,-.9,1,.95,.5),*rip(.42,0,.2,.8,.45),*heavy(.43,-9,.85),('bspl',.44,-6,D(i=2,hp=300,d=.6,pan=.5)),('water',.5,-9,D(p=.8,pan=-.4))],2,-13,1.7,1.1,0,cut=1,deep=.8)
  s('seraphine-petal',[('whs',.45,0,D(pk=1,p=1.1,lp=5000,pan=-.5,to=.6)),('page',.2,-13,D(p=1.2,lp=6000,pan=.4,d=.5)),('page',.55,-15,D(p=1.3,lp=6000,pan=-.4,d=.5))],2,-25,1.3,.8,0)
  # Nyxara: long sword and crescent blade. Wide, clean cuts with a dark breath under them; her moon breaks as stone, never as glass
  s('nyxara-crescent',[*push(.13,-4),*slash(.12,1,-1,1,.92,.36),*slash(.13,-4,-.8,.9,1.3,.24),*rip(.13,-6,.2,1.05,.16),('laser',.12,-15,D(p=.5,d=.5))],5,-15,.7,.6,0,cut=1,deep=.9)
  s('nyxara-cross',[*slash(.09,0,-1,.9,1.05,.26),*rip(.1,-5,-.4,1.1,.12),*push(.27,0),*slash(.26,1,1,-.9,.85,.4),*rip(.27,-2,.4,.92,.24),*el('void',.27,-9,.5)],3,-14.5,1,.7,0,cut=1,deep=.9)
  s('nyxara-mark',[('revs',.3,-5,D(pk=1,d=.4)),('hit2',.3,-5,D(p=.75)),('laser',.28,-9,D(p=.5,d=.7)),('whs',.4,-7,D(pk=1,p=.85,pan=-.5,to=.5))],2,-22,1.1,.9,0)
  s('nyxara-moon',[('revs',.3,-6,D(pk=1)),('rock',.3,-2,D(p=.8,hp=300,pan=-.4)),('rock',.38,-4,D(p=1.1,hp=500,pan=.5)),*slash(.44,0,-1,1,.65,.6),*blast(.45,-1,.75),*el('void',.45,-2,1),('rock',.55,-6,D(p=.6,pan=.6)),('rubble',.7,-11,D(p=.7,pan=-.6,lp=5000))],2,-13,2.2,1.6,0,cut=1,deep=1)
  # Vorr: lightning, rock and iron. His chain is heard as weight dragged over stone, never as rattling links
  s('vorr-bolt',[('revs',.15,-9,D(pk=1,d=.3)),('ebolt',.03,-7,D(p=1.3,hp=600,d=.14)),('crack',.17,1,D(p=1.6,hp=1400,d=.22)),('ebolt',.17,1,D(p=1.4,hp=1400,d=.35)),*blast(.17,-4,.9),*el('storm',.17,2,.6),('ebolt',.24,-5,D(p=.9,pan=-.5,d=.4))],4,-14,1.3,1)
  s('vorr-ring',[('rock',0,-5,D(p=.65,d=.3,pan=-.6)),('rock',.1,-4,D(p=.7,d=.3,pan=.6)),('rubble',0,-9,D(p=.6,d=.4,lp=4000)),('hit2',.24,-2,D(p=.75)),('ebolt',.25,-2,D(p=1.1,hp=300,d=.3,pan=-.4)),('ebolt',.38,-4,D(p=1.3,hp=400,d=.25,pan=.5)),('crack',.25,-7,D(p=1.4,hp=900,d=.2)),('rock',.52,-7,D(p=.8,d=.4)),('stone',.56,-11,D(p=.8,pan=.4))],2,-18,1.2,.8,0)
  s('vorr-burst',[('rock',.02,-6,D(p=.7,d=.25)),*blast(.15,0,.8),('rock',.13,-1,D(p=.65,pan=-.5)),('rock',.17,-3,D(p=.85,pan=.5)),('wall',.12,-10,D(pk=1,d=.2,p=.6)),('stone',.3,-9,D(p=.75,pan=.5)),('stone',.42,-12,D(p=.65,pan=-.5))],4,-14,1.5,1)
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
