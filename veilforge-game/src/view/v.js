const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const ease={out:t=>1-Math.pow(1-t,3),in:t=>t*t*t,io:t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2,back:t=>1+2.7*Math.pow(t-1,3)+1.7*Math.pow(t-1,2),lin:t=>t};
const rnd=(a,b)=>a+Math.random()*(b-a),reduced=matchMedia('(prefers-reduced-motion:reduce)').matches;
const V={ // view clock + tweens + effects
 tw:[],fx:[],pt:[],stop:0,slow:0,slowV:1,shake:0,t:0,
 to(o,p,d,e='out',delay=0,done){for(const x of this.tw)if(x.o===o)for(const k in p)delete x.p[k];this.tw.push({o,p:{...p},d,e:ease[e],w:delay,t:0,s:null,done})},
 f(kind,x,y,w,h,rot,col,d,o={}){this.fx.push({kind,x,y,w,h,rot,col,d,t:-(o.delay||0),al:o.al??1,seed:Math.random()*10,add:o.add??1,front:o.front??1,grow:o.grow||0,fixed:o.fixed,vx:o.vx||0,vy:o.vy||0,hold:o.hold})},
 // o: k shape, a angle and sp its spread, v speed, g gravity, s size, d life, r how far around x,y they start. gr grows, dr drag, tb wanders about, fl a floor they bounce on (bn how much), wait a delay, flat a low wide puff
 parts(n,x,y,col,o={}){n=Math.floor(n+Math.random());if(reduced||S.opt.gfx==='save')n=n+1>>1;for(let i=0;i<n;i++){const a=o.a!=null?o.a+rnd(-1,1)*(o.sp??.7):rnd(0,6.28),v=rnd(.3,1)*(o.v||420);this.pt.push({k:o.k??K.spark,x:x+rnd(-1,1)*(o.r||6),y:y+rnd(-1,1)*(o.r||6),vx:Math.cos(a)*v,vy:Math.sin(a)*v,g:o.g??500,s:rnd(.5,1.2)*(o.s||7),d:rnd(.5,1)*(o.d||.55),t:-(o.wait||0),col,sd:Math.random()*10,fh:o.flat||1,gr:o.gr||0,dr:o.dr||1.6,tb:o.tb||0,fl:o.fl,bn:o.bn||0,rot:rnd(0,6),al:o.al||1,add:o.add??1})}if(this.pt.length>420)this.pt.splice(0,this.pt.length-420)},
 scale(){return this.stop>0?0:this.slow>0?this.slowV:1},
 step(rdt){if(this.stop>0){this.stop-=rdt}if(this.slow>0)this.slow-=rdt;const dt=rdt*this.scale();this.t+=dt;this.shake=Math.max(0,this.shake-rdt*this.shake*7-rdt*.5);
  for(const x of this.tw){if(x.w>0){x.w-=dt;if(x.w>0)continue}if(!x.s){x.s={};for(const k in x.p)x.s[k]=x.o[k]??0}x.t+=dt;const r=Math.min(1,x.t/x.d),e=x.e(r);for(const k in x.p)x.o[k]=x.s[k]+(x.p[k]-x.s[k])*e;if(r>=1){x.end=1;x.done&&x.done()}}this.tw=this.tw.filter(x=>!x.end);
  for(const f of this.fx){f.t+=dt;if(f.t>0){f.x+=f.vx*dt;f.y+=f.vy*dt}}this.fx=this.fx.filter(f=>f.t<f.d);
  for(const p of this.pt){p.t+=dt;if(p.t<0)continue;p.vy+=p.g*dt;if(p.tb){p.vx+=Math.sin(p.t*7+p.sd*9)*p.tb*dt;p.vy+=Math.cos(p.t*5+p.sd*7)*p.tb*.6*dt}p.x+=p.vx*dt;p.y+=p.vy*dt;const q=Math.max(0,1-dt*p.dr);p.vx*=q;if(p.dr>1.6)p.vy*=q;p.rot+=dt*(p.k===K.smoke?.5:p.k===K.shard?p.vx*.02:4);if(p.fl!=null&&p.y>p.fl&&p.vy>0){p.y=p.fl;p.vy*=-p.bn;p.vx*=.6;if(p.vy>-60){p.vy=0;p.vx*=.3}}}this.pt=this.pt.filter(p=>p.t<p.d);return dt},
 draw(front){for(const f of this.fx)if(f.front===front&&f.t>=0){if(f.x_){drawX(f.x_,f.t*f.sp,f.x,f.y,f.s,f.o);continue}const t=f.t/f.d,g=1+f.grow*ease.out(t);G.q(f.kind,f.x,f.y,f.w*g,f.h*g,f.rot,f.col,f.al,f.hold?Math.min(t,f.hold):t,f.seed,f.add,f.fixed)}
  if(front===1)for(const p of this.pt){if(p.t<0)continue;if(p.k>=K.smoke){const z=p.s*(1+p.gr*ease.out(p.t/p.d));G.q(p.k,p.x,p.y,z,p.k===K.flame?z*1.35:z*p.fh,p.k===K.flame||p.fh<1?0:p.rot,p.col,p.al,p.t/p.d,p.sd,p.add);continue}const r=p.k===K.petal?p.rot:Math.atan2(p.vy,p.vx)-1.57,v=Math.hypot(p.vx,p.vy);G.q(p.k,p.x,p.y,p.s,p.k===K.petal?p.s*1.5:p.s*(1+v/260),r,p.col,p.al,p.t/p.d,0,p.add)}},
 cam(){const s=reduced?this.shake*.25:this.shake;G.cam=[rnd(-s,s)+(this.cx||0),rnd(-s,s)+(this.cy||0),this.cz||1,(reduced?0:rnd(-s,s)*.0012)+(this.cr||0)]},
 clear(){this.tw=[];this.fx=[];this.pt=[];this.stop=this.slow=this.shake=0;this.cx=this.cy=this.cr=0;this.cz=1}
};
