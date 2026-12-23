// The way in: the moon over the sea, the name of the game, and Press start. The first touch also lets the browser play sound.
// Pressing start cuts the moon in two and dives through it to the hub. A second press skips the dive
const LOGO='<div class="lgo" role="img" aria-label="Veilforge"><b data-t="Veilforge">Veilforge</b><i></i><p>Congratulations. You are the pull.</p></div>';
const Title={on:0,t:0,go:0,see:0,END:1.35,
 open(){this.on=1;this.t=this.go=this.see=0;V.clear();Banner.stop();document.body.dataset.m='title';this.art=0;need(['nyxara']).then(()=>this.art=1);
  const b=SCENES[Math.min(S.story.at,STORY_LEN-1)],n=Object.keys(S.units).length,old=S.story.at>0||S.cleared>0||!!S.name;$('title').innerHTML=`${LOGO}<button data-a="start">Press start</button><p>${old?`${S.name?`Welcome back, ${esc(S.name.g)}. `:''}Chapter ${b.ch}, part ${b.j+1}. ${n} fighter${n>1?'s':''}`:'A new story'}</p>`;$('title').className='';$('title').hidden=false;A.play('shrine')},
 press(){if(!this.on)return;if(this.go)return this.enter();this.go=.001;A.unlock();buzz(20);$('title').className='go';A.play(songOf('home',wearing(S,'song')));Snd.slash();Snd.theme();V.stop=.12;V.shake=14},
 enter(){if(!this.on)return;this.on=0;$('title').hidden=true;$('title').innerHTML='';V.clear();UI.tab='home';UI.det=null;Hub.reset();document.body.dataset.m='menu';UI.render();UI.swing();Office.greet()},
 frame(dt){this.t+=dt;const W=G.W,k=this.go?(this.go+=dt):0,q=clamp(k/this.END,0,1),i=ease.out(clamp(this.t/1.6,0,1)),x=W*.7,y=mix(620,400,i),r=300,sky={x,y,r,glow:.55+.45*i,hz:760/900,cloud:1,c1:[.025,.02,.09],c2:[.24,.17,.52]};
  if(k>=this.END){this.enter();return menu(dt)}
  V.cz=1.03+Math.sin(this.t*.13)*.015+ease.in(q)*.9;V.cx=0;V.cy=Math.sin(this.t*.21)*5;V.cam();G.sky(sky);
  if(k>.1)halves(x,y,r,4+ease.in(q)*330,{ga:1.5});else G.chunk(MOON.full[0],{x,y,r,ga:1.15});G.sky({...sky,water:1});G.q(K.glow,x,y,560,560,0,BLUE,.2);V.draw(0);
  // the hunter waits on the water. The light finds her a moment after the moon does
  if(this.art){this.see=Math.min(1,this.see+dt*.9);const a=ease.out(this.see),l=clamp((this.t-1)/1.6,0,1);pic('nyxara',{raw:0,x:x+(1-a)*60,y:1010+Math.sin(this.t*.8)*4,w:610,alpha:a,tint:[.35+.6*l,.35+.6*l,.5+.5*l],rim:[.4,.46,.8],flash:k?Math.max(0,.5-k*2):0});if(k&&k<.5)eyes('nyxara',{x,y:1010,w:610},Math.sin(k/.5*3.14)*1.4)}
  motes(.5,PALE,50);if(k&&k<.45){const c=clamp(k/.4,0,1);G.q(K.glow,x,y,W*1.2,12*(1-c)+2,CUT,[1,1,1],1);G.q(K.glow,x,y,W,70*(1-c),CUT,BLUE,.9)}if(k){if(!this.hit){this.hit=1;Snd.boom();V.parts(80,x,y,PALE,{v:1300,s:11,d:1.4,g:60})}}else this.hit=0;V.draw(1);
  return{bloom:.5+q*.4,vig:1,flash:Math.max(this.t<.6?1-this.t/.6:0,clamp((q-.72)*3.6,0,1)),fc:this.t<.6?[.02,.016,.05]:[1,1,1],blur:ease.in(q)*.3,chroma:q*.014,c:[.7,.45]}}};
