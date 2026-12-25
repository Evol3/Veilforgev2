// The sound output and the player for the recorded music. The effects are recordings too: SX in weather.js plays them, sound.js says which goes where.
const MUSIC=.5,LOUD=['velum','throne','sovereign','mundus','imperium','ironmoon','arid','perimeter','pride','coldiron','frozen'];
// The last step only catches the loudest peaks. The browser's own setting squeezed everything and took the punch out of every hit
const A={ctx:null,on:true,music:true,
 unlock(){if(!this.ctx){try{const C=window.AudioContext||window.webkitAudioContext;this.ctx=new C();const c=this.ctx;this.out=c.createDynamicsCompressor();for(const[k,v]of[['threshold',-5],['knee',4],['ratio',14],['attack',.002],['release',.1]])this.out[k].value=v;this.out.connect(c.destination);this.s=c.createGain();this.s.gain.value=.75;this.s.connect(this.out);this.m=c.createGain();this.m.gain.value=this.vol();this.m.connect(this.out);this.turnOver()}catch(e){this.on=false;return}}if(this.ctx.state==='suspended')this.ctx.resume().catch(()=>{})},
 // the level of the music follows both switches: Sound and Music
 vol(){return this.on&&this.music?MUSIC:0},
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
