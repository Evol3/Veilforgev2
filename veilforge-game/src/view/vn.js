// The story scenes: a painted sky, the people talking, a name plate and the words.
// Only painted people are pictured. Soren and anyone else without a painting speak by name alone, so pixel art never mixes with the story.
const VN={on:false,lines:[],i:0,ch:0,slots:[null,null],log:[],auto:false,t:0,hold:0,
 start(b,part,done){this.b=b;this.part=part;this.done=done;this.lines=linesFor(b[part],S.story.pick);this.i=-1;this.slots=[null,null];this.seen=[0,0];this.one=1;this.lit0=this.lit1=.5;this.t=0;this.can=part==='pre'?b.i<S.story.seen:b.i<S.story.at-(this.fresh?1:0);this.on=true;document.body.dataset.m='vn';$('vnt').textContent=`${b.ch}-${b.j+1} ${b.title}`;$('vsk').hidden=!this.can;$('vau').setAttribute('aria-pressed',this.auto);A.play(b.boss?'boss':'menu');if(part==='pre')this.log=[];this.next()},
 stop(){this.on=false;$('vnq').hidden=true},
 next(){const l=this.lines[++this.i];if(!l)return this.finish();if(l.ask){this.ask(l);return}this.ch=0;this.hold=0;const e=$('vnb'),u=byId[l.who];this.cur=l;
  if(u&&!u.npc){let s=this.slots.indexOf(l.who);if(s<0){s=this.slots[1]===null?1:this.slots[0]===null?0:this.seen[0]<this.seen[1]?0:1;this.slots[s]=l.who;this['in'+s]=0}this.seen[s]=this.i+1;this.talk=s}else this.talk=-1;
  e.className=l.who?'':'say';e.style.setProperty('--c',u?ELEMENTS[u.el].c:'#f4f1ea');$('vnn').textContent=u?['roll','door'].includes(l.who)?u.name:u.name.split(' ')[0]:l.who||'';$('vnx').textContent='';this.log.push([$('vnn').textContent,l.text])},
 ask(l){this.cur=null;$('vnq').innerHTML=l.opts.map(([v,t])=>`<button class="btn hot" data-a="vpick" data-v="${l.ask}:${v}">${t}</button>`).join('');$('vnq').hidden=false;$('vnx').textContent='What does Soren do?';$('vnn').textContent='';$('vnb').className='say'},
 pick(v){const[k,x]=v.split(':');keep(pickStory(S,k,x));$('vnq').hidden=true;Snd.card(1);const raw=this.b[this.part],at=raw.findIndex(l=>l.ask===k);this.lines=[...this.lines.slice(0,this.i+1),...linesFor(raw.slice(at+1),S.story.pick)];this.next()},
 tap(){if(!this.on||!this.cur)return;if(this.ch<this.cur.text.length){this.ch=1e4;$('vnx').textContent=this.cur.text;return}A.tap();this.next()},
 skip(){if(!this.can||!this.on||!this.cur)return;const a=this.lines.slice(this.i+1).findIndex(l=>l.ask);if(a>=0){this.i+=a;this.next()}else this.finish()},
 finish(){if(!this.on)return;this.on=false;$('vnq').hidden=true;this.done()},
 frame(dt){const W=G.W,b=this.b;this.t+=dt;if(this.cur&&this.on){const T=this.cur.text,o=this.ch;this.ch+=dt*46;if(o<T.length+1)$('vnx').textContent=T.slice(0,Math.floor(this.ch));else{this.hold+=dt;if(this.auto&&this.hold>1+T.length*.028&&$('modal').hidden)this.next()}}
  V.cam();scene(chPlace(b.ch),{dim:.82,z:1.2+Math.sin(this.t*.12)*.03,x:Math.sin(this.t*.09)*.012+(this.talk===1?.015:-.015)});softAir(b.air||airOf(b.bg),26);V.draw(0);
  // two can be on stage. Whoever speaks is bright, the other waits in the dark
  const two=this.slots[0]&&this.slots[1];this.one+=((two?0:1)-this.one)*Math.min(1,dt*7);for(const s of this.talk===0?[1,0]:[0,1]){const id=this.slots[s];if(!id)continue;this['in'+s]=Math.min(1,(this['in'+s]||0)+dt*3.5);const q=ease.out(this['in'+s]),me=this.talk===s;this['lit'+s]+=((me?1:.42)-this['lit'+s])*Math.min(1,dt*9);const d=this['lit'+s],x=W*mix(s?.72:.28,.5,this.one)+(1-q)*(s?200:-200);person(id,{x,fy:265,w:W*.35*(1+d*.03),alpha:q,tint:[d,d,Math.min(1,d+.05)],flip:byId[id].flip!==!!s})}
  V.draw(1);return{bloom:.2,vig:.45}}};
