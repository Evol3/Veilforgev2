// The flight through the gate, after the skin breaks. The gate itself is in gate.js
const Veil={
 init(){const QV='attribute vec2 a;varying vec2 v;void main(){v=a;gl_Position=vec4(a*2.-1.,0.,1.);}';
  this.w=G.prog(QV,`precision highp float;varying vec2 v;uniform vec4 A,C;${NOISE}
  // A: aspect, time, speed streaks, glow. C: colour, shift towards the centre
  void main(){vec2 p=(v-.5)*vec2(A.x,1.);float r=length(p)+.0001,a=atan(p.y,p.x)/6.28318+.5;vec3 c=mix(vec3(.012,.01,.045),C.rgb*.16,smoothstep(.9,.0,r));
    vec2 dr=p/r;float sw=fb(vec2(dr.x*2.2+log(r)*1.1-A.y*1.1,dr.y*2.2+4.+log(r)*.7-A.y*.8));c+=C.rgb*smoothstep(.42,.85,sw)*.5*smoothstep(0.,.35,r);
    for(int i=0;i<4;i++){float f=float(i),n=46.+f*38.;float id=floor(a*n),h=h2(vec2(id,f+2.));float z=fract(h*9.+A.y*(.7+h*.9));float R=z*z*z*1.5,len=.02+R*(.35+A.z*.5);float s=smoothstep(R-len,R,r)*step(r,R)*step(.5,h2(vec2(id+7.,f)));float g=1.-abs(fract(a*n)-.5)*2.;c+=mix(C.rgb,vec3(1.),h*.8)*s*g*g*z*1.5;}
    c+=mix(C.rgb,vec3(1.),.5)*(exp(-r*13.)*.9+exp(-r*4.2)*.3)*A.w;gl_FragColor=vec4(c,1.);}`,['a'])},
 go(pr,set){G.flush();const gl=G.gl;gl.useProgram(pr.p);set(gl,pr.u);G.at([[0,2,0,0]],G.bb);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)},
 flight(col,sp=.5,glow=1){this.go(this.w,(gl,u)=>{gl.uniform4f(u.A,G.W/900,G.T%600,sp,glow);gl.uniform4f(u.C,...col,0)})}
};
