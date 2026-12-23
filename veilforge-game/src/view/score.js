// The music of a summon. It follows the player: a quiet sea at first, a drum with the first cut, strings with the second, silence for the shadow,
// then the break, the dive, and a fanfare as big as whoever arrives. The parts are made by tools/sounds/pull.py and all fit each other bar for bar.
// Two sets of loops: the way in (bed, pulse, climb) and the arrival (calm, full). The ones not wanted yet play along silently, so each enters in time
const ROADIN=['bed','pulse','climb'],ARRIVE=['calm','full'];
const Score={got:null,on:0,run:null,hits:[],want:{},
 load(){return this.job||=(async()=>{A.unlock();if(!A.ctx)return null;const d=await(A.q=(A.q||Promise.resolve()).then(async()=>{await RAW('m-pull');const d=ART.m;ART.m=null;return d}));const x=atob(d.d),u=new Uint8Array(x.length);for(let i=0;i<u.length;i++)u[i]=x.charCodeAt(i);return this.got={b:await A.ctx.decodeAudioData(u.buffer),at:d.at}})().catch(e=>{this.job=null;console.warn('score '+e.message)})},
 // unpacked it is about 45 MB, so it goes when the player leaves the veil
 drop(){if(!this.on){this.got=this.job=null}},
 src(k,loop){const c=A.ctx,s=c.createBufferSource(),g=c.createGain(),[a,l]=this.got.at[k];s.buffer=this.got.b;if(loop){s.loop=true;s.loopStart=a;s.loopEnd=a+l}s.connect(g);g.connect(A.m);return{s,g,a,l}},
 // start a set of loops together. A late download joins in with whatever is wanted by then
 async set(keys,want,fade=.8,wait=0){const id=++this.on;this.want=want;this.stop(this.run,.35);this.run=null;if(!this.got)await this.load();if(!this.got||this.on!==id)return;const t=A.ctx.currentTime+.03+wait;this.t0=t;this.run=keys.map(k=>{const o=this.src(k,1);o.k=k;o.g.gain.setValueAtTime(0,t);o.g.gain.linearRampToValueAtTime(this.want[k]||0,t+fade);o.s.start(t,o.a);return o})},
 mix(want,slow=.25){this.want=want;for(const o of this.run||[]){const g=o.g.gain,t=A.ctx.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(want[o.k]||0,t,slow)}},
 stop(l,fade=.3){if(l)for(const o of l){const t=A.ctx.currentTime;o.g.gain.cancelScheduledValues(t);o.g.gain.setTargetAtTime(0,t,fade/3);try{o.s.stop(t+fade*1.6)}catch{}}},
 hit(k,v=1){if(!this.got||!this.on)return;const o=this.src(k),t=A.ctx.currentTime;o.g.gain.value=v;o.s.start(t,o.a,o.l);o.k=k;this.hits=this.hits.filter(h=>h.end>t);o.end=t+o.l;this.hits.push(o)},
 // a tap can hurry the film along: what was still ringing makes way
 clear(fade=.25){this.stop(this.hits,fade);this.hits=[]},
 end(fade=.8){if(!this.on)return;this.on=0;this.want={};this.stop(this.run,fade);this.clear(fade);this.run=null},
 begin(){this.set(ROADIN,{bed:1});this.arr=0},
 cut(n){this.hit('cut'+n,.9);this.mix(n<2?{bed:1,pulse:.95}:n<3?{bed:1,pulse:1,climb:.9}:{bed:.5},n<3?.12:.08)},
 lead(){this.mix({},.2);this.hit('lead',.7)},
 crack(){this.clear(.05);this.mix({},.03);this.hit('break')},
 // whoever comes: r is 0 R to 4 LR. The full band only plays for SSR and better, and its first bar lands on the last chord of the fanfare
 arrive(r){this.arr=1;this.clear(.2);this.hit(['ssr','ssr','ssr','ur','lr'][r],[.3,.45,.85,.95,1][r]);this.set(ARRIVE,r>=2?{calm:.75,full:.8}:{calm:.9},.15,[0,0,0,1.6,2.3][r])},
 // 1 on the beat, falling to 0 before the next: the gate breathes with it. Without music it is always 0
 beat(){if(!this.run||!this.on||!A.vol())return 0;const q=A.ctx.currentTime-this.t0;return q<0?0:Math.exp(-(q%(120/104))*5)},
 // the film of the next fighter: the band steps back and lets the picture speak
 hush(){if(this.arr)this.mix({calm:.6,full:.12},.18)},
 moon(){this.clear(.2);this.mix({},.15);this.hit('moon')},
 // the results screen keeps the tune, softly
 rest(r){if(!this.on)return;this.clear(.6);if(!this.arr)this.arrive(r);else this.mix(r>=2?{calm:.8,full:.3}:{calm:.85},.7)},
 // the stars of the dive climb a scale, rarer ones higher and longer
 star(i,r){Snd.g(()=>{const f=293.66*2**([0,2,4,7,9,12,14,16,19,21][i%10]/12);A.o(f*(r>2?2:1),null,.5+r*.2,'triangle',.07+r*.025);A.o(f*3.01,null,.35+r*.15,'sine',.02+r*.012);if(r>1)A.o(f/2,null,.9,'sine',.12)})}};
// any song that starts takes over from the score
{const play=A.play.bind(A);A.play=m=>{Score.end();play(m)}}
