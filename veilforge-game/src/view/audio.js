// All sound is synthesised, so there are no audio files to load.
const A={ctx:null,on:true,music:true,
 unlock(){if(!this.ctx){try{const C=window.AudioContext||window.webkitAudioContext;this.ctx=new C();const c=this.ctx;this.out=c.createDynamicsCompressor();this.out.connect(c.destination);this.s=c.createGain();this.s.gain.value=.75;this.s.connect(this.out);this.m=c.createGain();this.m.gain.value=this.music?.26:0;this.m.connect(this.out);const b=this.nb=c.createBuffer(1,c.sampleRate,c.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}catch(e){this.on=false;return}}if(this.ctx.state==='suspended')this.ctx.resume().catch(()=>{})},
 o(f,f2,d,type='sine',g=.2,at=0,to){if(!this.ctx||!this.on)return;const c=this.ctx,t=c.currentTime+at,o=c.createOscillator(),a=c.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);a.gain.setValueAtTime(.0001,t);a.gain.exponentialRampToValueAtTime(g,t+.006);a.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(a);a.connect(to||this.s);o.start(t);o.stop(t+d+.02)},
 n(d,f,g=.2,type='bandpass',at=0,f2,q=1,to){if(!this.ctx||!this.on)return;const c=this.ctx,t=c.currentTime+at,s=c.createBufferSource(),b=c.createBiquadFilter(),a=c.createGain();s.buffer=this.nb;s.loop=true;b.type=type;b.Q.value=q;b.frequency.setValueAtTime(f,t);if(f2)b.frequency.exponentialRampToValueAtTime(f2,t+d);a.gain.setValueAtTime(g,t);a.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(b);b.connect(a);a.connect(to||this.s);s.start(t,Math.random()*.5);s.stop(t+d+.02)},
 tap(){this.o(620,820,.06,'triangle',.1)},no(){this.o(180,120,.14,'square',.06)},
 S(){const p=.92+Math.random()*.16;this.n(.12,2600*p,.3,'bandpass',0,900);this.o(190*p,60,.13,'triangle',.4)},
 A(){this.n(.3,900,.3,'lowpass',0,200);this.o(520,90,.28,'sawtooth',.12)},
 B(){this.o(130,32,.5,'sine',.75);this.n(.4,500,.45,'lowpass',0,80);this.n(.08,3000,.25)},
 whoosh(){this.n(.16,700,.14,'bandpass',0,2400,2)},
 clash(){[1800,2710,3650].forEach((f,i)=>this.o(f,f*.98,.5-i*.1,'triangle',.14));this.o(160,40,.35,'sine',.6);this.n(.12,5000,.3,'highpass')},
 perfect(){this.o(880,1760,.18,'sine',.2);this.o(1320,2640,.26,'sine',.12,.04);this.n(.35,5000,.08,'highpass')},
 hurt(){this.o(150,45,.3,'sawtooth',.3);this.n(.2,900,.35,'lowpass',0,200)},
 warn(t){this.o({S:440,A:560,B:300,X:220}[t],null,.1,'square',.06);if(t==='X'){this.o(110,55,.9,'sawtooth',.2);this.o(116,58,.9,'sawtooth',.15)}},
 rise(d=1){this.o(80,900,d,'sawtooth',.1);this.n(d,300,.16,'bandpass',0,5000,1.5)},
 boom(){this.o(95,24,1.1,'sine',.95);this.n(.9,1400,.55,'lowpass',0,60);this.n(.15,5000,.3,'highpass');this.o(220,40,.5,'sawtooth',.25)},
 chime(r){const b={spark:[523],blaze:[523,659],nova:[587,740,988],eclipse:[523,659,784,1047,1319]}[r];b.forEach((f,i)=>this.o(f,null,.5+i*.12,'triangle',.13,i*.07))},
 win(){[392,523,659,784,1047].forEach((f,i)=>{this.o(f,null,.5,'sawtooth',.07,i*.1);this.o(f/2,null,.5,'triangle',.12,i*.1)})},lose(){[330,262,196,131].forEach((f,i)=>this.o(f,f*.97,.6,'triangle',.16,i*.2))},
 mode:null,step:0,next:0,
 play(m){if(this.mode===m)return;this.mode=m;this.step=0;if(this.ctx)this.next=this.ctx.currentTime+.08},
 tick(){const c=this.ctx;if(!c||!this.on||!this.music||!this.mode||c.state!=='running')return;if(this.next<c.currentTime-.3)this.next=c.currentTime+.05;const M={fight:{b:152,r:[0,0,-4,-2]},boss:{b:168,r:[0,1,-4,-1]},menu:{b:84,r:[0,-4,-7,-2]}}[this.mode],d=60/M.b/4;
  while(this.next<c.currentTime+.12){const s=this.step++,a=this.next-c.currentTime,k=s%16,bar=Math.floor(s/16)%4,root=55*Math.pow(2,M.r[bar]/12),N=n=>root*Math.pow(2,n/12),m=this.m;this.next+=d;
   if(this.mode==='menu'){if(k===0){[0,7,12,15].forEach(n=>this.o(N(n)*2,null,d*15,'triangle',.07,a,m));this.o(root,null,d*14,'sine',.25,a,m)}if([0,3,6,10,12].includes(k))this.o(N([24,27,31,34,36][(s*7)%5]),null,.9,'sine',.08,a,m);continue}
   if([0,6,10].includes(k)||(this.mode==='boss'&&k===3))this.o(140,38,.2,'sine',.9,a,m);if(k===4||k===12){this.n(.16,1900,.5,'bandpass',a,null,.8,m);this.o(210,120,.1,'triangle',.3,a,m)}if(k%2===0)this.n(.035,8000,.16,'highpass',a,null,1,m);
   if(k%2===0||k===7||k===15)this.o(N([0,0,12,0,0,10,0,7][Math.floor(k/2)%8]),null,d*1.5,'sawtooth',.26,a,m);
   const mel=[[24,0,27,0,31,0,0,29,27,0,24,0,22,0,24,0],[24,0,27,0,31,0,0,34,36,0,34,0,31,0,27,0]][bar%2][k];if(mel)this.o(N(mel),null,d*1.8,'square',.08,a,m)}}
};
