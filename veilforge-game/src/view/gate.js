// The moon gate: a ring of carved metal as tall as a tower, standing on a black sea, with a skin of light stretched across it.
// One picture computed by the graphics chip. The player's own swipes are cut into the skin, and at the end it breaks like glass.
const GC=[0,.07],GR=.365,GHZ=-.25,SEA=900*(.5-GHZ); // centre and radius in screen heights (up is positive), the waterline, and the waterline in stage units
const Gate={
 init(){this.p=G.prog('attribute vec2 a;varying vec2 v;void main(){v=a;gl_Position=vec4(a*2.-1.,0.,1.);}',`precision highp float;varying vec2 v;uniform vec4 A,B,C,D,O,S,K0,K1,K2;${NOISE}
  // A: aspect, time, size of the gate, distance travelled. B: cuts made, shatter 0-1, seconds since the last hit, light. C: colour of the skin. D: the light behind it. O: omen colour and strength. S: camera x, y, zoom, roll
  // K: one cut each: x, y, angle, how far it has run
  #define PI 6.28318
  mat2 rot(float a){float s=sin(a),c=cos(a);return mat2(c,-s,s,c);}
  vec4 cut(vec2 g,vec4 k,float i){if(k.w<=0.)return vec4(0.);vec2 q=rot(k.z)*(g-k.xy);float L=.43*k.w,t=q.x/L,tp=max(0.,1.-t*t);float w=(.011+.006*i)*tp*smoothstep(.0,.5,k.w);float d=abs(q.y+(no(vec2(q.x*26.,k.z*9.))-.5)*.014*tp)-w;return vec4(smoothstep(.004,-.004,d)*step(abs(t),1.),exp(-max(d,0.)*34.)*tp,exp(-max(d,0.)*9.)*tp,0.);}
  // a thin ring seen at a slant, with a bright bead running round it. Returns light, and whether this part is in front of the gate
  vec2 orbit(vec2 g,float R,float sq,float ro,float sp){vec2 q=rot(ro)*g;q.y/=sq;float r=length(q),a=atan(q.y,q.x)/PI;float l=smoothstep(.010,.0,abs(r-R))*.55;float f=fract(a-A.y*sp);l+=smoothstep(.016,.0,abs(r-R))*pow(f,14.)*2.2;l*=.55+.45*step(.3,fract(a*30.));return vec2(l,step(q.y,0.));}
  vec3 scene(vec2 p){float h=max(p.y-(${GHZ}),0.),T=A.y;vec3 hot=mix(D.rgb,vec3(1.),.62),col=C.rgb;vec2 g=(p-vec2(0.,${GC[1]}))/A.z;float r=length(g),a=atan(g.y,g.x);
    vec3 c=mix(col*.26+vec3(.08,.06,.2),vec3(.012,.014,.055),smoothstep(0.,.62,h));
    vec2 sg=p*30.,n=floor(sg);float s=h2(n);c+=vec3(.8,.88,1.)*step(.86,s)*smoothstep(.12,0.,length(fract(sg)-.5-(vec2(h2(n+2.),h2(n+4.))-.5)*.7))*(.4+.6*sin(T*1.9+s*80.))*smoothstep(.05,.4,h);
    float dp=1./(h+.13);vec2 cp=vec2(p.x*dp*.62,dp*.5+A.w*.55);float cl=fb(cp+fb(cp*1.9+T*.02)*.9),near=exp(-max(r-.3,0.)*2.1);float m1=smoothstep(.42,.82,cl);
    c=mix(c,mix(vec3(.05,.045,.13),mix(col,vec3(1.),.22),near*B.w)*(.5+near*1.7*B.w),m1*.82*smoothstep(0.,.09,h));c+=O.rgb*O.w*(m1*.75+exp(-h*6.)*.5);
    // light spilling out of the gate
    float ray=no(vec2(a*4.+2.,T*.22))*no(vec2(a*11.-4.,-T*.31));c+=mix(col,D.rgb,B.x*.28)*(exp(-max(r-.36,0.)*6.5)*.42+pow(ray,1.4)*exp(-r*1.7)*(.5+B.x*.55))*B.w;
    vec2 o1=orbit(g,.50,.30,.42,.07),o2=orbit(g,.565,.24,-.55,-.05);vec3 oc=mix(col,vec3(1.),.5);c+=oc*(o1.x*(1.-o1.y)+o2.x*(1.-o2.y))*.9;
    // thin outer ring with eight beads
    float a8=abs(fract(a/PI*8.+T*.05)-.5)/8.*PI*r;c+=oc*(smoothstep(.004,.0,abs(r-.462))*.5+smoothstep(.013,.005,length(vec2(a8,r-.462)))*1.2);
    if(r<.37){// the skin
      vec2 m=g*2.6;float w=fb(m*1.1+vec2(T*.05,-T*.07)),n1=fb(m*1.3+w*1.8+vec2(-T*.04,T*.05));float silk=pow(.5+.5*sin(n1*17.+r*8.-T*.8),4.);vec3 film=.5+.5*cos(PI*(n1*1.5+r*1.2+vec3(0.,.33,.67)+T*.03));
      vec3 k=col*(.20+.62*n1)+mix(col,vec3(1.),.3)*silk*.6+film*(.07+silk*.2)+mix(col,vec3(1.),.4)*pow(r/.365,6.)*.95+mix(col,vec3(1.),.45)*exp(-r*r*16.)*.22;k+=mix(col,vec3(1.),.5)*exp(-pow((r-B.z*.95)*13.,2.))*exp(-B.z*2.8)*1.1;
      vec4 q0=cut(g,K0,0.),q1=cut(g,K1,1.),q2=cut(g,K2,2.);float in_=max(q0.x,max(q1.x,q2.x)),gl=q0.y+q1.y+q2.y,wide=q0.z+q1.z+q2.z;
      // cracks: the edges of random cells, only near a cut until it all goes
      vec2 u=g*(7.5),id=floor(u),ci=id;float e1=9.,e2=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 o=id+vec2(x,y);float e=length(u-o-.12-.76*vec2(h2(o),h2(o+9.1)));if(e<e1){e2=e1;e1=e;ci=o;}else if(e<e2)e2=e;}
      float l=e2-e1,hc=h2(ci+3.3);vec3 back=D.rgb*(.55+.6*no(vec2(a*3.+T*.7,r*9.-T*3.)))+hot*exp(-r*5.5)*1.5+hot*pow(no(vec2(a*9.,T*.9)),3.)*1.4*smoothstep(0.,.2,r);
      k+=hot*(gl*1.15+wide*.28);k+=hot*smoothstep(.09,0.,l)*clamp(wide*1.1*B.x*.5,0.,1.)*1.1;k*=1.+(hc-.5)*.35*clamp(wide*B.x*.4,0.,1.);k=mix(k,hot*1.5+.2,in_);
      if(B.y>0.){float go=clamp((B.y*1.55-length(ci/7.5)*.75-hc*.3)/.5,0.,1.);float sh=step(go*.95,l+.02)*step(go,.97);vec3 gk=k*(.5+hc*1.1)+film*.25*hc+hot*smoothstep(.1,0.,abs(l-go*.95))*1.3;k=mix(back,gk,sh);}
      c=mix(c,k,smoothstep(.37,.364,r));}
    // the ring itself: rounded metal, lit from the upper left and from the skin, with carved signs that light up as you cut
    float t=(r-.395)/.032;if(abs(t)<1.15){vec3 N=vec3(g/max(r,.001)*t,sqrt(max(0.,1.-t*t)));float df=max(0.,dot(N,normalize(vec3(-.5,.75,.55))));vec3 mt=mix(vec3(.20,.19,.32),vec3(.42,.33,.22),.5+.5*sin(a*3.+1.))*(.35+df*1.7)+vec3(1.,.93,.8)*pow(df,14.)*1.1+mix(col,D.rgb,.3)*smoothstep(.6,-1.,t)*1.15*B.w+col*smoothstep(.5,1.,t)*.35;
      float seg=a/PI*28.+.5,fi=floor(seg);vec2 ru=vec2(abs(fract(seg)-.5)*2.,(t+.5));mt*=1.-.65*smoothstep(.9,1.,ru.x)*step(abs(t),.96);float on=step(fract(fi/28.+.75),B.x/3.+.001);
      if(ru.x<.62&&ru.y>0.&&ru.y<1.){vec2 gi=floor(ru*vec2(4.5,5.));float b=step(.48,h2(gi+fi*3.7));vec2 gf=abs(fract(ru*vec2(4.5,5.))-.5);b*=step(max(gf.x,gf.y),.44);mt=mix(mt,mix(vec3(.035,.03,.07),mix(col,vec3(1.),.6)*1.5,on*.9+.1*(.5+.5*sin(T*2.+fi))),b);}
      c=mix(c,mt,smoothstep(1.12,1.,abs(t)));}
    c+=oc*(o1.x*o1.y+o2.x*o2.y);return c;}
  void main(){vec2 p=(v-.5)*vec2(A.x,1.);p=rot(S.w)*p/S.z+vec2(S.x,-S.y);vec3 c;float H=${GHZ};
    if(p.y<H){float e=H-p.y,per=1./(e*2.6+.05);vec2 w=vec2(p.x*per*1.5,per*3.+A.w*5.);float n1=no(w*vec2(1.6,1.2)+A.y*.3),n2=no(w*vec2(5.,3.4)-A.y*.6);float rr=length(vec2(p.x,e*3.6)),rg=exp(-pow((rr-B.z*1.4)*8.,2.))*exp(-B.z*2.);
      c=scene(vec2(p.x+(n1-.5)*(.03+e*.34)+rg*.08,H+e*1.02+(n2-.5)*.12*(.25+e)+rg*.06))*(.74-e*.95)*vec3(.82,.88,1.1);c+=mix(C.rgb,vec3(1.),.5)*smoothstep(.62,.92,n1*.45+n2*.65)*exp(-p.x*p.x*3.)*.55*B.w;c+=mix(C.rgb,vec3(1.),.6)*rg*.8;}
    else c=scene(p);
    c+=mix(C.rgb,vec3(1.),.2)*exp(-abs(p.y-H)*38.)*exp(-p.x*p.x*1.6)*.35*B.w;float m=max(c.r,max(c.g,c.b));c*=(1.-exp(-m*1.12))/max(m,.001);gl_FragColor=vec4(c,1.);}`,['a'])},
 draw(o={}){const c=G.cam,k=o.col,b=o.back||k,m=o.omen||[0,0,0],cuts=o.cuts||[];Veil.go(this.p,(gl,u)=>{gl.uniform4f(u.A,G.W/900,G.T%600,o.size??1,(o.travel||0)%500);gl.uniform4f(u.B,o.n||0,o.shatter||0,o.age??9,o.light??1);gl.uniform4f(u.C,...k,1);gl.uniform4f(u.D,...b,1);gl.uniform4f(u.O,...m,o.om||0);gl.uniform4f(u.S,c[0]/900,c[1]/900,c[2],c[3]);for(let i=0;i<3;i++){const q=cuts[i];gl.uniform4f(u['K'+i],...(q?[q.x,q.y,q.a,q.k]:[0,0,0,0]))}})},
 // a swipe on the stage, turned into a cut on the skin. A tap cuts through the point that was tapped
 line(a,b,n){const s=[(a[0]-G.W/2)/900-GC[0],(450-a[1])/900-GC[1]],e=[(b[0]-G.W/2)/900-GC[0],(450-b[1])/900-GC[1]];let ang,x,y;if(Math.hypot(e[0]-s[0],e[1]-s[1])<.06){ang=[.5,-.62,1.2][n%3]+rnd(-.12,.12);x=s[0];y=s[1]}else{ang=Math.atan2(e[1]-s[1],e[0]-s[0]);x=(s[0]+e[0])/2;y=(s[1]+e[1])/2}const d=Math.hypot(x,y),f=d>.13?.13/d:1;return{x:x*f,y:y*f,a:ang,k:0}}
};
