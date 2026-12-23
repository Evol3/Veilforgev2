// The way in: the moon over the sea, the name of the game, and Press start. The first touch also lets the browser play sound.
// Pressing start cuts the moon in two and dives through it to the hub. A second press skips the dive
const LOGO='<div class="lgo" role="img" aria-label="Veilforge"><b data-t="Veilforge">Veilforge</b><i></i><p>Congratulations. You are the pull.</p></div>';
// how far into the title song its three slow hits fall, and then the whole orchestra (tools/sounds/cues.py)
const HITS=[3.7,7.39,14.78],TBEAT=60/130;
const Title={on:0,t:0,go:0,see:0,n:0,gate:0,hold:0,END:1.35,
 // browsers keep the sound off until the first touch, so the way in waits behind a closed veil for one. Where sound may play already, or is switched off, it opens by itself
 open(){this.on=1;this.t=this.go=this.see=this.n=0;this.hit=0;V.clear();Banner.stop();document.body.dataset.m='title';this.art=0;need(['nyxara']).then(()=>this.art=1);
  const b=SCENES[Math.min(S.story.at,STORY_LEN-1)],n=Object.keys(S.units).length,old=S.story.at>0||S.cleared>0||!!S.name;$('title').innerHTML=`<i class="vl"></i><i class="vl b"></i><button class="tap" data-a="start"><span>Tap to begin</span></button>${LOGO}<button class="st" data-a="start">Press start</button><p>${old?`${S.name?`Welcome back, ${esc(S.name.g)}. `:''}Chapter ${b.ch}, part ${b.j+1}. ${n} fighter${n>1?'s':''}`:'A new story'}</p>`;$('title').className='gate';$('title').hidden=false;this.gate=1;if(!A.vol()||A.ctx?.state==='running')this.begin()},
 // the song and the picture start together. If the song is late the picture waits a moment for it
 begin(){this.gate=0;this.t=0;this.hold=A.vol()?1.5:0;$('title').querySelector('.tap').remove();A.unlock();A.mode=null;A.play('title')},
 // the name of the game strikes with the second hit
 name(){if(this.n)return;this.n=1;$('title').classList.add('on');V.shake=12;V.f(K.ring,G.W*.7,400,760,760,0,BLUE,.7,{al:.22})},
 press(){if(!this.on)return;if(this.gate)return this.begin();if(this.go)return this.enter();if(!this.n)return this.name();this.go=.001;A.unlock();buzz(20);$('title').classList.add('go');A.sting('title','end');Snd.slash();V.stop=.12;V.shake=14},
 enter(){if(!this.on)return;this.on=0;$('title').hidden=true;$('title').innerHTML='';V.clear();UI.tab='home';UI.det=null;Hub.reset();document.body.dataset.m='menu';A.play(songOf('home',wearing(S,'song')));UI.render();UI.swing();Office.greet()},
 // keeps the picture on the song's own clock, unless the two are far apart
 clock(dt){const c=A.cur;if(this.hold>0){if(c?.m==='title'&&A.ctx.state==='running')this.hold=0;else{this.hold-=dt;return}}this.t+=dt;if(c?.m==='title'&&!window.__manual){const q=A.ctx.currentTime-c.t;if(Math.abs(q-this.t)<.6)this.t=q}},
 frame(dt){if(this.gate)return{};this.clock(dt);const T=this.t,W=G.W,k=this.go?(this.go+=dt):0;if(T>0&&!$('title').classList.contains('open'))$('title').classList.add('open');
  const q=clamp(k/this.END,0,1),i=ease.io(clamp(T/HITS[0],0,1)),x=W*.7,y=mix(800,400,i),r=300,all=T>HITS[2],p=all?Math.exp(-((T-HITS[2])%TBEAT)*5):0,since=T-(HITS[(all?3:T>HITS[1]?2:T>HITS[0]?1:0)-1]??-9),sky={x,y,r,glow:.4+.6*i+p*.12,hz:760/900,cloud:1,c1:[.025,.02,.09],c2:[.24,.17,.52]};
  if(k>=this.END){this.enter();return menu(dt)}
  // the hits of the song: the name, the light on the hunter, and the whole orchestra
  if(T>=HITS[0])this.name();if(this.n===1&&T>=HITS[1]){this.n=2;V.shake=8;V.f(K.ring,x,y,760,760,0,BLUE,.7,{al:.22})}if(this.n===2&&all){this.n=3;V.shake=20;V.parts(80,x,y,PALE,{v:1100,s:10,d:1.6,g:40});V.f(K.ring,x,y,1100,1100,0,BLUE,1,{al:.3})}
  V.cz=1.03+(1-i)*.07+Math.sin(T*.13)*.015+p*.004+ease.in(q)*.9;V.cx=0;V.cy=Math.sin(this.t*.21)*5;V.cam();G.sky(sky);
  if(k>.1)halves(x,y,r,4+ease.in(q)*330,{ga:1.5});else G.chunk(MOON.full[0],{x,y,r,ga:1.15});G.sky({...sky,water:1});G.q(K.glow,x,y,560,560,0,BLUE,.2);V.draw(0);
  // the hunter waits on the water. The light finds her a moment after the moon does
  if(this.art&&T>1){this.see=Math.min(1,this.see+dt*.9);const a=ease.out(this.see),l=clamp((T-HITS[0])/.5,0,1)*.35+clamp((T-HITS[1])/.4,0,1)*.65;pic('nyxara',{raw:0,x:x+(1-a)*60,y:1010+Math.sin(this.t*.8)*4,w:610,alpha:a,tint:[.35+.6*l,.35+.6*l,.5+.5*l],rim:[.4,.46,.8],flash:k?Math.max(0,.5-k*2):0});const g=k?k/.5:(T-HITS[1])/.8;if(g>0&&g<1)eyes('nyxara',{x,y:1010,w:610},Math.sin(g*3.14)*1.4)}
  motes(.5,PALE,50);if(k&&k<.45){const c=clamp(k/.4,0,1);G.q(K.glow,x,y,W*1.2,12*(1-c)+2,CUT,[1,1,1],1);G.q(K.glow,x,y,W,70*(1-c),CUT,BLUE,.9)}if(k){if(!this.hit){this.hit=1;Snd.boom();V.parts(80,x,y,PALE,{v:1300,s:11,d:1.4,g:60})}}else this.hit=0;V.draw(1);
  return{bloom:.5+q*.4,vig:1,flash:Math.max(T<.5?1-T/.5:0,k?0:Math.max(0,(all?.55:.28)-since*1.4),clamp((q-.72)*3.6,0,1)),fc:T<.5?[.02,.016,.05]:[1,1,1],blur:ease.in(q)*.3,chroma:q*.014,c:[.7,.45]}}};
