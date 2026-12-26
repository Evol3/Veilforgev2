// What the Spire Drake throws: a stream of fire from its jaw, and splinters of its own glass wings. All drawn by the machine, so it costs no download.
// Its mouth, chest and wings, times its size, are measured from its feet on the pictures art/motion/drake-film.json picks. It looks left in a fight
const GLASS=[[.15,.85,.95],[.55,.35,.85],[1,.5,.15],[.3,.95,.8]];
const Drake={jet:null,
 spot(u,a,b){const[x,y]=F.pos(u),v=F.v[u.k],s=F.size(u)*FILMS.drake.z;return[x+v.dx-s*a,y+v.dy-s*b]},mouth(u){return this.spot(u,25.2,31.5)},chest(u){return this.spot(u,8.6,28)},wing(u){const[x,y]=F.pos(u),s=F.size(u)*FILMS.drake.z;return[x+s*rnd(-55,55),y-s*rnd(22,48)]},
 // throws its head back and roars. Its jaw opens .3 seconds in, and the air shakes for as long as the wings stand wide
 async roar(u){const id=F.id,s=F.size(u);F.play(u,'aura');F.v[u.k].roar=1;/* no bar over its head meanwhile */document.body.dataset.roar=1;await F.wait(.3);if(id!==F.id)return;cue('kael-dragon');buzz([40,30,120]);for(let i=0;i<6;i++){const[x,y]=this.spot(u,9.5,48);V.shake=Math.max(V.shake,i?15:26);V.f(K.ring,x,y,s*(110+i*8),s*(110+i*8),0,i%2?[1,.75,.45]:[1,.42,.08],.55,{al:.55});if(!reduced){const[a,b]=this.wing(u);V.parts(7,a,b,GLASS[i%4],{k:K.shard,v:420,g:500,d:.9,s:15,r:120});V.parts(6,x,y,[1,.5,.15],{v:520,g:-120,s:8,d:.8})}await F.wait(.18);if(id!==F.id)return}await F.wait(.3);if(id===F.id)delete document.body.dataset.roar},
 // an: which move, lead: seconds until it lands
 act(u,an,lead,foes){if(an==='cast'){this.jet={u,to:foes[0],t:-Math.max(0,lead-.16),d:.68};Deep.surge=.5}
  if(an==='cast2')Deep.surge=.5;if(an==='cast2')for(let i=0;i<(reduced?12:46);i++){const f=foes[i%foes.length],[a,b]=this.wing(u),[x,y]=F.mid(f),d=rnd(.13,.24),w=Math.max(0,lead-d+rnd(0,.2)),q=GLASS[i%4];V.f(K.shard,a,b,rnd(16,44),rnd(9,24),rnd(0,6),q,d,{vx:(x+rnd(-80,80)-a)/d,vy:(y+rnd(-110,130)-b)/d,delay:w,add:.35});V.f(K.glow,a,b,rnd(26,46),5,Math.atan2(y-b,x-a),q,d,{vx:(x-a)/d,vy:(y-b)/d,delay:w,al:.5})}},
 draw(dt){const j=this.jet;if(!j)return;j.t+=dt;if(j.t>j.d||j.u.hp<=0){this.jet=null;return}const[x,y]=this.mouth(j.u),t=Math.max(0,j.t),el=[1,.42,.08];if(j.t<0){const q=clamp(1+j.t/.55,0,1),[a,b]=this.chest(j.u);G.q(K.glow,a,b,70+90*q,60+80*q,0,el,.75*q);return}
  const[tx,ty0]=F.mid(j.to),ty=ty0+40,k=clamp(t/.14,0,1)*clamp((j.d-t)/.16,0,1),L=Math.hypot(tx-x,ty-y),a=Math.atan2(ty-y,tx-x),go=ease.out(clamp(t/.14,0,1));
  G.q(K.glow,x,y,150,110,a,el,.9*k);G.q(K.glow,(x+tx)/2,(y+ty)/2,L*.62*go,120,a,el,.42*k);
  // tongues that race along the stream and grow on the way
  for(let i=0;i<26;i++){const q=wrap(t*2.6+hsh(i+3),1);if(q>go)continue;const w=26+q*92,o=(hsh(i+40)-.5)*q*130,X=x+(tx-x)*q-Math.sin(a)*o,Y=y+(ty-y)*q+Math.cos(a)*o+Math.sin(t*22+i)*8*q;G.q(K.flame,X,Y,w*1.2,w,a+1.57,i%3?el:[1,.68,.2],.8*k,q*.55,i*1.7,.55)}
  G.q(K.glow,x+(tx-x)*.3*go,y+(ty-y)*.3*go,L*.33*go,20,a,[1,.86,.5],.95*k);
  if(go===1){V.parts(1.4,tx,ty,[1,.6,.2],{k:K.glow,v:560,g:-240,s:9,d:.9,tb:300,r:50});V.shake=Math.max(V.shake,7);if(!this.lt||this.lt<G.T-.12){this.lt=G.T;Deep.light(tx,ty,el,1)}}},
 // fire and glass out of the ground, under whoever is hit
 crash(x,y){V.x('mo-crater',x,y+20,3,{col:[1,.42,.08],sp:.7});for(let i=0;i<4;i++)V.parts(18,x,y-60,GLASS[i],{k:K.shard,a:-1.57,sp:1,v:1500,g:1500,d:1.2,s:24,r:150});V.parts(30,x,y,[1,.45,.1],{k:K.flame,a:-1.57,sp:.5,v:620,g:-260,d:.9,s:60,r:150});V.parts(50,x,y-20,[1,.65,.25],{a:-1.57,sp:.9,v:1000,g:300,d:1.3,s:9,r:140})},
 // a round church window, painted once by the machine: panes of glass between dark lead
 rose(){return once('x.rose',async()=>{const N=1024,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),H=N/2,TAU=Math.PI*2,hue=[[38,190,205],[120,70,190],[235,120,40],[60,110,215],[215,60,95],[240,190,70]],rn=makeRng(11);
  const pane=(p,q,x,y,r)=>{const h=hue[q%hue.length],v=.75+rn()*.45,m=k=>`rgb(${h.map(z=>Math.min(255,z*v*k)|0)})`,f=g.createRadialGradient(x,y,0,x,y,r);f.addColorStop(0,m(1.6));f.addColorStop(.55,m(1));f.addColorStop(1,m(.45));g.fillStyle=f;g.fill(p);g.lineWidth=7;g.strokeStyle='#0b0910';g.stroke(p)};
  const petal=(a,r0,r1,w,q)=>{const P=(r,d)=>[H+Math.cos(a+d)*r,H+Math.sin(a+d)*r],p=new Path2D(),rm=r0+(r1-r0)*.68;p.moveTo(...P(r0,0));p.quadraticCurveTo(...P(r0+(r1-r0)*.3,-w),...P(rm,-w));p.quadraticCurveTo(...P(r1,-w*.8),...P(r1,0));p.quadraticCurveTo(...P(r1,w*.8),...P(rm,w));p.quadraticCurveTo(...P(r0+(r1-r0)*.3,w),...P(r0,0));pane(p,q,...P(rm,0),(r1-r0)*.62)},disc=(a,r,s,q)=>{const x=H+Math.cos(a)*r,y=H+Math.sin(a)*r,p=new Path2D();p.arc(x,y,s,0,TAU);pane(p,q,x,y,s*1.1)};
  g.fillStyle='#120e1a';g.beginPath();g.arc(H,H,H-6,0,TAU);g.fill();
  for(let i=0;i<32;i++)disc((i+.5)/32*TAU,474,20,i%2?1:0);for(let i=0;i<16;i++)petal(i/16*TAU,250,446,.17,[0,3,1,3][i%4]);for(let i=0;i<16;i++)disc((i+.5)/16*TAU,410,26,i%2?2:5);for(let i=0;i<16;i++)disc((i+.5)/16*TAU,322,17,4);
  for(let i=0;i<8;i++)petal(i/8*TAU,70,238,.34,i%2?2:0);for(let i=0;i<8;i++)disc((i+.5)/8*TAU,196,24,1);disc(0,0,62,5);
  g.lineWidth=12;g.strokeStyle='#3a3340';for(const r of[H-10,246,64]){g.beginPath();g.arc(H,H,r,0,TAU);g.stroke()}await G.load('x.rose',c.toDataURL('image/png'))})},
 // Falling Cathedral: it leaps before the full moon, its wings fill the sky like a great window, and then all of it comes down
 scene(t,k,u){const W=G.W,ice=[.62,.78,1],w1=[1,1,1],fire=[1,.42,.08],J=.5,H=.92,C=1.95,I=2.25,b=t-I,up=ease.io(clamp((t-J)/(H-J),0,1)),dn=ease.in(clamp((t-C)/(I-C),0,1)),see=clamp((t-H+.15)/.5,0,1)*(1-clamp((t-C-.1)/.2,0,1)),mx=W*.44,my=370;
  V.cz=1.1-up*.1+dn*.06+(b>0?-.05*ease.out(clamp(b/.8,0,1)):0);V.cr=(1-up)*.03-dn*.02;V.cam();
  if(t<J+.12||b>=0){scene('moonroof',{z:1.35+k*.1,at:.55,dim:b>=0?.75:.55,tint:b>=0?[1.25,.9,.72]:[.75,.75,.95]});G.q(K.glow,W*.5,900,W*.8,260,0,fire,.4)}
  else{G.sky({x:mx,y:my,r:1,glow:.7,cloud:1.2,c1:[.015,.01,.05],c2:[.2,.1,.2]});G.q(K.glow,mx,my,640,640,0,ice,.5);G.chunk(MOON.full[0],{x:mx,y:my,r:300});
   // the window opens behind its wings, lit by the moon, and bursts when it falls
   {const go=clamp((t-C)/.24,0,1),w=(820+300*ease.out(see))*(1+go*.5),al=see*(1-go);if(G.tex['x.rose']&&al>.01){G.q(K.glow,mx,my,w*.62,w*.62,0,[.5,.6,1],.5*al);G.sp('x.rose',{x:mx,y:my,w,rot:t*.09,tint:[.5,.5,.6],alpha:al*.95});G.q(K.glow,mx,my+30,430,400,0,[.01,.01,.04],.8*al,0,0,0)}}
   for(let i=0;i<7;i++)G.q(K.streak,mx+(i-3)*W*.15,640,520,64,1.57+(i-3)*-.13,GLASS[i%4],.16*see,0,i);
   G.q(K.mist,W/2,880,W*.9,150,0,[.3,.1,.05],.9,0,5,0)}
  if(t<C||b>=0)u.foes(.85,832,b>=0?6:5,b>=0?'hurt':'idle',1,b>=0?{dx:b<.6?Math.sin(t*54)*12*(1-b*1.6):0}:{over:[.02,.01,.05,t>J+.12?.8:.3]});
  const f=t<J?Math.min(2,Math.floor(t/(J/3))):t<H?3+Math.min(2,Math.floor((t-J)/.11)):t<C?5+Math.min(3,Math.floor((t-H)/.27)):t<I?9+Math.min(2,Math.floor((t-C)/.1)):b<.12?12:b<.34?13:14,
   x=mix(mix(W*.3,mx,up),W*.5,dn),y=mix(mix(832,850,up)+(t>H&&t<C?Math.sin((t-H)*5)*10:0),838,dn),z=mix(mix(5.6,4,up),6,dn),dark=t>J&&t<I?up*.1*(1-dn):0;
  if(t>J&&t<H)for(let i=0;i<4;i++)G.q(K.pillar,W*.3+(i-1.5)*90,780,60,340*(1-up*.4),0,[1,.6,.35],.5*(1-up),(t*1.6+i*.3)%1,i);
  if(t>=C&&t<I+.04)for(let i=4;i>0;i--){const q=clamp(dn-i*.15,0,1);spr(u.id,'leap',f,mix(mx,W*.5,q),mix(850,838,q)-i*46*dn,mix(4,6,q),{alpha:.34-i*.06,over:[...fire,.8]})}
  spr(u.id,'leap',f,x,y,z,{over:dark?[.03,.02,.07,dark]:null,rim:t>J&&t<I?[...ice,.9]:[1,.6,.3,.7]});
  if(t>H&&t<C&&Math.random()<.9)V.parts(2,mx+rnd(-500,500),rnd(80,520),GLASS[Math.floor(rnd(0,4))],{k:K.shard,a:1.57,sp:.3,v:170,g:150,d:1.6,s:13});
  // what is left of the window falls on them
  if(b>.12&&b<.95){V.parts(3,W*rnd(.6,1),rnd(-60,60),GLASS[Math.floor(rnd(0,4))],{k:K.shard,a:1.7,sp:.15,v:1500,g:900,d:.75,s:26,r:90});for(let i=0;i<5;i++){const q=clamp((b-.12-i*.12)/.3,0,1);if(q>0&&q<1)G.q(K.pillar,W*(.6+i*.09),770,70,560,0,GLASS[i%4],1-q,q,i)}}
  u.at(0,'w',()=>{Snd.charge(J);V.shake=8;V.parts(30,W*.3,840,[.6,.5,.45],{k:K.glow,v:300,g:-40,s:36,d:.8,al:.3,add:0,r:160})});
  u.at(J,'j',()=>{A.whoosh();A.B();V.shake=26;buzz(40);V.f(K.ring,W*.3,838,700,110,0,[1,.7,.45],.5);for(const a of[-2.9,-.25])V.parts(24,W*.3,836,[.6,.5,.45],{k:K.glow,a,sp:.4,v:900,g:-60,s:44,d:.9,al:.4,add:0,r:60})});
  u.at(H,'h',()=>{Snd.hush();Snd.omen('fire');V.f(K.ring,mx,my,760,760,0,ice,.9)});u.at(C-.12,'g',()=>Snd.glint());u.at(C,'d',()=>{A.whoosh();V.shake=12;for(let i=0;i<4;i++)V.parts(16,mx,my,GLASS[i],{k:K.shard,v:1300,g:500,d:.9,s:30,r:380})});
  u.at(I,'i',()=>{V.stop=.14;V.shake=60;buzz([50,30,140]);Snd.boom();A.boom();V.x('mo-crater',W*.56,850,3.4,{col:fire,sp:.8});V.f(K.ring,W*.54,842,1300,220,0,[1,.75,.45],.7);V.f(K.burst,W*.6,780,420,420,0,fire,.24);
   for(let i=0;i<4;i++)V.parts(24,W*.54,800,GLASS[i],{k:K.shard,a:-1.57,sp:1.1,v:1500,g:1300,d:1.3,s:24,r:200});V.parts(60,W*.54,830,[1,.6,.2],{v:1100,g:200,s:10,d:1.4,r:260});for(const a of[-2.95,-.2])V.parts(34,W*.54,840,[.55,.45,.42],{k:K.glow,a,sp:.4,v:1100,g:-50,s:60,d:1.2,al:.45,add:0,r:120})});
  return{bloom:.42+.12*see,vig:.75,flash:b>=0&&b<.12?.8-b*6:clamp((t-3.28)/.12,0,1),chroma:b>=0&&b<.35?.01*(1-b/.35):0,inv:b>=-.03&&b<.05?1:0}}
};
