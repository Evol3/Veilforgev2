// The world of the summon film: a curtain of light hanging over a night sea, and the flight through it.
const HZ=.27,SEA=900*(1-HZ); // the waterline, as a share of the screen from the bottom, and in stage units
const Veil={
 init(){const QV='attribute vec2 a;varying vec2 v;void main(){v=a;gl_Position=vec4(a*2.-1.,0.,1.);}';
  this.p=G.prog(QV,`precision highp float;varying vec2 v;uniform vec4 A,B,C,O,S;${NOISE}
  // A: aspect, time, pan up, zoom. B: cracks 0-3, open 0-1, seconds since the last hit, light. C: colour, calm. O: omen colour and strength. S: shift x, y, where the last cut was, shadow
  float curtain(vec2 p){float s=0.;for(int i=0;i<3;i++){float f=float(i);float x=p.x*(1.+f*.3)+sin(p.y*(1.5+f)+A.y*(.2+f*.06)+f*2.1)*.09+(no(vec2(p.x*1.6+f*5.,A.y*.13+p.y*.6))-.5)*.4;
    float k=no(vec2(x*8.+f*13.,p.y*.35-A.y*.1))*.62+no(vec2(x*30.+f*7.,p.y*.7+A.y*.16))*.38;s+=pow(k,2.6)*(1.25-f*.28);}return s;}
  vec3 world(vec2 p){float h=max(p.y,0.);vec3 hot=mix(C.rgb,vec3(1.),.55);
    vec3 c=mix(vec3(.085,.06,.2),vec3(.008,.008,.035),smoothstep(0.,.8,h));
    vec2 g=p*34.,n=floor(g);float s=h2(n);c+=vec3(.85,.9,1.)*step(.87,s)*smoothstep(.14,.0,length(fract(g)-.5-(vec2(h2(n+2.),h2(n+4.))-.5)*.7))*(.45+.55*sin(A.y*1.7+s*80.))*smoothstep(.04,.35,h);
    float cl=fb(vec2(p.x*1.3+A.y*.02,h*3.2)+fb(vec2(p.x*2.4,h*4.-A.y*.015)));c+=mix(vec3(.12,.1,.26),C.rgb*.35,.5)*smoothstep(.45,.9,cl)*(1.-smoothstep(.1,1.1,h))*.9;
    c+=O.rgb*O.w*(smoothstep(.35,.8,cl)*1.1+exp(-h*5.)*.5);
    float op=B.y,w=op*op*(.05+.95*op)*(.35+smoothstep(-.05,.5,h)*.9);float jag=((no(vec2(h*8.,3.))-.5)*.16+(no(vec2(h*27.,7.))-.5)*.05)*(1.-op*.4);float d=abs(p.x+jag)-w;
    vec2 q=vec2(p.x-sign(p.x)*min(w,.9)*.75,h);float env=exp(-q.x*q.x*1.25)*smoothstep(1.45,.25,h);
    float cu=curtain(q)*env*B.w;c+=C.rgb*cu*1.25+vec3(1.)*cu*cu*.34;c+=C.rgb*exp(-h*7.)*env*.4*B.w;
    vec2 cc=p-vec2(0.,.33);float r=length(cc);
    if(B.x>0.){float R=.07+B.x*.17;vec2 k=cc*(8.5-B.x);vec2 id=floor(k);float a=9.,b=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=id+vec2(x,y);float e=length(k-o-.12-.76*vec2(h2(o),h2(o+9.1)));if(e<a){b=a;a=e;}else if(e<b)b=e;}
      float l=(b-a),in_=smoothstep(R,R*.25,r+(h2(id)-.5)*.1);c+=(hot*smoothstep(.07,.0,l)*1.5+C.rgb*smoothstep(.4,.0,l)*.45)*in_;
      float an=atan(cc.y,cc.x);float ray=pow(no(vec2(an*5.+3.,A.y*.35))*no(vec2(an*13.,9.-A.y*.5)),1.6)*3.;c+=mix(C.rgb,hot,.4)*ray*exp(-r*2.8)*B.x*.17;c+=C.rgb*exp(-r*(10.-B.x*1.3))*B.x*.3;}
    c+=mix(C.rgb,vec3(1.),.3)*exp(-pow((r-B.z*1.3)*9.,2.))*exp(-B.z*2.6)*.9;
    if(op>0.){float in_=smoothstep(.02,-.03,d);float sw=no(vec2(p.x*3.+A.y*.6,h*5.-A.y*1.9));c=mix(c,mix(C.rgb*(.55+sw*.75),vec3(1.),.08+sw*sw*.75),in_);c+=mix(C.rgb,hot,.5)*exp(-abs(d)*(17.-op*9.))*min(1.,op*4.)*.9;}
    return c;}
  void main(){vec2 u=(v-.5)/A.w+vec2(S.x,-S.y)+.5;vec2 p=vec2((u.x-.5)*A.x,u.y-${HZ.toFixed(2)}+A.z);vec3 c;
    if(p.y<0.){float e=-p.y,per=1./(e*3.2+.07);float n1=no(vec2(p.x*per*2.2,per*4.5+A.y*.9)),n2=no(vec2(p.x*per*7.,per*11.-A.y*1.3));
      float rr=length(vec2(p.x-S.z,e*4.2)),rg=exp(-pow((rr-B.z*1.5)*9.,2.))*exp(-B.z*1.9);
      vec2 m=vec2(p.x+(n1-.5)*(.05+e*.42)+rg*.1,e*1.25+(n2-.5)*.09*(.3+e)+rg*.08);c=world(m)*(.66-e*.9)*vec3(.82,.88,1.12)+vec3(.01,.012,.04);
      c+=mix(C.rgb,vec3(1.),.4)*smoothstep(.7,.95,n1*.5+n2*.62)*exp(-p.x*p.x*2.)*.4*B.w;c+=mix(C.rgb,vec3(1.),.6)*rg*.8;}
    else c=world(p);
    c+=C.rgb*exp(-abs(p.y)*55.)*exp(-p.x*p.x*.8)*.3*B.w;float m=max(c.r,max(c.g,c.b));c*=(1.-exp(-m*1.05))/max(m,.001);gl_FragColor=vec4(c,1.);}`,['a']);
  this.w=G.prog(QV,`precision highp float;varying vec2 v;uniform vec4 A,C;${NOISE}
  // A: aspect, time, speed streaks, glow. C: colour, shift towards the centre
  void main(){vec2 p=(v-.5)*vec2(A.x,1.);float r=length(p)+.0001,a=atan(p.y,p.x)/6.28318+.5;vec3 c=mix(vec3(.012,.01,.045),C.rgb*.16,smoothstep(.9,.0,r));
    vec2 dr=p/r;float sw=fb(vec2(dr.x*2.2+log(r)*1.1-A.y*1.1,dr.y*2.2+4.+log(r)*.7-A.y*.8));c+=C.rgb*smoothstep(.42,.85,sw)*.5*smoothstep(0.,.35,r);
    for(int i=0;i<4;i++){float f=float(i),n=46.+f*38.;float id=floor(a*n),h=h2(vec2(id,f+2.));float z=fract(h*9.+A.y*(.7+h*.9));float R=z*z*z*1.5,len=.02+R*(.35+A.z*.5);float s=smoothstep(R-len,R,r)*step(r,R)*step(.5,h2(vec2(id+7.,f)));float g=1.-abs(fract(a*n)-.5)*2.;c+=mix(C.rgb,vec3(1.),h*.8)*s*g*g*z*1.5;}
    c+=mix(C.rgb,vec3(1.),.5)*(exp(-r*13.)*.9+exp(-r*4.2)*.3)*A.w;gl_FragColor=vec4(c,1.);}`,['a'])},
 go(pr,set){G.flush();const gl=G.gl;gl.useProgram(pr.p);set(gl,pr.u);G.at([[0,2,0,0]],G.bb);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)},
 // follows the same camera as everything drawn over it
 world(o={}){const c=G.cam,k=o.col||[.62,.42,1],m=o.omen||[0,0,0];this.go(this.p,(gl,u)=>{gl.uniform4f(u.A,G.W/900,G.T%600,o.pan||0,c[2]);gl.uniform4f(u.B,o.cracks||0,o.open||0,o.age??9,o.light??1);gl.uniform4f(u.C,...k,0);gl.uniform4f(u.O,...m,o.om||0);gl.uniform4f(u.S,c[0]/G.W,c[1]/900,o.at||0,0)})},
 flight(col,sp=.5,glow=1){this.go(this.w,(gl,u)=>{gl.uniform4f(u.A,G.W/900,G.T%600,sp,glow);gl.uniform4f(u.C,...col,0)})}
};
