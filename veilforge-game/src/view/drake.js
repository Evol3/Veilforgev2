// What the Spire Drake throws: a stream of fire from its jaw, and splinters of its own glass wings. All drawn by the machine, so it costs no download.
// Its mouth, chest and wings, times its size, are measured from its feet on the pictures art/motion/drake-film.json picks. It looks left in a fight
const GLASS=[[.15,.85,.95],[.55,.35,.85],[1,.5,.15],[.3,.95,.8]];
const Drake={jet:null,
 spot(u,a,b){const[x,y]=F.pos(u),v=F.v[u.k],s=F.size(u)*FILMS.drake.z;return[x+v.dx-s*a,y+v.dy-s*b]},mouth(u){return this.spot(u,25.2,31.5)},chest(u){return this.spot(u,8.6,28)},wing(u){const[x,y]=F.pos(u),s=F.size(u)*FILMS.drake.z;return[x+s*rnd(-55,55),y-s*rnd(22,48)]},
 // an: which move, lead: seconds until it lands
 act(u,an,lead,foes){if(an==='cast'){this.jet={u,to:foes[0],t:-Math.max(0,lead-.16),d:.68};Deep.surge=.5}
  if(an==='cast2')Deep.surge=.5;if(an==='cast2')for(let i=0;i<(reduced?12:46);i++){const f=foes[i%foes.length],[a,b]=this.wing(u),[x,y]=F.mid(f),d=rnd(.13,.24),w=Math.max(0,lead-d+rnd(0,.2)),q=GLASS[i%4];V.f(K.shard,a,b,rnd(16,44),rnd(9,24),rnd(0,6),q,d,{vx:(x+rnd(-80,80)-a)/d,vy:(y+rnd(-110,130)-b)/d,delay:w,add:.35});V.f(K.glow,a,b,rnd(26,46),5,Math.atan2(y-b,x-a),q,d,{vx:(x-a)/d,vy:(y-b)/d,delay:w,al:.5})}},
 draw(dt){const j=this.jet;if(!j)return;j.t+=dt;if(j.t>j.d||j.u.hp<=0){this.jet=null;return}const[x,y]=this.mouth(j.u),t=Math.max(0,j.t),el=[1,.42,.08];if(j.t<0){const q=clamp(1+j.t/.55,0,1),[a,b]=this.chest(j.u);G.q(K.glow,a,b,70+90*q,60+80*q,0,el,.75*q);return}
  const[tx,ty0]=F.mid(j.to),ty=ty0+40,k=clamp(t/.14,0,1)*clamp((j.d-t)/.16,0,1),L=Math.hypot(tx-x,ty-y),a=Math.atan2(ty-y,tx-x),go=ease.out(clamp(t/.14,0,1));
  G.q(K.glow,x,y,150,110,a,el,.9*k);G.q(K.glow,(x+tx)/2,(y+ty)/2,L*.62*go,120,a,el,.42*k);
  // tongues that race along the stream and grow on the way
  for(let i=0;i<26;i++){const q=wrap(t*2.6+hsh(i+3),1);if(q>go)continue;const w=26+q*92,o=(hsh(i+40)-.5)*q*130,X=x+(tx-x)*q-Math.sin(a)*o,Y=y+(ty-y)*q+Math.cos(a)*o+Math.sin(t*22+i)*8*q;G.q(K.flame,X,Y,w*1.2,w,a+1.57,i%3?el:[1,.68,.2],.8*k,q*.55,i*1.7,.55)}
  G.q(K.glow,x+(tx-x)*.3*go,y+(ty-y)*.3*go,L*.33*go,20,a,[1,.86,.5],.95*k);
  if(go===1){V.parts(1.4,tx,ty,[1,.6,.2],{k:K.glow,v:560,g:-240,s:9,d:.9,tb:300,r:50});V.shake=Math.max(V.shake,7);if(!this.lt||this.lt<G.T-.12){this.lt=G.T;Deep.light(tx,ty,el,1)}}}
};
