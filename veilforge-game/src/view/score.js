// The music of a summon, cut from Rafael's songs by tools/sounds/cues.py. Every piece begins on a downbeat, so the song's own hit lands on the player's cut:
// a hush while the gate waits, a step up with the first cut and another with the second, the last chord dying away behind the shadow,
// then the top of the song as the veil breaks. SSR, UR and LR fighters each have an entrance of their own
const BEAT={lr:60/130},SAME={calm:'one'};
const Score={got:null,on:0,run:null,hits:[],
 load(){return this.job||=(async()=>{A.unlock();if(!A.ctx)return null;const d=await(A.q=(A.q||Promise.resolve()).then(async()=>{await RAW('m-pull');const d=ART.m;ART.m=null;return d}));const x=atob(d.d),u=new Uint8Array(x.length);for(let i=0;i<u.length;i++)u[i]=x.charCodeAt(i);return this.got={b:await A.ctx.decodeAudioData(u.buffer),at:d.at}})().catch(e=>{this.job=null;console.warn('score '+e.message)})},
 // unpacked it is about 50 MB, so it goes when the player leaves the veil
 drop(){if(!this.on){this.got=this.job=null}},
 src(k,loop){const c=A.ctx,s=c.createBufferSource(),g=c.createGain(),[a,l]=this.got.at[SAME[k]||k];s.buffer=this.got.b;if(loop){s.loop=true;s.loopStart=a;s.loopEnd=a+l}s.connect(g);g.connect(A.m);return{s,g,a,l,k}},
 // go over to another part of the song, at once and from its first beat. A late download starts with whatever is wanted by then
 async go(k,v=1,fade=.004){const id=++this.on;this.part=k;this.v=v;this.stop(this.run,.07);this.run=null;if(!this.got)await this.load();if(!this.got||this.on!==id)return;const o=this.src(k,1),t=A.ctx.currentTime+.005;o.g.gain.setValueAtTime(0,t);o.g.gain.linearRampToValueAtTime(this.v,t+fade);o.s.start(t,o.a);this.t0=t;this.run=o},
 mix(v,slow=.2){this.v=v;if(this.run){const g=this.run.g.gain,t=A.ctx.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(v,t,slow)}},
 stop(o,fade=.3){if(!o)return;const t=A.ctx.currentTime;o.g.gain.cancelScheduledValues(t);o.g.gain.setTargetAtTime(0,t,fade/3);try{o.s.stop(t+fade*1.6)}catch{}},
 // silence, but the film still owns the music
 quiet(fade=.07){this.on++;this.part='';this.stop(this.run,fade);this.run=null},
 hit(k,v=1){if(!this.got||!this.on)return;const o=this.src(k),t=A.ctx.currentTime;o.g.gain.value=v;o.s.start(t,o.a,o.l);this.hits=this.hits.filter(h=>h.end>t);o.end=t+o.l;this.hits.push(o)},
 // a tap can hurry the film along: what was still ringing makes way
 clear(fade=.25){for(const o of this.hits)this.stop(o,fade);this.hits=[]},
 end(fade=.8){if(!this.on)return;this.on=0;this.part='';this.stop(this.run,fade);this.clear(fade);this.run=null},
 begin(){this.arr=0;this.go('bed',1,.5)},
 cut(n){if(n<3)this.go(n<2?'one':'two');else{this.quiet();this.hit('stop')}},
 lead(){this.quiet(.2);this.clear(.3);this.hit('lead')},
 crack(){this.clear(.05);this.go('full')},
 // whoever comes: r is 0 R to 4 LR. The same entrance never starts twice in a row, it only comes back up
 arrive(r){this.arr=1;this.clear(.2);const k=['calm','calm','ssr','ur','lr'][r];if(this.part===k)this.mix(1,.06);else this.go(k)},
 // 1 on the beat, falling to 0 before the next: the gate breathes with it. Without music it is always 0
 beat(){if(!this.run||!A.vol())return 0;const q=A.ctx.currentTime-this.t0;return q<0?0:Math.exp(-(q%(BEAT[this.part]||.483))*5)},
 // the film of the next fighter: the music steps back and lets the picture speak
 hush(){if(this.arr)this.mix(.35,.18)},
 moon(){this.quiet(.15);this.clear(.2);this.hit('moon')},
 // the results screen keeps the tune, softly
 rest(r){if(!this.on)return;this.clear(.6);if(!this.arr)this.arrive(r);this.mix(r>=2?.6:.8,.7)},
 // the stars of the dive climb a scale that belongs to the song, rarer ones higher and longer
 star(i,r){Snd.g(()=>{const f=329.63*2**([0,3,5,7,10,12,15,17,19,22][i%10]/12);A.o(f*(r>2?2:1),null,.5+r*.2,'triangle',.05+r*.02);if(r>1)A.o(f/2,null,.9,'sine',.1)})}};
// any song that starts takes over from the score
{const play=A.play.bind(A);A.play=m=>{Score.end();play(m)}}
