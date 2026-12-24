// Which recording goes with which moment. Every name on the right is a sound of tools/sounds/real.py. A sound that isn't there yet stays silent: nothing is ever made up in code
const cue=(k,vol=1,max=0,skip=0,rate=1)=>SX.play(k,vol,max,skip,rate);
// buttons that close or go back, and buttons that open something: they sound a little different from a plain tap
const SHUTS=new Set('shut leave back quit'.split(' ')),OPENERS=new Set('rates poprate more credits gift stars menu gems refill bag camp mapkey fhelp fshop rhelp rbook rbl roffer ptitles pfav rkadd ord lka vlog det mail1 maplist'.split(' '));
Object.assign(A,{btn:'',
 tap(){cue(OPENERS.has(this.btn)?'ui-open':SHUTS.has(this.btn)?'ui-back':this.btn==='opt'?'ui-toggle':this.btn==='act'?'ui-card':'ui-tap')},
 no(){cue('ui-no')},S(){cue('hit-spark')},A(){cue('heavy-hit')},B(){cue('heavy-impact-burst')},clash(){cue('clash')},perfect(){cue('perfect')},hurt(){cue('hurt')},boom(){cue('big-boom')},win(){cue('win')},lose(){cue('lose')},step(){cue('ui-step')},aim(){cue('ui-aim')},far(){cue('thunder-far')},
 whoosh(q=0){cue('arrow-whoosh',1,0,q)},warn(t){cue('warn-'+t)},orb(v){cue('orb',.8,0,0,.8+v*.7)},star(f,r){cue('star-note',.5+r*.17,0,0,f/1318.5)}});
const Snd={charge(){cue('charge-up',.8)},slash(){cue('heavy-crescent-slash')},strike(){cue('critical-hit-flash')},tear(){cue('void-rift')},boom(){cue('big-boom')},veil(){cue('summon-portal')},hush(){cue('hush')},rise(){cue('rise')},bell(){cue('temple-bell')},glint(){cue('glint')},fall(){cue('fall')},
 omen(e){cue(SEL[e]+'-cast')},heart(b){cue(b?'heart-b':'heart-a')},
 // somebody steps out of the veil: r is 0 for R up to 3 for UR and LR. Only for summons
 reveal(r){if(r>=2&&!Score.on)SX.duck(r>2?2.6:1.4);cue(['reveal-spark','reveal-blaze','reveal-nova','reveal-eclipse'][Math.min(3,r)])},
 // an ability card thrown into a fight
 thrown(r){cue(r>=2?'card-slam':'card-throw')},
 // what the menus do: claim, buy, level, rank-up, forge, melt, unlock, drink, set-out, ui-equip, ui-place, ui-choose, ui-page
 ui(k){cue(k)}};
