// Voices, for the two moments that matter: the reveal in a summon and the ultimate. Each fighter's lines are a small file of their own, loaded when they might be needed
const Voice={b:{},src:null,row:[],
 on:()=>S.sound&&S.opt.voice!==false,
 load(id){if(!VOICED[id]||!this.on())return Promise.resolve();return once('v-'+id,async()=>{A.unlock();if(!A.ctx)throw Error('no sound yet');await RAW('v-'+id);const d=ART.v;ART.v=null;this.b[id]={};for(const k in d)this.b[id][k]=await A.ctx.decodeAudioData(Uint8Array.from(atob(d[k].split(',')[1]),c=>c.charCodeAt(0)).buffer)}).catch(()=>{})},
 // one voice at a time. The music steps back while they speak. Returns how long the line is, or 0
 say(id,k,at=0){const b=this.b[id]?.[k];if(!b||!this.on()||!A.on)return 0;this.stop();const s=A.ctx.createBufferSource(),g=A.ctx.createGain();s.buffer=b;g.gain.value=1.5;s.connect(g).connect(A.s);s.start(A.ctx.currentTime+at);this.src=s;s.onended=()=>{if(this.src===s)this.src=null};SX.duck(b.duration+at);return b.duration},
 // the voice of a cutscene: its own lines at their seconds, or else the ultimate's line near the start. t: how far the clip has already run
 clip(id,t=0){const at=VOICED[id]?.at;if(!at)return this.say(id,'ult',.35);if(!at.length)return 0;const b=this.b[id];if(!b||!this.on()||!A.on)return 0;this.stop();SX.duck(at.at(-1)+1-t);this.row=at.map((x,i)=>{const s=A.ctx.createBufferSource(),g=A.ctx.createGain(),d=b['clip'+(i+1)];if(!d||x<t)return null;s.buffer=d;g.gain.value=1.6;s.connect(g).connect(A.s);s.start(A.ctx.currentTime+x-t);return s}).filter(Boolean);return at.length},
 stop(){for(const s of[this.src,...this.row])try{s?.stop()}catch{}this.src=null;this.row=[]},
 words:(id,k)=>VOICED[id]?.[k]};
