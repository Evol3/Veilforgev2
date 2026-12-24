// The moment before a fighter is shown: a sealed card falls out of the light, its seal takes light, cracks open, and the fighter's shadow steps out.
// Rarer cards resist longer: each heartbeat turns the light one colour closer to the truth.
const CARDW=300,CARDH=460,CBEAT={0:0,1:0,2:2,3:3},CLIMB=['R','SR','SSR','UR'];
// both pictures are drawn once: the card's back, and only its lines, which are lit in the colour of the rarity
const cardArt=lines=>{const c=document.createElement('canvas'),w=CARDW*2,h=CARDH*2,g=c.getContext('2d');c.width=w;c.height=h;const box=(i,r)=>{g.beginPath();g.roundRect(i,i,w-i*2,h-i*2,r)},m=w/2,y=h/2,ink=lines?'#fff':'#c9a765';
 if(!lines){box(0,34);g.clip();const b=g.createLinearGradient(0,0,w,h);for(const[a,k]of[[0,'#241b45'],[.5,'#0d0a1f'],[1,'#2b1838']])b.addColorStop(a,k);g.fillStyle=b;g.fillRect(0,0,w,h);const r=g.createRadialGradient(m,y,20,m,y,340);r.addColorStop(0,'rgba(150,130,255,.42)');r.addColorStop(1,'rgba(150,130,255,0)');g.fillStyle=r;g.fillRect(0,0,w,h);
  g.strokeStyle='rgba(190,175,255,.09)';g.lineWidth=2;for(let i=-h;i<w+h;i+=34){g.beginPath();g.moveTo(i,0);g.lineTo(i+h,h);g.moveTo(i,0);g.lineTo(i-h,h);g.stroke()}}
 g.strokeStyle=ink;g.fillStyle=ink;g.lineJoin='round';if(!lines){g.lineWidth=16;box(8,28);g.stroke();g.strokeStyle='#5d4722';g.lineWidth=3;box(18,22);g.stroke();g.strokeStyle=ink}
 g.lineWidth=4;box(34,16);g.stroke();g.lineWidth=2;box(44,10);g.stroke();
 for(const[sx,sy]of[[1,1],[-1,1],[1,-1],[-1,-1]]){g.save();g.translate(sx>0?44:w-44,sy>0?44:h-44);g.scale(sx,sy);g.lineWidth=4;g.beginPath();g.moveTo(0,92);g.quadraticCurveTo(16,16,92,0);g.moveTo(0,58);g.quadraticCurveTo(44,44,58,0);g.stroke();g.beginPath();g.arc(30,30,7,0,7);g.fill();g.restore()}
 // the moon gate, with the crescent inside it
 g.lineWidth=7;g.beginPath();g.arc(m,y,178,0,7);g.stroke();g.lineWidth=2;g.beginPath();g.arc(m,y,196,0,7);g.stroke();for(let i=0;i<24;i++){const a=i/24*6.283,q=i%6?208:232;g.lineWidth=i%6?3:6;g.beginPath();g.moveTo(m+Math.cos(a)*198,y+Math.sin(a)*198);g.lineTo(m+Math.cos(a)*q,y+Math.sin(a)*q);g.stroke()}
 g.beginPath();g.arc(m,y,128,.55,5.73);g.arc(m+62,y,92,5.22,1.06,true);g.closePath();lines?(g.lineWidth=5,g.stroke()):g.fill();
 for(const k of[-1,1]){g.beginPath();g.moveTo(m,y+k*262);g.lineTo(m+15,y+k*292);g.lineTo(m,y+k*322);g.lineTo(m-15,y+k*292);g.closePath();g.fill();g.lineWidth=3;g.beginPath();g.moveTo(m-120,y+k*292);g.lineTo(m-28,y+k*292);g.moveTo(m+28,y+k*292);g.lineTo(m+120,y+k*292);g.stroke()}
 return c.toDataURL()};
const CardIn={
 len:lv=>[1.05,1.25,2.4,3.1][lv],
 load(){return once('cardin',()=>Promise.all([G.load('cardbk',cardArt(0)),G.load('cardln',cardArt(1))]))},
 // jagged cracks from the seal to the rim, the same for the whole scene
 begin(){this.cr=Array.from({length:9},(_,i)=>{let a=i/9*6.283+rnd(-.25,.25),x=0,y=0;const p=[[0,0]];while(Math.abs(x)<CARDW*.48&&Math.abs(y)<CARDH*.48&&p.length<9){const l=rnd(34,62);x+=Math.cos(a)*l;y+=Math.sin(a)*l;p.push([clamp(x,-CARDW*.49,CARDW*.49),clamp(y,-CARDH*.49,CARDH*.49)]);a+=rnd(-.55,.55)}return p})},
 // one frame. S: the summon film with its clock and one-time moments. T: how long this card takes
 draw(S,c,lv,T){const W=G.W,t=S.t,q=t/T,cx=W/2,cy=440,beats=CBEAT[lv],fall=lv>=2?.62:.42,out=T-(lv>=2?.75:.42),el=elc(c.id),gap=beats?(out-fall-.16)/beats:0,n=beats?clamp(Math.floor((t-fall-.16)/gap)+1,0,beats):0;
  // how far the light has climbed: rare cards start blue
  const step=beats?Math.min(lv,n+(lv-beats)):lv,rc=RC[CLIMB[Math.max(0,step)]],since=beats&&n?t-(fall+.16+(n-1)*gap):9,k=ease.out(clamp(t/fall,0,1)),o=clamp((t-out)/(T-out),0,1),land=clamp((t-fall)/.3,0,1);
  S.at(0,'h',()=>{this.begin();Score.hush();if(SX.on)SX.play('fall',.7);else A.whoosh()});
  S.at(fall,'i1',()=>{V.shake=10+lv*5;V.stop=.05;if(!(SX.on&&SX.play('seal-land',.8)))A.B();V.f(K.ring,cx,cy,640,640,0,rc,.6,{al:.35,front:0});V.parts(16+lv*10,cx,cy+CARDH*.4,rc,{v:760,s:9,d:.9,g:300,r:120})});
  for(let i=0;i<beats;i++)S.at(fall+.16+i*gap,'b'+i,()=>{SX.on?SX.play('seal-beat-'+'abc'[3-beats+i],1):Snd.heart(i%2);V.shake=12+i*8;buzz(14+i*8);const r2=RC[CLIMB[Math.min(lv,i+1+lv-beats)]];V.f(K.ring,cx,cy,560+i*150,560+i*150,0,r2,.5,{al:.6,front:0});V.parts(18+i*12,cx,cy,r2,{k:K.shard,v:700+i*160,s:11,d:.8,g:900,r:90});V.parts(14,cx,cy,r2,{v:900,s:8,d:.6,g:60})});
  S.at(out,'i2',()=>{SX.on?SX.play(lv>=2?'seal-shatter':'seal-break',1):Snd.glint();V.shake=lv>=2?34:14;V.stop=lv>=3?.09:.03;V.f(K.ring,cx,cy,1100,1100,0,rc,.5);V.parts(26+lv*16,cx,cy,rc,{k:K.shard,v:1500,s:20,d:.9,g:500,r:130});for(const k of[-1,1])blast(byId[c.id].el,cx+k*(330+lv*30),cy+150,{pw:.8+lv*.3,gy:cy+360,dir:k})});
  V.cz=1.1-k*.1+Math.max(0,.06-since*.18)+o*.12;V.cr=(1-k)*.12*(c.id.length%2?1:-1);V.cam();Veil.flight(rc.map(v=>v*(.55+.45*q)),.25+(1-k)*.9,.3+q*.45);
  // the light behind the card
  G.q(K.glow,cx,cy,480+step*70,560+step*50,0,rc,.28+.3*q+Math.max(0,.4-since));if(lv>=2)G.q(K.lines,cx,cy,W,W,0,rc,.1+.14*q);
  if(k<1)for(let i=1;i<6;i++)G.q(K.glow,cx+(1-k)*i*46,cy-(1-k)*i*130,90-i*10,190-i*18,.33,rc,.3-i*.04);
  V.draw(0);
  const spin=(1-k)*9.4,ft=Math.cos(spin),wf=Math.max(.04,Math.abs(ft)),sc=(mix(.2,1.28,k)+(land<1?Math.sin(land*3.14)*.05:0)+Math.max(0,.05-since*.2))*(1+o*.5),wob=beats&&since<.35?Math.sin(since*70)*.03*(1-since/.35):0,x=cx+(1-k)*230+wob*200,y=cy-(1-k)*430+(k>=1?Math.sin(t*2.4)*5:0),w=CARDW*sc,h=CARDH*sc,al=1-clamp(o*2.6,0,1),rot=(1-k)*.5+wob+Math.sin(t*1.3)*.012;
  if(al>.02){const lit=clamp((t-fall)/.35,0,1)*(.7+.3*Math.sin(t*9))+step*.22+Math.max(0,.9-since*3),at={x,y,w:w*wf,sy:1/wf,rot};G.sp('cardbk',{...at,tint:[1,1,1].map((v,i)=>v*(.62+.38*wf)+rc[i]*.12),alpha:al,over:[...rc.map(v=>Math.min(1,v*.4+.6)),clamp(o*1.6+Math.max(0,.5-since*3),0,1)]});if(lit>.02)G.sp('cardln',{...at,tint:rc.map(v=>v*1.7+.25),alpha:al*Math.min(1,lit)});
   // the element burns in the seal, and the cracks run out from it
   if(k>=1){const g=clamp((t-fall)/.25,0,1);G.q(K.glow,x,y,150*g*sc,150*g*sc,0,el,.55*al);G.q(K.glow,x,y,46*sc,46*sc,0,[1,1,1],.7*g*al);const s=Math.sin(rot),co=Math.cos(rot),reach=beats?clamp((n-1+ease.out(clamp(since/.22,0,1)))/beats,0,1):clamp((t-fall-.08)/.2,0,1);if(n||!beats)this.cr.forEach((p,j)=>{if(j>=[4,5,7,9][lv])return;const L=reach*(p.length-1);for(let i=1;i<p.length&&i-1<L;i++){const f=Math.min(1,L-i+1),a=p[i-1],b=[mix(a[0],p[i][0],f),mix(a[1],p[i][1],f)],mx=(a[0]+b[0])/2*sc,my=(a[1]+b[1])/2*sc,l=Math.hypot(b[0]-a[0],b[1]-a[1])*sc*.62,an=Math.atan2(b[1]-a[1],b[0]-a[0])+rot,X=x+mx*co-my*s,Y=y+mx*s+my*co;G.q(K.glow,X,Y,l+7,15,an,rc,.8*al);G.q(K.glow,X,Y,l+3,4.5,an,[1,1,1],al)}});
    if(Math.random()<.25+step*.2)V.parts(1,x+rnd(-.5,.5)*w,y+rnd(-.5,.5)*h,rc,{k:K.glow,a:-1.57,sp:.5,v:190,g:-60,d:1.1,s:6})}}
  // the shadow of the fighter comes out of the broken card
  if(o>0){const e=ease.out(o);G.q(K.glow,cx,430,620+e*300,620+e*200,0,rc.map(v=>v*.6+.35),1.15*clamp(o*4,0,1));G.q(K.streak,cx,430,W,520,-.3,rc,.7*o);const f={x:cx,y:mix(980,1060,e),w:mix(430,640,e),over:[.01,.006,.025,1],rim:rc.map(v=>v*2.6),alpha:clamp(o*3,0,1),fade:.1};pic(c.id,f);if(lv>=2)eyes(c.id,f,Math.sin(clamp((o-.1)/.8,0,1)*3.14)*1.9)}
  V.draw(1);S.bars(1);return{bloom:.55+.3*q,vig:1.15,flash:Math.max(Math.max(0,1-t*7),clamp((o-.86)*7,0,1),Math.max(0,.22-since)),fc:rc.map(v=>Math.min(1,v*.5+.5)),chroma:Math.max(0,.012-since*.04)+o*.004,blur:Math.max((1-k)*.12,o*.07),c:[.5,.48]}}};
