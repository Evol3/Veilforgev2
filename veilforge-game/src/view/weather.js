// Weather and small living things on screen. Battles use the drawn pixel loops from x-air.js. Painted screens (hub, story) use soft shapes, so the two styles never mix.
const AIR={ash:['ash-fall','ember-mote'],snow:['snowfall-frost','snowflake'],rain:['rain'],ember:['festival-lantern-sparks','ember-mote'],void:['void-wisps','rift-mote'],petal:['festival-lantern-sparks','ink-petal']};
// the mood that goes with a fighter: by element, except the two who bring winter
const airOf=id=>['ylva','shizuku'].includes(id)?'snow':{fire:'ember',water:'rain',grass:'petal',storm:'rain',void:'void'}[byId[id].el];
const hsh=n=>{const v=Math.sin(n*127.1)*43758.5453;return v-Math.floor(v)},wrap=(v,m)=>((v%m)+m)%m,calm=()=>S.opt.gfx==='save'||reduced;
// front is the thin layer in front of the fighters
function air(k,front){const a=AIR[k],j=XF[a?.[0]],W=G.W;if(!j||front&&calm())return;const s=front?3.6:2.3,w=j.w*s,h=j.h*s,off=front?wrap(G.T*-14,w):0;
 for(let x=-off+w/2;x<W+w/2;x+=w)for(let y=h/2;y<900+h/2;y+=h)drawX(a[0],G.T+(front?1.3:0),x,y,s,{alpha:front?.14:.5});
 // a few bigger pieces drift through, placed by the clock so nothing has to be remembered
 const p=a[1],up=k==='ember'||k==='void'||k==='ash';if(p&&!front)for(let i=0;i<9;i++){const v=18+hsh(i)*26,y=wrap(hsh(i+9)*960+(up?-1:1)*G.T*v,960)-30,x=wrap(hsh(i+20)*W+Math.sin(G.T*.5+i)*40+G.T*(k==='petal'?16:5),W);drawX(p,G.T+i*.37,x,y,1.5+hsh(i+3)*1.1,{alpha:.8})}}
const HAZE={ash:{c:[.75,.7,.78],v:38,s:4,sw:26,al:.4},snow:{c:[.85,.94,1],v:52,s:5.5,sw:34,al:.6},rain:{c:[.6,.78,1],v:900,s:2,l:30,al:.22},ember:{c:[1,.6,.25],v:-46,s:5.5,sw:24,al:.8},void:{c:[.72,.5,1],v:-26,s:6.5,sw:40,al:.7},petal:{c:[1,.66,.8],v:44,s:7,sw:60,al:.6,petal:1}};
function softAir(k,n=34){const o=HAZE[k],W=G.W,t=G.T;if(!o)return;if(calm())n>>=1;for(let i=0;i<n;i++){const d=.5+hsh(i+50)*.8,y=wrap(hsh(i)*980+t*o.v*d,980)-40,x=wrap(hsh(i+99)*W+(o.sw?Math.sin(t*.6*d+i*2)*o.sw:-t*60*d)+t*6,W+40)-20,tw=o.l?1:.6+.4*Math.sin(t*1.7+i*3);
 if(o.l)G.q(K.glow,x,y,o.s,o.l*d,.07,o.c,o.al*d);else if(o.petal)G.q(K.petal,x,y,o.s*d,o.s*1.6*d,t*.8*d+i,o.c,o.al*d,.2,0,0);else G.q(K.glow,x,y,o.s*d*1.5,o.s*d*1.5,0,o.c,o.al*d*tw)}}
// Vibration, only when the player wants it
const buzz=p=>{if(S.opt.buzz)try{navigator.vibrate?.(p)}catch{}};
// The sound effects: real recordings, laid over each other by tools/sounds/real.py. They unpack before the first touch where the browser allows it
const SX={on:false,n:{},last:{},live:[],
 async use(v){if(!v){this.on=false;return}A.unlock();if(!A.ctx)return;if(!this.got&&!this.busy){this.busy=1;try{const d={};for(let i=1;i<9;i++){await RAW('sfx-'+i);Object.assign(d,ART.x);ART.x=null}if(d?.['hit-spark']){ART.x=null;this.got=1;this.n=d;
  // the small sounds first: they are the ones wanted straight away
  const l=Object.keys(d).sort((a,b)=>d[a].l[0].length-d[b].l[0].length);for(const k of l)d[k].b=[];this.on=S.opt.sfx==='new';for(let i=0;i<l.length;i+=6)await Promise.all(l.slice(i,i+6).map(async k=>{for(const u of d[k].l)try{d[k].b.push(await A.ctx.decodeAudioData(Uint8Array.from(atob(u.split(',')[1]),c=>c.charCodeAt(0)).buffer))}catch{}d[k].l=0}))}}finally{this.busy=0}}this.on=!!this.got&&S.opt.sfx==='new'},
 // plays one of a sound's versions, never the same twice running. Returns false if it can't, so the caller can fall back
 play(k,vol=1,max=0,skip=0,rate=1){k=this.name(k);const n=this.n[k],c=A.ctx;if(!this.on||!A.on||!c||!n)return false;if(!n.b?.length)return true;const t=c.currentTime;if(t-(this.last[k]??-1)<Math.max(.04,n.cd/1000))return true;this.last[k]=t;this.live=this.live.filter(x=>x>t);if(this.live.length>13)return true;const l=n.b;let i=Math.floor(Math.random()*l.length);if(l.length>1&&i===n.was)i=(i+1)%l.length;n.was=i;const s=c.createBufferSource(),g=c.createGain();s.buffer=l[i];s.playbackRate.value=rate*(l.length>1?rnd(.96,1.04):1);g.gain.value=vol*1.3;if(max){g.gain.setValueAtTime(vol*1.3,t+max*.7);g.gain.linearRampToValueAtTime(0,t+max)}s.connect(g);const w=c.createStereoPanner?.();if(w){w.pan.value=l[i].duration<1?rnd(-.22,.22):0;g.connect(w).connect(A.s)}else g.connect(A.s);s.start(t,skip);if(max)s.stop(t+max);this.live.push(t+Math.min(max||9,l[i].duration/rate));return true},
 // the sound that goes with an effect. A fighter's own effect sounds like their weapon, their skill or their element
 name(k){if(this.n[k]||!k)return k;if(FXSND[k])return FXSND[k];return this.own[k]||k},
 own:{},
 // the music steps back for the big moments
 duck(d=1.6){if(!A.m||!A.on||!A.music||!this.on)return;const g=A.m.gain,t=A.ctx.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(MUSIC*.35,t,.03);g.setTargetAtTime(MUSIC,t+d,.25)}};
// the blow of each kind of weapon, and what the drawn weapon marks sound like
const WSND={heavy:'heavy-hit',blade:'blade-hit',spear:'blade-hit',dagger:'double-x-slash',chain:'chain-hit',ranged:'arrow-hit',focus:'magic-hit'},
 FXSND={'anchor-chain-slam':'chain-hit','boomerang-blade-return':'arrow-whoosh','boomerang-blade-throw':'blade-hit','broadsword-and-buckler':'blade-hit','chain-flail-crack':'chain-hit','claw-rake':'claw-hit','cleaver-chop':'heavy-hit','compass-knife-and-map-glyph':'blade-hit','dual-blade-flurry':'double-x-slash','fist-palm-strike':'hit-spark','greatsword-cleave':'heavy-crescent-slash','hammer-smash-steam':'heavy-hit','harpoon-chain-throw':'chain-hit','hook-sword-rip':'claw-hit','katana-slash':'blade-hit','lance-charge':'heavy-hit','lantern-staff-pulse':'magic-hit','longbow-shot':'arrow-hit','rapier-thrust':'blade-hit','rifle-shot':'shot','scythe-reap':'heavy-crescent-slash','spear-thrust':'blade-hit','staff-cast':'magic-hit','syringe-lance-jab':'arrow-hit','tower-shield-bash':'clash','war-fan-sweep':'heavy-crescent-slash','whip-sword-lash':'double-x-slash',
 'screen-cut':'heavy-crescent-slash','boss-aura-rift':'void-cast','enemy-dissolve-ash':'ash-away','stage-entry-rift':'summon-portal','atk-up':'buff-power-up',burn:'fire-cast',frozen:'ice-cast','guard-break':'armour-break','heal-sparkle':'light-cast','level-up':'reveal-blaze','star-up':'reveal-blaze','riptide-mark':'tide-cast','mo-crater':'heavy-impact-burst','aoi-slam':'heavy-impact-burst','ginka-slam':'heavy-impact-burst','ginka-cross':'ginka-rip','aoi-aura':'fire-cast','ginka-aura':'wolf-growl'};
for(const id in KITFX){const o=KITFX[id],e=byId[id].el;if(o.b)SX.own[o.b]=WSND[TYPE_OF[id]]||'blade-hit';if(o.s)SX.own[o.s]={fire:'fire-burst',water:'tide-hit',grass:'nature-thorn-bloom',storm:'lightning-strike',void:'void-hit'}[e];if(o.u)SX.own[o.u]={...SPELL,water:'ice-shard-burst'}[e];if(o.c)SX.own[o.c]='charge-up'}
const SEL={fire:'fire',water:'tide',grass:'nature',storm:'lightning',void:'void'};
const castS=id=>SX.play(SEL[byId[id].el]+'-cast'),hitS=id=>SX.play(SEL[byId[id].el]+'-hit',.5);
// Where the game asks for a built-in sound, play the recorded one that means the same thing. While they are still unpacking it stays quiet
{const swap=(o,k,f)=>{const was=o[k].bind(o);o[k]=(...a)=>{const n=SX.on&&f(...a);if(n&&SX.play(...[].concat(n))||SX.busy)return;was(...a)}},same=(o,l)=>{for(const k in l)swap(o,k,()=>l[k])};
 same(Snd,{charge:['charge-up',.8],slash:'heavy-crescent-slash',strike:'critical-hit-flash',tear:'void-rift',boom:'big-boom',veil:'summon-portal',hush:'hush',rise:'rise',bell:'temple-bell',glint:'glint',fall:'fall'});
 swap(Snd,'omen',e=>SEL[e]+'-cast');swap(Snd,'heart',b=>b?'heart-b':'heart-a');
 swap(Snd,'card',r=>{if(r>=2&&!Score.on)SX.duck(r>2?2.6:1.4);return['reveal-spark','reveal-blaze','reveal-nova','reveal-eclipse'][Math.min(3,r)]});
 same(A,{tap:'ui-tap',no:'ui-no',S:'hit-spark',A:'heavy-hit',B:'heavy-impact-burst',clash:'clash',perfect:'perfect',hurt:'hurt',boom:'big-boom',win:'win',lose:'lose',step:'ui-step',aim:'ui-aim',far:'thunder-far'});
 swap(A,'whoosh',(q=0)=>['arrow-whoosh',1,0,q]);swap(A,'warn',t=>'warn-'+t);swap(A,'rise',()=>['charge-up',.7]);swap(A,'orb',v=>['orb',.8,0,0,.8+v*.7]);swap(A,'star',(f,r)=>['star-note',.5+r*.17,0,0,f/1318.5])}
