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
// The sound set made for these effects (tools/sounds). It loads after the first touch and is ready a moment later. Until then, and for anything it lacks, the built-in sounds play.
const SX={on:false,n:{},last:{},live:[],
 async use(v){if(!v){this.on=false;return}A.unlock();if(!A.ctx)return;if(!this.got){this.busy=1;await once('sfx',()=>RAW('sfx'));const d=ART.x;if(!d||!d['hit-spark'])return void(this.busy=0);ART.x=null;this.got=1;this.n=d;this.on=S.opt.sfx==='new';for(const k in d){d[k].b=[];for(const u of d[k].l)try{d[k].b.push(await A.ctx.decodeAudioData(Uint8Array.from(atob(u.split(',')[1]),c=>c.charCodeAt(0)).buffer))}catch{}d[k].l=0}this.busy=0}this.on=!!this.got&&S.opt.sfx==='new'},
 // plays one of a sound's versions, never the same twice running. Returns false if it can't, so the caller can fall back
 play(k,vol=1,max=0,skip=0){const n=this.n[k],c=A.ctx;if(!this.on||!A.on||!c||!n?.b?.length)return false;const t=c.currentTime;if(t-(this.last[k]??-1)<Math.max(.05,n.cd/1000))return true;this.last[k]=t;this.live=this.live.filter(x=>x>t);if(this.live.length>11)return true;const l=n.b;let i=Math.floor(Math.random()*l.length);if(l.length>1&&i===n.was)i=(i+1)%l.length;n.was=i;const s=c.createBufferSource(),g=c.createGain();s.buffer=l[i];s.playbackRate.value=l.length>1?rnd(.97,1.03):1;g.gain.value=vol*.8;if(max){g.gain.setValueAtTime(vol*.8,t+max*.7);g.gain.linearRampToValueAtTime(0,t+max)}s.connect(g);g.connect(A.s);s.start(t,skip);if(max)s.stop(t+max);this.live.push(t+Math.min(max||9,l[i].duration));return true},
 // the music steps back for the big moments
 duck(d=1.6){if(!A.m||!A.on||!A.music||!this.on)return;const g=A.m.gain,t=A.ctx.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(MUSIC*.35,t,.03);g.setTargetAtTime(MUSIC,t+d,.25)}};
const SEL={fire:'fire',water:'tide',grass:'nature',storm:'lightning',void:'void'};
const castS=id=>SX.play(SEL[byId[id].el]+'-cast'),hitS=id=>SX.play(SEL[byId[id].el]+'-hit',.8);
// Where the game asked for a built-in sound, play the new one that means the same thing
{const swap=(o,k,f)=>{const was=o[k].bind(o);o[k]=(...a)=>{const n=SX.on&&f(...a);if(n&&SX.play(...[].concat(n)))return;was(...a)}};
 swap(Snd,'charge',()=>['charge-up',.8]);swap(Snd,'slash',()=>'heavy-crescent-slash');swap(Snd,'strike',()=>'critical-hit-flash');swap(Snd,'tear',()=>'void-rift');swap(Snd,'boom',()=>'heavy-impact-burst');swap(Snd,'veil',()=>'summon-portal');swap(Snd,'omen',e=>SEL[e]+'-cast');
 swap(Snd,'card',r=>{if(r>=2&&!Score.on)SX.duck(r>2?2.6:1.4);return['reveal-spark','reveal-blaze','reveal-nova','reveal-eclipse'][Math.min(3,r)]});swap(A,'whoosh',(q=0)=>['arrow-whoosh',.7,0,q]);swap(A,'S',()=>'hit-spark');swap(A,'B',()=>'heavy-impact-burst')}
