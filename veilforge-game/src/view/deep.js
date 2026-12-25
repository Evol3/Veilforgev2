// A battle place with real depth: painted layers (tools/motion/deep.py) that a camera moves through. The fighters stand at depth 1, so they never slide:
// it is the world behind them that turns, and what hangs in front of them passes by. Smoke, embers and fire live between the layers, and every blow
// lights the stones, throws the embers and pushes the camera. `heat`, 0 to 1, is how far the fight has built up: the chain of perfect taps, and a boss at half its health.
//   Deep.need(place), Deep.on(place), Deep.back(dt) before the fighters, Deep.front(dt) after them, Deep.light(x, y, colour, strength) from blast()
ART.d={};
const DEEPS=['moonroof'],
// far: how deep each layer lies (0 the end of the world, 1 the fighters). drop: how far the sky is let down, in heights of the picture, so its moon stands in view. fires: where the city burns, across and up from the horizon
DLAY={sky:.04,city:.2,towers:.46,ground:.66},DSET={moonroof:{at:384,drop:.085,moon:[.586,.18],fires:[[.05,30],[.17,44],[.3,30],[.43,52],[.66,40],[.78,56],[.9,34],[.97,46]],fire:[1,.46,.12],sm:[.2,.14,.17],haze:[.34,.13,.09],lit:[1.06,.95,.93]}};
// the showcase fight's boss: Homura stands in until Rafael has chosen the new one
const DUEL_FOE='kael',DUEL_OPTS={seams:1,mind:3,hp:5,atk:.5,boss:true,ward:1,turns:['shell','frenzy']};
const Deep={k:null,o:0,v:0,heat:0,surge:0,l:[],b:[],last:0,
 has:k=>DEEPS.includes(k)&&!(S.opt.gfx==='save'),
 on(k){return k===this.k&&this.has(k)},
 need(k){if(k!==this.k)this.drop();if(!this.has(k))return Promise.resolve();return RAW('d-'+k).then(()=>Promise.all(ART.d[k].l.map(q=>G.load('d.'+q.n,q.src)))).then(()=>{const d=ART.d[k];this.p??=this.make();this.fg??=this.dark();this.m={a:d.a,hz:d.hz,l:d.l.map(q=>({n:q.n,y:q.y,h:q.h}))};delete ART.d[k];this.k=k;this.begin()}).catch(()=>{this.k=null})},
 drop(){if(!this.k)return;for(const n in DLAY)if(G.tex['d.'+n]){G.gl.deleteTexture(G.tex['d.'+n].t);delete G.tex['d.'+n]}this.k=null},
 begin(){this.o=this.v=this.heat=this.surge=this.last=0;this.l=[];const n=S.opt.gfx==='save'||reduced?26:64;this.b=Array.from({length:n},(_,i)=>({d:[.3,.55,.85,1.25,1.5][i%5],x:Math.random(),y:Math.random()*900,vx:0,vy:0,s:rnd(.6,1.3),p:Math.random()*9}))},
 make(){const at=`attribute vec2 a;uniform vec2 R;uniform vec2 Y;varying vec2 s;void main(){s=vec2(a.x*R.x,mix(Y.x,Y.y,a.y));gl_Position=vec4(s/R*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}`;
  // C the camera, O: x sway, y horizon row, z width and w height of the picture. L: v and h of the layer in the picture, z depth, w drop. Q: clock, heat, ground?, softness. P0..2 lights: x, y, reach, strength
  return G.prog(at,`precision highp float;varying vec2 s;uniform sampler2D S;uniform vec2 R;uniform vec4 C,O,L,Q,P[3];uniform vec3 N[3],M,H;uniform float U,X;
  float hh(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1.,0.)),f.x),mix(hh(i+vec2(0.,1.)),hh(i+1.),f.x),f.y)*2.-1.;}
  void main(){vec2 c=R*.5,q=s-c;float sn=sin(-C.w),cs=cos(-C.w);q=vec2(q.x*cs-q.y*sn,q.x*sn+q.y*cs);float d=L.z,t=Q.x;
   vec2 w=q/C.z+c+C.xy;                                             // where this point of the screen is on the fighters' own plane
   if(Q.z>.5)d=mix(L.z,1.,clamp((w.y-O.y-10.)/250.,0.,1.35));       // the floor comes nearer row by row, so it turns under them like a real one
   vec2 p=q/(1.+(C.z-1.)*d)+c+C.xy*d;p.x-=O.x*(1.-d);
   vec2 v=vec2((p.x-c.x)/O.z+.5,U+(p.y-O.y)/O.w-L.w),g=vec2(v.x,(v.y-L.x)/L.y);
   if(L.x==0.)g.y=max(g.y,.002);if(g.y<0.||g.y>1.)discard;
   if(X>0.)g.x+=X*ns(vec2(v.x*30.,v.y*64.+t*3.2))*smoothstep(U-.16,U-.02,v.y);   // hot air over the fires
   vec4 k=texture2D(S,g);if(Q.w>0.){vec2 e=vec2(Q.w,Q.w*1.6);k=k*2.+texture2D(S,g+e)+texture2D(S,g-e)+texture2D(S,g+vec2(e.x,-e.y))+texture2D(S,g-vec2(e.x,-e.y));k/=6.;}
   vec3 z=k.rgb;float hot=smoothstep(.3,.75,z.r)*smoothstep(.08,.32,z.r-z.b);
   z*=1.+hot*((.5+.5*Q.y)*(.6*ns(vec2(v.x*30.+t*1.3,v.y*22.+t*4.1))+.4*ns(vec2(v.x*13.-t*2.,t*7.)))+Q.y*.55);
   z*=M;z=mix(z,H*k.a,(1.-d)*.0);
   if(Q.z>.5){float lum=dot(k.rgb,vec3(.3,.6,.1));float f=clamp((w.y-O.y)/300.,0.,1.);
    z+=lum*vec3(1.,.42,.14)*(.34+.5*Q.y)*(1.-f)*(1.-f)*(.85+.15*ns(vec2(v.x*7.,t*3.)));    // the burning city on the first stones
    z+=lum*lum*vec3(.55,.66,.95)*1.5*exp(-pow((p.x-H.x)/(150.+f*330.),2.))*(.8+.35*ns(vec2(v.x*90.,v.y*160.)));  // and the moon down the middle
    for(int i=0;i<3;i++){vec2 e=(w-P[i].xy)*vec2(1.,2.9)/P[i].z;z+=(lum*3.2+.05)*N[i]*P[i].w*exp(-dot(e,e)*2.6);}}
   else for(int i=0;i<3;i++){vec2 e=(w-P[i].xy)/(P[i].z*2.2);z+=k.rgb*N[i]*P[i].w*exp(-dot(e,e))*d*1.2;}
   gl_FragColor=vec4(z,k.a);}`,['a'])},
 // two broken spires right before the camera, out of focus: a tiny picture drawn large is as soft as a lens would make it
 dark(){const c=document.createElement('canvas');c.width=64;c.height=96;const x=c.getContext('2d');x.fillStyle='#0a0508';for(const p of[[[0,96],[0,30],[9,26],[12,6],[16,28],[22,31],[23,52],[31,56],[34,96]]]){x.beginPath();p.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.fill()}const s=document.createElement('canvas');s.width=16;s.height=24;const y=s.getContext('2d');y.imageSmoothingQuality='high';y.globalAlpha=1;for(const[a,b]of[[-1,0],[1,0],[0,-1],[0,1]]){y.globalAlpha=.5;y.drawImage(c,1+a*.6,1+b*.6,14,23)}const gl=G.gl,t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,s);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);return G.tex['d.fg']={t,a:16/24}},
 // a blow: light on the stones, embers thrown aside, a push for the camera
 light(x,y,c,pw=1){if(!this.k)return;this.l.unshift({x,y:y+70,c,s:Math.min(1.5,.55+pw*.4),t:0,d:.35+pw*.16,r:300+pw*130});this.l.length=Math.min(3,this.l.length);this.v+=(x/G.W-.5)*pw*(reduced?0:2.4);
  for(const b of this.b){const bx=b.x*G.W,dx=bx-x,dy=b.y-y,r=Math.hypot(dx,dy)+40,f=pw*52000/(r+120)*(b.d>.4?1:.4);b.vx+=dx/r*f;b.vy+=dy/r*f*.8}},
 // how much of that light falls on somebody standing at x,y
 glow(x,y){const o=[0,0,0];if(this.k)for(const l of this.l){const f=l.s*(1-l.t/l.d)*Math.exp(-(((x-l.x)/l.r)**2+((y-l.y)/l.r)**2)*2);for(let i=0;i<3;i++)o[i]+=l.c[i]*f*.55}return o},
 // looks through the same camera at another depth. Everything drawn after it lies there
 lens(d){G.flush();const c=this.c;G.cam=[c[0]*d-this.o*(1-d),c[1]*d,1+(c[2]-1)*d,c[3]]},
 layer(n,o={}){G.flush();const gl=G.gl,m=this.m,j=DSET[this.k],q=m.l.find(z=>z.n===n),t=G.tex['d.'+n];if(!t)return;const u=this.p.u,d=DLAY[n],c=this.c,W=G.W,iw=this.iw,ih=iw/m.a,dp=n==='sky'?j.drop:0,z=1+(c[2]-1)*d,sy=y=>(j.at+(y+dp-m.hz)*ih-450-c[1]*d)*z+450;gl.useProgram(this.p.p);
  gl.uniform2f(u.R,W,900);gl.uniform2f(u.Y,clamp(sy(q.y)-60,0,900),n==='ground'?900:clamp(sy(q.y+q.h)+60,0,900));gl.uniform4f(u.C,...c);gl.uniform4f(u.O,this.o,j.at,iw,ih);gl.uniform1f(u.U,m.hz);gl.uniform4f(u.L,q.y,q.h,d,dp);gl.uniform4f(u.Q,G.T%600,calm()?0:this.heat*.7+this.surge*.6,n==='ground'?1:0,o.soft||0);gl.uniform1f(u.X,calm()?0:o.hot||0);gl.uniform3f(u.M,...(o.tint||[1,1,1]));gl.uniform3f(u.H,W/2+(j.moon[0]-.5)*iw,0,0);
  for(let i=0;i<3;i++){const l=this.l[i],f=l?l.s*(1-l.t/l.d)**1.5:0;gl.uniform4f(u[`P[${i}]`]||(u[`P[${i}]`]=gl.getUniformLocation(this.p.p,`P[${i}]`)),l?.x||0,l?.y||0,l?.r||1,f);gl.uniform3f(u[`N[${i}]`]||(u[`N[${i}]`]=gl.getUniformLocation(this.p.p,`N[${i}]`)),...(l?.c||[0,0,0]))}
  gl.bindTexture(gl.TEXTURE_2D,t.t);G.at([[0,2,0,0]],G.bb);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)},
 smoke(n,d,y,c,a,s,v){const W=G.W,T=G.T,low=calm();for(let i=0;i<(low?n>>1:n);i++){const h=hsh(i+d*91),w=W*(.16+h*.12)*s;G.q(K.smoke,wrap(hsh(i*7+d*13)*W*1.6+T*v*(.6+h),W+w*2)-w,y-hsh(i+31)*70+Math.sin(T*.23+i*2)*14,w,w*.46,Math.sin(T*.05+i)*.3,c,a*(.7+.3*Math.sin(T*.31+i*1.7)),.34,i*1.3+d*5,0)}},
 embers(dt,near){const W=G.W,h=this.heat,T=G.T,c=DSET[this.k].fire;let n=0;for(const b of this.b){if(b.d>1!==near)continue;const i=n++;if(!near&&b.d!==this.bd){this.bd=b.d;this.lens(b.d)}else if(near&&b.d!==this.bd){this.bd=b.d;this.lens(b.d)}
   const up=(46+h*150+this.surge*160)*b.s*(.5+b.d*.6),wx=Math.sin(T*1.1+b.p*3+b.y*.008)*34+(26+h*50)*b.d;b.x+=(b.vx+wx)*dt/W;b.y+=(b.vy-up)*dt;const q=Math.max(0,1-dt*2.4);b.vx*=q;b.vy*=q;if(b.y<-40||b.x<-.12||b.x>1.12){b.y=b.y<-40?rnd(640,960):b.y;b.x=b.y<-40?b.x:Math.random();if(b.x<-.1||b.x>1.1)b.x=Math.random();b.vx=b.vy=0}
   if((i%10)/10>.45+h*.6)continue;const f=.55+.45*Math.sin(T*(5+b.s*4)+b.p*7),r=(near?7:4)*b.s*(.6+b.d*.7),sp=Math.hypot(b.vx+wx,b.vy-up),a=Math.atan2(b.vy-up,b.vx+wx)-1.57;G.q(K.glow,b.x*W,b.y,r,r*(1+Math.min(5,sp/150)),a,[c[0],c[1]*(.8+.5*f),c[2]],(near?.5:.85)*f*clamp((960-b.y)/160,0,1));}},
 back(dt){const j=DSET[this.k],m=this.m,W=G.W,b=F.b,ch=b?.chain||0,lead=b?.all.find(u=>u.k===F.lead),want=clamp(Math.min(1,ch/8)*.8+(lead&&lead.hp<lead.max/2?.35:0),0,1);
  this.heat+=(want-this.heat)*Math.min(1,dt*(want>this.heat?2.2:.8));if(ch>this.last&&ch%4===0){this.surge=1;Living.hit=.35}this.last=ch;this.surge=Math.max(0,this.surge-dt*.7);for(const l of this.l)l.t+=dt;this.l=this.l.filter(l=>l.t<l.d);
  // the camera leans towards whoever acts, and swings back like something with weight
  const a=F.actor,to=reduced?0:Math.sin(G.T*.21)*24+(a?(F.pos(a)[0]/W-.5)*-70:0)*(1+this.heat*.3);this.v+=(to-this.o)*3.4*dt;this.v*=Math.max(0,1-dt*2.6);this.o=clamp(this.o+this.v*dt*(reduced?0:4),-86,86);
  this.iw=Math.max((W+190),(906-j.at)/(1-m.hz)*m.a);this.c=G.cam.slice();const c0=this.c,low=calm(),Y=j.at,h=this.heat,s=this.surge,f=Math.max(0,Living.hit),li=1+f*.35;
  G.gl.disable(G.gl.BLEND);this.layer('sky',{tint:[li*(1+h*.5+s*.3),li*(1-h*.12),li*(1-h*.22)],soft:.0012});G.gl.enable(G.gl.BLEND);
  this.lens(DLAY.sky);const mx=W/2+(j.moon[0]-.5)*this.iw,my=Y+(j.moon[1]+j.drop-m.hz)*this.iw/m.a;G.q(K.glow,mx,my,560,560,0,[.62,.7,1],.2+.03*Math.sin(G.T*.4));this.smoke(5,.08,Y-150,[.12,.1,.17],.34,1.5,7);
  this.layer('city',{tint:[(.86+h*.42+s*.3)*li,(.82+h*.16)*li,.86*li],hot:.0011,soft:.0009});
  // the fires themselves: light that breathes, and tongues of flame when the fight has built up
  this.lens(DLAY.city);j.fires.forEach(([x,up],i)=>{const fl=.7+.2*Math.sin(G.T*(2.3+hsh(i)*2)+i*5)+.1*Math.sin(G.T*11+i*9),X=W/2+(x-.5)*this.iw,r=(120+hsh(i+4)*80)*(1+h*.35+s*.5);G.q(K.glow,X,Y-up,r,r*.8,0,j.fire,(.2+h*.34+s*.3)*fl);if(!low&&(h>.25||s>.05))for(let k=0;k<3;k++){const q=wrap(G.T*(.7+hsh(i+k*5)*.3)+hsh(i*3+k),1);G.q(K.flame,X+(hsh(i+k*11)-.5)*90,Y-up-q*110*(1+s),34+52*Math.max(h,s),52+104*Math.max(h,s),0,j.fire,.8*Math.max(h,s)*Math.sin(q*3.14),q*.7,i+k*3,.6)}});
  this.smoke(6,.3,Y-60,j.haze,.42+h*.1,1.1,14);
  this.layer('towers',{tint:[.74*li,.7*li,.78*li]});
  this.lens(.56);this.smoke(6,.56,Y+6,j.sm,.5,.9,24);G.q(K.glow,W/2,Y+16,W*.7,70,0,j.fire,.13+h*.3+s*.2);
  this.layer('ground',{tint:[.86*li,.86*li,.9*li]});
  this.bd=0;this.embers(dt,false);G.flush();G.cam=c0.slice();
  // a pale breath between the fighters and the world, so that they stand out from it
  G.q(K.glow,W/2,Y+110,W*.62,190,0,[.42,.3,.36],.17,0,0,.35)},
 front(dt){const W=G.W,h=this.heat,o=G.cam.slice();this.bd=0;this.embers(dt,true);if(!calm()){this.lens(1.5);for(const s of[-1,1]){const w=380;G.sp('d.fg',{x:s<0?-70:W+70,y:930,w,px:.5,py:1,flip:s>0,alpha:.94})}this.smoke(3,1.5,640,[.13,.09,.11],.24,1.1,46)}G.flush();G.cam=o}
};
