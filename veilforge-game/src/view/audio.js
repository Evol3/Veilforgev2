// Simple sounds made on the spot, kept for when the recorded ones (SX in weather.js) can't play, and the player for the recorded music.
const MUSIC=.5,LOUD=['ironmoon','arid','perimeter','pride','coldiron','frozen'];
// The last step only catches the loudest peaks. The browser's own setting squeezed everything and took the punch out of every hit
const A={ctx:null,on:true,music:true,
 unlock(){if(!this.ctx){try{const C=window.AudioContext||window.webkitAudioContext;this.ctx=new C();const c=this.ctx;this.out=c.createDynamicsCompressor();for(const[k,v]of[['threshold',-5],['knee',4],['ratio',14],['attack',.002],['release',.1]])this.out[k].value=v;this.out.connect(c.destination);this.s=c.createGain();this.s.gain.value=.75;this.s.connect(this.out);this.m=c.createGain();this.m.gain.value=this.vol();this.m.connect(this.out);const b=this.nb=c.createBuffer(1,c.sampleRate,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;this.turnOver()}catch(e){this.on=false;return}}if(this.ctx.state==='suspended')this.ctx.resume().catch(()=>{})},
 o(f,f2,d,type='sine',g=.2,at=0,to){if(!this.ctx||!this.on)return;const c=this.ctx,t=c.currentTime+at,o=c.createOscillator(),a=c.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);a.gain.setValueAtTime(.0001,t);a.gain.exponentialRampToValueAtTime(g,t+.006);a.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(a);a.connect(to||this.s);o.start(t);o.stop(t+d+.02)},
 n(d,f,g=.2,type='bandpass',at=0,f2,q=1,to){if(!this.ctx||!this.on)return;const c=this.ctx,t=c.currentTime+at,s=c.createBufferSource(),b=c.createBiquadFilter(),a=c.createGain();s.buffer=this.nb;s.loop=true;b.type=type;b.Q.value=q;b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+d);a.gain.setValueAtTime(g,t);a.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(b);b.connect(a);a.connect(to||this.s);s.start(t,Math.random()*.5);s.stop(t+d+.02)},
 // steps on a map, picking a target, an orb caught while charging (v 0 to 1), a note of the summon (f in Hz), thunder far away
 step(){this.o(260+Math.random()*60,180,.05,'triangle',.04)},aim(){this.o(700,900,.04,'triangle',.07)},orb(v){this.o(300+v*700,400+v*900,.05,'triangle',.07)},star(f,r){this.o(f*(r>2?2:1),null,.5+r*.2,'triangle',.05+r*.02);if(r>1)this.o(f/2,null,.9,'sine',.1)},far(){this.o(58,26,1.5,'sine',.22);this.n(1.3,260,.1,'lowpass',.05,50)},
 tap(){this.o(620,820,.06,'triangle',.1)},no(){this.o(180,120,.14,'square',.06)},
 S(){const p=.92+Math.random()*.16;this.n(.12,2600*p,.3,'bandpass',0,900);this.o(190*p,60,.13,'triangle',.4)},
 A(){this.n(.3,900,.3,'lowpass',0,200);this.o(520,90,.28,'sawtooth',.12)},
 B(){this.o(130,32,.5,'sine',.75);this.n(.4,500,.45,'lowpass',0,80);this.n(.08,3000,.25)},
 // the level of the music follows both switches: Sound and Music
 vol(){return this.on&&this.music?MUSIC:0},
 whoosh(){this.n(.16,700,.14,'bandpass',0,2400,2)},
 clash(){[1800,2710,3650].forEach((f,i)=>this.o(f,f*.98,.5-i*.1,'triangle',.14));this.o(160,40,.35,'sine',.6);this.n(.12,5000,.3,'highpass')},
 perfect(){this.o(880,1760,.18,'sine',.2);this.o(1320,2640,.26,'sine',.12,.04);this.n(.35,5000,.08,'highpass')},
 hurt(){this.o(150,45,.3,'sawtooth',.3);this.n(.2,900,.35,'lowpass',0,200)},
 warn(t){this.o({S:440,A:560,B:300,X:220}[t],null,.1,'square',.06);if(t==='X'){this.o(110,55,.9,'sawtooth',.2);this.o(116,58,.9,'sawtooth',.15)}},
 rise(d=1){this.o(80,900,d,'sawtooth',.1);this.n(d,300,.16,'bandpass',0,5000,1.5)},
 boom(){this.o(95,24,1.1,'sine',.95);this.n(.9,1400,.55,'lowpass',0,60);this.n(.15,5000,.3,'highpass');this.o(220,40,.5,'sawtooth',.25)},
 chime(r){const b={spark:[523],blaze:[523,659],nova:[587,740,988],eclipse:[523,659,784,1047,1319]}[r];b.forEach((f,i)=>this.o(f,null,.5+i*.12,'triangle',.13,i*.07))},
 win(){[392,523,659,784,1047].forEach((f,i)=>{this.o(f,null,.5,'sawtooth',.07,i*.1);this.o(f/2,null,.5,'triangle',.12,i*.1)})},lose(){[330,262,196,131].forEach((f,i)=>this.o(f,f*.97,.6,'triangle',.16,i*.2))},
 // Music: Rafael’s songs as loops (tools/sounds/tracks.py). core/music.js says which plays where. It is asked for by name, loads when first wanted and fades over from the last one.
 // Browsers keep sound off until the first touch. Everything is loaded before that, so the first touch starts it
 mode:null,bufs:{},cur:null,
 play(m){if(this.mode===m)return;this.mode=m;this.turnOver()},
 // a song with an opening (from) plays that once and then goes round. ready() fetches one ahead of time, sting() ends the song on a piece of its own
 ready(m){return this.q=(this.q||Promise.resolve()).then(()=>this.fetch(m))},
 async sting(m,k){const c=this.ctx,o=this.cur,b=this.bufs[m];this.mode=null;this.cur=null;if(!c)return;if(o){const t=c.currentTime;o.g.gain.cancelScheduledValues(t);o.g.gain.setTargetAtTime(0,t,.03);o.s.stop(t+.3)}const q=this.on&&await b;if(!q)return;const t=c.currentTime;const s=c.createBufferSource(),[a,l]=q.at[k];s.buffer=q.b;s.connect(this.m);s.start(t,a,l)},
 fetch(m){return this.bufs[m]||=(async()=>{await RAW('m-'+m);const d=ART.m;ART.m=null;const x=atob(d.d),u=new Uint8Array(x.length);for(let i=0;i<u.length;i++)u[i]=x.charCodeAt(i);return{b:await this.ctx.decodeAudioData(u.buffer),a:d.pad,z:d.pad+d.len,from:d.from,at:d.at}})().catch(e=>{delete this.bufs[m];console.warn('music '+e.message)})},
 async turnOver(){const c=this.ctx,m=this.mode;if(!c||!this.on||this.cur?.m===m)return;const old=this.cur;this.cur=null;if(old){const t=c.currentTime;old.g.gain.cancelScheduledValues(t);old.g.gain.setTargetAtTime(0,t,m?.25:.12);old.s.stop(t+1.6)}if(!m)return;const q=await(this.q=(this.q||Promise.resolve()).then(()=>this.fetch(m)));if(!q||this.mode!==m||this.cur)return;
  const s=c.createBufferSource(),g=c.createGain(),t=c.currentTime;s.buffer=q.b;s.loop=true;s.loopStart=q.a;s.loopEnd=q.z;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(1,t+(q.from?.004:LOUD.includes(m)?.25:1.2));s.connect(g);g.connect(this.m);s.start(t,q.from??q.a);this.cur={m,s,g,t};
  // a song is about 35 MB once it is unpacked, so only this one and the one before it stay
  this.last=[m,...(this.last||[]).filter(k=>k!==m)].slice(0,2);for(const k in this.bufs)if(!this.last.includes(k))delete this.bufs[k]}};
