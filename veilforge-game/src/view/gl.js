// Small WebGL renderer: warped character cut-outs, backdrops and batched effects.
const hex=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16)/255);
const K={glow:0,slash:1,ring:2,lines:3,streak:4,bolt:5,pillar:6,beam:7,rift:8,spark:9,petal:10,mist:11,burst:12,crack:13,fill:14,warn:15,ink:16,wave:17,orb:18,smoke:19,flame:20,shard:21};
const G={dpr:2.5,
 init(cv){this.cv=cv;const gl=this.gl=cv.getContext('webgl',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!gl)return false;
  const VC=`attribute vec2 a;uniform vec2 R;uniform vec4 P;uniform vec4 D;uniform vec4 C;uniform vec2 F;uniform float T,Z;varying vec2 v;
  void main(){v=a;vec2 f=a-F;float d=length(f*vec2(1.,1.3));float sw=smoothstep(.12,.5,d)*(1.-a.y*.75);
  float x=(a.x-.5)*P.z;float y=(a.y-1.)*P.z*1.5;float br=sin(T*2.1)*.5+.5;
  y*=1.+.012*br*smoothstep(1.,.35,a.y);x*=1.+.012*br*exp(-pow((a.y-.5)*4.,2.));
  x+=sin(T*1.7+a.y*6.+a.x*3.)*.016*P.z*sw;y+=cos(T*1.3+a.x*7.)*.008*P.z*sw;
  x+=sin(T*.8)*.006*P.z*exp(-d*d*18.);
  x*=1.+D.y;y*=1.-D.y;x*=D.w;float h=1.-a.y;x+=D.x*h*sqrt(h)*P.z*1.5;
  vec2 p=P.xy+vec2(x,y);vec2 c=R*.5;p=(p-c-C.xy)*C.z;float s=sin(C.w),o=cos(C.w);p=vec2(p.x*o-p.y*s,p.x*s+p.y*o)+c;
  gl_Position=vec4(p/R*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}`;
  const N=`float h2(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
  float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){return no(p)*.55+no(p*2.1+3.)*.3+no(p*4.3+7.)*.15;}`;
  const FC=`precision highp float;varying vec2 v;uniform sampler2D S;uniform vec4 K,L,M;uniform vec4 E;uniform float T,B,Q;uniform sampler2D HD;uniform vec4 HR;${N}
  void main(){vec4 c=texture2D(S,v);if(HR.z>0.){vec2 h=(v-HR.xy)/HR.zw;vec2 e=smoothstep(vec2(0.),vec2(.09),h)*smoothstep(vec2(1.),vec2(.91),h);float m=e.x*e.y;if(m>0.)c=mix(c,texture2D(HD,h),m);}float a=Q*c.a*smoothstep(1.,1.-B,v.y);float n=1.;
  float up=texture2D(S,v+vec2(-.006,-.005)*L.w).a,u2=texture2D(S,v+vec2(.007,-.003)*L.w).a;
  vec3 col=c.a>.01?c.rgb/c.a:c.rgb;col*=M.rgb;
  col=mix(col,E.rgb,E.a);float rim=clamp(c.a-min(up,u2),0.,1.);col+=L.rgb*rim*.8;col=mix(col,K.rgb,K.a);
  if(M.a>0.){n=fb(v*9.)-M.a*1.25+.12;float ed=smoothstep(.0,.1,n);a*=step(0.,n);col=mix(L.rgb*1.6+.3,col,ed);}
  gl_FragColor=vec4(col*a,a)*1.;}`;
  const VQ=`attribute vec2 p,u;attribute vec4 c,q;uniform vec2 R;uniform vec4 C;varying vec2 v;varying vec4 k,w;
  void main(){v=u;k=c;w=q;vec2 o=R*.5;vec2 z=p;if(q.x<99.){z=(p-o-C.xy)*C.z;float s=sin(C.w),t=cos(C.w);z=vec2(z.x*t-z.y*s,z.x*s+z.y*t)+o;}gl_Position=vec4(z/R*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}`;
  // w: kind, t, seed, additive
  const FQ=`precision highp float;varying vec2 v;varying vec4 k,w;uniform float T;${N}
  void main(){float id=floor(mod(w.x,100.)+.5),t=w.y,s=w.z,a=0.;vec3 c=k.rgb;float r=length(v),an=atan(v.y,v.x);
  if(id<.5){a=pow(max(0.,1.-r),2.2);c=mix(c,vec3(1.),a*a*.7);}
  else if(id<1.5){float y=v.y*3.2+v.x*v.x*1.1-.5;float pr=mix(-1.3,1.6,min(1.,t*2.2));float th=.34*(1.-v.x*v.x)*(1.-t*.7);float d=abs(y)/max(th,.001);a=(1.-smoothstep(.35,1.,d))*smoothstep(pr,pr-.35,v.x)*smoothstep(1.,.86,abs(v.x))*smoothstep(1.,.45,t);c=mix(c,vec3(1.),smoothstep(.7,.1,d));}
  else if(id<2.5){float R0=mix(.15,.92,t);float W=mix(.16,.02,t);a=smoothstep(W,0.,abs(r-R0))*(1.-t)*(t<=0.?0.:t<.12?.35+t*5.4:1.);c=mix(c,vec3(1.),a*.4);}
  else if(id<3.5){float g=floor((an+3.1416)/6.2832*90.);float h=h2(vec2(g,floor(T*18.)+s));a=step(.55,h)*smoothstep(.25+h*.45,1.05,r)*.85;}
  else if(id<4.5){float g=floor((v.y*.5+.5)*70.);float h=h2(vec2(g,s));float x=fract(v.x*.35*(.5+h)-T*(2.+h*4.)+h*7.);a=step(.5,h)*smoothstep(.0,.5,x)*smoothstep(1.,.95,x)*(.25+.75*h);}
  else if(id<5.5){float x=v.x*2.2;float y=v.y*2.5+s;float j=(no(vec2(y*2.2,floor(T*24.)+s))-.5)*1.5+(no(vec2(y*7.,floor(T*24.)+s*2.))-.5)*.5;float d=abs(x-j*(1.-abs(v.y)*.3));a=smoothstep(.16,.0,d)*smoothstep(1.,.9,abs(v.y));float gl=exp(-d*4.5)*.6;c=mix(c,vec3(1.),a);a=max(a,gl*smoothstep(1.,.5,abs(v.y))*smoothstep(1.,.6,abs(v.x)));a*=smoothstep(1.,.6,t);}
  else if(id<6.5){float n=fb(vec2(v.x*2.5,v.y*1.8+T*5.)+s);float wd=.62*(.6+.4*smoothstep(1.,-.6,-v.y))*smoothstep(0.,.15,t)*smoothstep(1.,.7,t);float d=abs(v.x)+(n-.5)*.55;a=smoothstep(wd,wd*.25,d);c=mix(c,vec3(1.,.95,.75),smoothstep(wd*.6,0.,d));a*=smoothstep(1.,.85,abs(v.y))*smoothstep(1.,.72,t);}
  else if(id<7.5){float hd=mix(-1.1,1.1,min(1.,t*3.));float n=no(vec2(v.x*9.-T*26.,s))*.3;float wd=.42*smoothstep(1.,.55,t)+.02;float d=abs(v.y)+n*.35;a=smoothstep(wd,wd*.3,d)*smoothstep(hd,hd-.1,v.x);c=mix(c,vec3(1.),smoothstep(wd*.65,wd*.2,d));}
  else if(id<8.5){float z=an+3.5*(1.-r)*(1.+t)+T*1.6;float n=fb(vec2(cos(z),sin(z))*2.2+r*3.-T*.6);float o=mix(.22,.8,t);float d=abs(r-o*(.86+n*.28));a=smoothstep(.16+t*.1,0.,d)*1.1;float inn=smoothstep(o,o*.4,r);c=mix(c,vec3(1.),smoothstep(.07,0.,d)*.9);c=mix(c,c*.25+vec3(1.)*pow(n,3.)*inn,inn*.8*(1.-smoothstep(.1,.0,d)));a=max(a,inn*.92);a*=smoothstep(1.,.92,r);}
  else if(id<9.5){float d=abs(v.x)*3.+abs(v.y);a=smoothstep(1.,.1,d)*(1.-t);c=mix(c,vec3(1.),smoothstep(.6,0.,d));}
  else if(id<10.5){vec2 q=v;q.x+=q.y*q.y*.4;float d=length(q*vec2(2.,1.));a=smoothstep(1.,.8,d)*smoothstep(1.,.7,t);c*=.75+.4*v.y;}
  else if(id<11.5){float n=fb(vec2(v.x*1.8+T*.09+s,v.y*1.6-T*.05));a=smoothstep(.32,.8,n)*(1.-r*r*.0)*smoothstep(-1.,.2,v.y)*smoothstep(1.,.6,abs(v.x));}
  else if(id<12.5){float g=no(vec2(an*5.+s*9.,s*3.));float g2=no(vec2(an*13.,s));float e=.34+.5*g*g+.18*g2;e*=smoothstep(0.,.2,t)*1.15;a=step(r,e)*step(t,.95);c=mix(c,vec3(1.),step(r,e*.68));a*=smoothstep(1.,.7,t);}
  else if(id<13.5){float g=floor((an+3.1416)*3.2);float j=h2(vec2(g,s));float l=abs(fract((an+3.1416)*3.2)-.5-(no(vec2(r*9.,g+s))-.5)*.7);a=smoothstep(.12,.02,l*r*1.6)*step(r,.35+j*.6)*smoothstep(1.,.5,t);}
  else if(id<14.5){a=1.;}
  else if(id<15.5){float e=mix(1.,.36,t);float d=abs(r-e);float in0=abs(r-.36);a=max(smoothstep(.035,.01,d),smoothstep(.022,.006,in0)*.9);float tick=step(.9,cos(an*4.))*smoothstep(.05,.02,abs(r-.42));a=max(a,tick);a=max(a,smoothstep(.36,.2,r)*0.12);a*=smoothstep(1.,.97,r);}
  else if(id<16.5){float n=fb(v*3.+s);float e=mix(-1.4,1.5,t)+ (n-.5)*.9;a=smoothstep(e+.02,e-.02,v.x*.8+v.y*.25);}
  else if(id<17.5){float h=.15+.45*sin(v.x*7.+T*7.+s)*.3+.1*sin(v.x*17.-T*9.+s)+.25*no(vec2(v.x*4.-T*5.,s));h*=smoothstep(0.,.2,t)*smoothstep(1.,.7,t)*1.8;float y=-v.y*.5+.5;a=step(y,h);c=mix(c,vec3(1.),smoothstep(h-.07,h,y));a*=.92*smoothstep(1.,.8,abs(v.x));}
  else if(id>20.5){float d=0.,f=1.;for(int i=0;i<5;i++){float h=h2(vec2(float(i)+s,s*3.));float g=float(i)*1.2566+h*.8;float e=dot(v,vec2(cos(g),sin(g)))/(.42+.4*h);if(e>d){d=e;f=.5+.85*h;}}a=smoothstep(1.,.94,d)*smoothstep(1.,.8,t);c*=f;}
  else if(id>19.5){float n=fb(vec2(v.x*2.+s,v.y*1.5+T*3.4+s*3.));float d=length(vec2(v.x*(1.35+.5*smoothstep(.4,-1.,v.y)),v.y*.86-.1))+(n-.5)*1.05+t*.55;a=smoothstep(.86,.6,d);c=mix(c*.8,vec3(1.,.82,.32),smoothstep(.62,.34,d));c=mix(c,vec3(1.,.98,.86),smoothstep(.34,.08,d));}
  else if(id>18.5){float n=fb(v*1.5+s*7.+vec2(0.,t*.9)),m=fb(v*3.1-s*5.);float d=r+(n-.5)*1.1+(m-.5)*.4;a=smoothstep(.95,.3,d)*smoothstep(0.,.1,t)*smoothstep(1.,.3,t);c*=.75+.75*m-.3*v.y;}
  else{float l=smoothstep(.2,-1.,v.y+v.x*.4);a=smoothstep(1.,.95,r);c=mix(c*.35,c+.35,l);c+=pow(max(0.,1.-length(v+vec2(.35,.4))*1.6),3.);}
  a*=k.a;gl_FragColor=vec4(c*a,a*(1.-w.w));}`;
  const VB=`attribute vec2 a;varying vec2 v,q;uniform vec4 O;void main(){q=a;v=(a-.5)*O.xy+.5+O.zw;gl_Position=vec4(a*2.-1.,0.,1.)*vec4(1.,-1.,1.,1.);}`;
  // F: a fight softens its place. xy blur, z how far it is pulled to the calm tone H, w how dark the edges go
  // A: a painting that moves. x clock, y how much its lamps and fires flicker, z ripples on the ground, w how far leaves and banners sway. J: x the horizon, y hot air above it, z clouds passing
  const FB=`precision highp float;varying vec2 v,q;uniform sampler2D S;uniform vec4 M,E,F,A;uniform vec3 H,J;float hh(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1.,0.)),f.x),mix(hh(i+vec2(0.,1.)),hh(i+1.),f.x),f.y)*2.-1.;}
  void main(){vec2 v=v;float up=smoothstep(J.x-.02,J.x-.24,v.y),gd=smoothstep(J.x+.015,J.x+.12,v.y),t=A.x;
  if(t>0.){v.x+=A.w*up*(sin(t*.9+v.y*7.+v.x*11.)+.5*sin(t*1.7+v.x*23.+v.y*5.));if(A.z>0.)v.x+=A.z*2.*gd*ns(vec2(v.x*9.,v.y*70.-t*1.5));if(J.y>0.)v.x+=J.y*1.6*exp(-pow((v.y-J.x+.05)/.1,2.))*ns(vec2(v.x*26.,v.y*60.+t*3.4));}
  vec3 c=texture2D(S,v).rgb;if(F.z>0.){vec2 r=F.xy*(1.-.7*smoothstep(.4,.95,q.y));c=c*2.+texture2D(S,v+r*vec2(1.,.4)).rgb+texture2D(S,v+r*vec2(-.4,1.)).rgb+texture2D(S,v-r*vec2(1.,.4)).rgb+texture2D(S,v-r*vec2(-.4,1.)).rgb;c+=texture2D(S,v+r*vec2(1.3,-1.6)).rgb+texture2D(S,v+r*vec2(1.6,1.3)).rgb+texture2D(S,v-r*vec2(1.3,-1.6)).rgb+texture2D(S,v-r*vec2(1.6,1.3)).rgb;c*=.1;}if(t>0.){float hot=smoothstep(.34,.8,c.r)*smoothstep(.06,.3,c.r-c.b),n=.6*ns(vec2(v.x*30.+t*1.3,v.y*22.+t*4.1))+.4*ns(vec2(v.x*13.-t*2.,t*7.));c*=1.+A.y*hot*n;c*=1.+J.z*up*ns(vec2(v.x*3.4+t*.09,v.y*5.+t*.03));c+=c*A.z*70.*gd*smoothstep(.22,.6,max(c.g,c.b))*ns(vec2(v.x*22.+t*.4,v.y*150.-t*2.2));}
  float l=dot(c,vec3(.3,.6,.1));c=mix(vec3(l),c,M.w)*M.rgb;c=mix(c,E.rgb,E.a);if(F.z>0.){vec2 d=(q-vec2(.5,.56))*vec2(1.5,1.9);float k=clamp(1.-dot(d,d),0.,1.);c=mix(c,H,F.z*(.15+.85*k))*(1.-F.w*(1.-k));}gl_FragColor=vec4(c,1.);}`;
  const mk=(v,f,at)=>{const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));gl.attachShader(p,o)}at.forEach((n,i)=>gl.bindAttribLocation(p,i,n));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const n=gl.getActiveUniform(p,i).name;u[n]=gl.getUniformLocation(p,n)}return{p,u}};
  this.pc=mk(VC,FC,['a']);this.pq=mk(VQ,FQ,['p','u','c','q']);this.pb=mk(VB,FB,['a']);
  const nx=14,ny=22,g=[],ix=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)g.push(i/nx,j/ny);for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const o=j*(nx+1)+i;ix.push(o,o+1,o+nx+1,o+1,o+nx+2,o+nx+1)}
  const buf=(t,d)=>{const b=gl.createBuffer();gl.bindBuffer(t,b);gl.bufferData(t,d,gl.STATIC_DRAW);return b};
  this.gb=buf(gl.ARRAY_BUFFER,new Float32Array(g));this.gi=buf(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix));this.gn=ix.length;this.bb=buf(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]));
  this.max=700;this.arr=new Float32Array(this.max*6*12);this.n=0;this.qb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,this.qb);gl.bufferData(gl.ARRAY_BUFFER,this.arr.byteLength,gl.DYNAMIC_DRAW);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);this.tex={};this.cam=[0,0,1,0];this.T=0;return true},
 // a drawn fighter's sheet is large: a phone with little memory, or one that can't hold it, gets it at two thirds of the size
 fits(im){const gl=this.gl,big=im.height>3000,k=Math.min(1,big&&((navigator.deviceMemory??(navigator.maxTouchPoints?4:8))<=4||S.opt?.gfx==='save')?.66:1,gl.getParameter(gl.MAX_TEXTURE_SIZE)/Math.max(im.width,im.height));if(k===1)return im;const c=document.createElement('canvas');c.width=Math.floor(im.width*k);c.height=Math.floor(im.height*k);const x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(im,0,0,c.width,c.height);return c},
 // the sheets of tools/packed.py go to the graphics chip as they are, if it can read them (nearly every phone can) and the browser can unzip them
 get astc(){return this._as??=!!(window.DecompressionStream&&this.gl.getExtension('WEBGL_compressed_texture_astc'))},
 async pack(name,z,near){const b=Uint8Array.from(atob(z.z),c=>c.charCodeAt(0)),d=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()),gl=this.gl,t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.compressedTexImage2D(gl.TEXTURE_2D,0,0x93B4,z.w,z.h,0,d);const f=near?gl.NEAREST:gl.LINEAR;for(const[a,v]of[[gl.TEXTURE_MIN_FILTER,f],[gl.TEXTURE_MAG_FILTER,f],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,v);this.tex[name]={t,a:z.w/z.h,w:z.w,h:z.h,pk:1}},
 load(name,src,near){return new Promise((ok,no)=>{const im=new Image();im.onload=()=>{const gl=this.gl,t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,this.fits(im));for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,near?gl.NEAREST:gl.LINEAR],[gl.TEXTURE_MAG_FILTER,near?gl.NEAREST:gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);this.tex[name]={t,a:im.width/im.height};ok()};im.onerror=()=>no(Error('art '+name));im.src=src})},
 size(){const c=this.cv,d=Math.min(this.dpr,devicePixelRatio||1)*(this.z||1),w=c.clientWidth||1,h=c.clientHeight||1;let pw=Math.round(w*d),ph=Math.round(h*d);const m=Math.min(1,(this.dpr>2?2200:1700)/pw);pw=Math.round(pw*m);ph=Math.round(ph*m);if(c.width!==pw||c.height!==ph||!this.fb){c.width=pw;c.height=ph;this.targets(pw,ph)}this.H=900;this.W=900*w/h},
 bg(name,o={}){this.flush();const gl=this.gl,t=this.tex[name];gl.useProgram(this.pb.p);const u=this.pb.u;const ca=this.W/this.H,z=o.zoom||1.15;let sx=1/z,sy=1/z;if(ca<t.a)sx*=ca/t.a;else sy*=t.a/ca;gl.uniform4f(u.O,sx,sy,o.x||0,o.y||0);gl.uniform4f(u.M,...(o.tint||[1,1,1]),o.sat??1);gl.uniform4f(u.E,...(o.over||[0,0,0,0]));const lv=o.live;gl.uniform4f(u.A,lv?this.T%600+1:0,...(lv?lv.slice(0,3):[0,0,0]));gl.uniform3f(u.J,...(lv?[lv[5]||.36,lv[3],lv[4]]:[0,0,0]));const c=o.calm;gl.uniform4f(u.F,.0017,.0017*t.a,c?c[3]:0,c?c[4]:0);gl.uniform3f(u.H,...(c?c.slice(0,3):[0,0,0]));gl.bindTexture(gl.TEXTURE_2D,t.t);this.at([[0,2,0,0]],this.bb);const fade=o.alpha??1;if(fade<1){gl.enable(gl.BLEND);gl.blendColor(0,0,0,fade);gl.blendFunc(gl.CONSTANT_ALPHA,gl.ONE_MINUS_CONSTANT_ALPHA)}gl.drawArrays(gl.TRIANGLE_STRIP,0,4);if(fade<1)gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)},
 at(l,b){const gl=this.gl;gl.bindBuffer(gl.ARRAY_BUFFER,b);for(let i=0;i<4;i++){if(l[i]){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,l[i][1],gl.FLOAT,false,l[i][2],l[i][3])}else gl.disableVertexAttribArray(i)}},
 ch(id,o){this.flush();const gl=this.gl,t=this.tex[id];if(!t)return;gl.useProgram(this.pc.p);const u=this.pc.u,f=o.face||[44,21];gl.uniform2f(u.R,this.W,this.H);gl.uniform4f(u.P,o.x,o.y,o.w,0);gl.uniform4f(u.D,o.lean||0,o.sq||0,0,o.flip?-1:1);gl.uniform4f(u.C,...(o.fixed?[0,0,1,0]:this.cam));gl.uniform2f(u.F,f[0]/100,f[1]/100);gl.uniform1f(u.T,(o.still?0:this.T)+(o.ph||0));
  gl.uniform4f(u.K,...(o.fc||[1,1,1]),o.flash||0);gl.uniform4f(u.L,...(o.rim||[0,0,0]),1);gl.uniform4f(u.M,...(o.tint||[1,1,1]),o.dis||0);gl.uniform4f(u.E,...(o.over||[0,0,0,0]));gl.uniform1f(u.B,o.fade??.14);
  gl.uniform1f(u.Q,o.alpha??1);const hd=t.hr&&o.w>700&&this.tex[id.replace('.cut','.hd')];gl.uniform4f(u.HR,...(hd?t.hr:[0,0,0,0]));gl.uniform1i(u.S,0);gl.uniform1i(u.HD,1);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,hd?hd.t:t.t);gl.activeTexture(gl.TEXTURE0);
  gl.bindTexture(gl.TEXTURE_2D,t.t);this.at([[0,2,0,0]],this.gb);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,this.gi);gl.drawElements(gl.TRIANGLES,this.gn,gl.UNSIGNED_SHORT,0)},
 // x,y centre; w,h half sizes
 q(kind,x,y,w,h,rot,col,al,t=0,seed=0,add=1,fixed=0){if(this.n>=this.max)this.flush();const s=Math.sin(rot),c=Math.cos(rot),A=this.arr;let o=this.n*72;for(const[a,b]of[[-1,-1],[1,-1],[-1,1],[1,-1],[1,1],[-1,1]]){const px=a*w,py=b*h;A[o++]=x+px*c-py*s;A[o++]=y+px*s+py*c;A[o++]=a;A[o++]=b;A[o++]=col[0];A[o++]=col[1];A[o++]=col[2];A[o++]=al;A[o++]=kind+(fixed?100:0);A[o++]=t;A[o++]=seed;A[o++]=add}this.n++},
 full(kind,col,al,t=0,seed=0,add=1){this.q(kind,this.W/2,this.H/2,this.W/2,this.H/2,0,col,al,t,seed,add,1)},
 flush(){if(!this.n)return;const gl=this.gl;gl.useProgram(this.pq.p);gl.uniform2f(this.pq.u.R,this.W,this.H);gl.uniform4f(this.pq.u.C,...this.cam);gl.uniform1f(this.pq.u.T,this.T%97);this.at([[0,2,48,0],[0,2,48,8],[0,4,48,16],[0,4,48,32]],this.qb);gl.bufferSubData(gl.ARRAY_BUFFER,0,this.arr.subarray(0,this.n*72));gl.drawArrays(gl.TRIANGLES,0,this.n*6);this.n=0}
};
