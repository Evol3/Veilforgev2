// What moves in a battle place, over its painting: lightning, fog, lanterns, embers, light on water. Only shapes drawn by the machine, so it costs no download.
// Everything hangs on the clock (G.T), and `m`, 0 to 1, is how serious the fight has become: a boss with a new rule, or at half its health, brings it to 1.
// If a place has a second painting, `<name>_boss`, the first one fades into it as m rises. Without one, the place only gets darker and redder.
const BOSSP=['tower','storm','ashen','hollow','forest','aurora','throne','alley'];
const Living={m:0,to:0,hit:0,bolt:9,next:3,
 begin(k){this.hit=0;this.m=this.to=k==='alley'?1:0; /* the alley's fight begins with the tear already open */this.bolt=9;this.next=2+Math.random()*3;if(BOSSP.includes(k))needP(k+'_boss')},
 rouse(){if(!this.to)this.hit=calm()?0:1;this.to=1},
 // colours the picture before anything else is drawn
 back(k,dt,o){this.m+=(this.to-this.m)*Math.min(1,dt*2.4);this.hit=Math.max(0,this.hit-dt*1.5);const p=k+'_boss',m=this.m,red=BOSSP.includes(k)?0:m,f=Math.max(this.flash(),this.hit*1.6); /* a flash hides that the second painting is a little different */o.tint=[1+f*.5-red*.04,1+f*.54-red*.2,1+f*.66-red*.16];scene(k,o);if(m>.01&&BOSSP.includes(k)&&G.tex['p.'+p])scene(p,{...o,alpha:Math.min(1,m*1.05)})},
 flash(){const t=this.bolt;return calm()?0:t<.07?.8:t<.13?.15:t<.2?.55:t<.7?.55*(1-(t-.2)/.5):0},
 draw(k,dt){const W=G.W,T=G.T,m=this.m,Y=306,low=calm();this.bolt+=dt;
  const fog=(c,a,n=4,y=Y+26)=>{for(let i=0;i<(low?n>>1:n);i++){const w=W*(.3+hsh(i+7)*.22);G.q(K.glow,wrap(hsh(i)*W*1.8+T*(9+i*5),W+w*2)-w,y+hsh(i+3)*70-20+Math.sin(T*.3+i)*8,w,34+hsh(i+5)*30,0,c,a*(.7+.3*Math.sin(T*.4+i*2)),0,0,0)}},
   lamps=(n,c,y0,y1,a=.34)=>{for(let i=0;i<n;i++){const x=W*(hsh(i*3+1)<.5?hsh(i+11)*.34:1-hsh(i+11)*.34),fl=.72+.2*Math.sin(T*(2.1+hsh(i)*2)+i*5)+.08*Math.sin(T*13+i*9),r=46+hsh(i+2)*46;G.q(K.glow,x+Math.sin(T*.9+i)*5,y0+hsh(i+21)*(y1-y0),r,r,0,c,a*fl)}},
   rise=(n,c,v=60,s=5)=>{for(let i=0;i<(low?n>>1:n);i++){const d=.5+hsh(i+40),q=wrap(hsh(i)+T*v*d/700,1);G.q(K.glow,hsh(i+60)*W+Math.sin(T*d+i*2)*30,Y+260-q*520,s*d,s*d,0,c,.8*Math.sin(q*3.14))}},
   fall=(n,c,v=40,s=8)=>{for(let i=0;i<(low?n>>1:n);i++){const d=.6+hsh(i+40)*.8;G.q(K.petal,wrap(hsh(i+60)*W+T*26*d+Math.sin(T*.8+i*2)*50,W+40)-20,wrap(hsh(i)*960+T*v*d,960)-30,s*d,s*1.5*d,T*.9*d+i,c,.75,.2,0,0)}},
   glint=(n,c,y,h)=>{for(let i=0;i<n;i++){const p=.5+.5*Math.sin(T*(1.3+hsh(i)*2)+i*4);G.q(K.glow,hsh(i+30)*W,y+hsh(i+13)*h,18+hsh(i)*46,2,0,c,.55*p*p)}},
   heat=(c,a)=>G.q(K.glow,W/2,Y+10,W*.62,110+14*Math.sin(T*1.1),0,c,a*(.8+.2*Math.sin(T*2.3)));
  ({storm(){Living.next-=dt*(1+m*1.6);if(Living.next<0){Living.next=3.2+Math.random()*4.5;Living.bolt=0;Living.x=W*rnd(.12,.88);if(Math.random()<.6){A.far()}}if(Living.bolt<.2)for(let i=0;i<2;i++)G.q(K.bolt,Living.x+i*60,130,130,200,(i-.5)*.3,[.82,.9,1],1,Living.bolt*4,i+Living.x);fog([.34,.38,.5],.3);glint(12,[.7,.8,1],Y+80,240)},
   tower(){fog([.4,.44,.62],.2,3);for(let i=0;i<3;i++)G.q(K.glow,W*(.25+i*.26),240,60,420,.24,[.62,.72,1],.07+.03*Math.sin(T*.5+i*2));rise(14,[.75,.82,1],16,3)},
   ashen(){heat([1,.32,.08],.32+m*.3);rise(26+m*22|0,[1,.5,.16],90+m*60)},
   festival(){lamps(12,[1,.62,.26],90,300)},market(){lamps(10,[1,.68,.3],110,300)},
   alley(){heat([1,.42,.1],.26+m*.2);if(m>.4)G.q(K.glow,W*.5,Y-90,W*.13,230,0,[.6,.25,1],m*(.28+.12*Math.sin(T*1.6)));rise(16,[1,.62,.2],110,4);fog([.4,.34,.36],.16,3)},hall(){lamps(8,[1,.66,.3],140,240);fog([.5,.36,.22],.2,3)},office(){lamps(5,[.6,.8,1],60,90,.2)},roof(){fall(9,[1,.7,.45],36,7)},
   dockship(){glint(18,[1,.74,.4],Y-20,60);fog([.3,.2,.2],.16,3)},raid(){heat([.2,1,.6],.28+m*.24);rise(26+m*18|0,[.4,1,.7],90+m*50,5);fog([.16,.28,.24],.24,4)},moonlake(){glint(20,[.75,.6,1],Y-60,90);fog([.34,.36,.44],.26,4)},
   forge(){heat([1,.42,.1],.42+m*.2);rise(20,[1,.62,.2],120,4)},
   hollow(){const p=.5+.5*Math.sin(T*1.4);G.q(K.glow,W*mix(.535,.505,m),190,W*(.07+m*.1),230+m*70,0,[.6,.25,1],.3+p*.14+m*.1);rise(18,[.72,.42,1],34,5);fog([.2,.1,.34],.3,3)},
   forest(){for(let i=0;i<4;i++)G.q(K.glow,W*(.18+i*.21)+Math.sin(T*.13+i)*24,230,52+i*9,430,.32,m>.5?[1,.6,.3]:[.72,1,.62],.09+.05*Math.sin(T*.45+i*1.9));m>.5?rise(20,[1,.52,.18],80):fall(9,[.45,.72,.34],34,7)},
   academy(){fall(16,[1,.74,.84])},academyn(){lamps(7,[1,.74,.38],170,300,.26);fall(7,[.8,.62,.86],30,7)},
   dock(){glint(22,[1,.84,.56],Y-6,70)},dockn(){glint(22,[.7,.84,1],Y-6,70);fog([.26,.34,.5],.24,3)},
   moonwell(){glint(18,[.74,.88,1],Y+20,150);fog([.3,.4,.6],.24,3);rise(8,[.8,.9,1],14,4)},
   wreck(){fog([.4,.52,.48],.3,5);glint(20,[.62,.85,.74],Y+30,220)},
   throne(){for(let i=0;i<3;i++)G.q(K.glow,W*(.25+i*.25),220,54,400,.12,[1,.36,.26],.08+.04*Math.sin(T*.5+i*2)+m*.08);rise(16+m*20|0,[.8,.72,.7],m>.5?80:22,4);fog([.3,.26,.28],.22,3)},
   siege(){heat([1,.42,.16],.24+m*.2);rise(18,[1,.56,.22],80,4);fog([.3,.24,.34],.26,4)},
   undercroft(){lamps(8,[1,.68,.3],90,260);rise(8,[1,.8,.5],20,3)},
   grove(){rise(26,m>.5?[1,.5,.2]:[.6,1,.5],m>.5?80:24,5);fog([.16,.34,.24],.26,4)},
   icethrone(){for(let i=0;i<4;i++)G.q(K.glow,W*(.14+i*.24)+Math.sin(T*.2+i*1.7)*60,100,110,170,Math.sin(T*.17+i)*.25,m>.5?[1,.3,.4]:i%2?[.3,.8,1]:[.3,1,.8],.08+.05*Math.sin(T*.6+i*2.2));fog([.7,.82,.95],.26,4)},
   road(){fall(15,[.95,.46,.16],52)},snow(){fog([.8,.88,.98],.22,4)},
   aurora(){for(let i=0;i<5;i++)G.q(K.glow,W*(.1+i*.2)+Math.sin(T*.21+i*1.7)*70,120,110,190,Math.sin(T*.17+i)*.25,m>.5?[1,.25,.35]:i%2?[.3,.8,1]:[.3,1,.75],.09+.06*Math.sin(T*.6+i*2.2));fog([.72,.84,.95],.24+m*.2,4)}
  })[k]?.();
  if(m>.02)G.q(K.glow,W/2,Y-60,W*.8,200,0,[.8,.1,.12],m*(.12+.04*Math.sin(T*2.6)))}};
