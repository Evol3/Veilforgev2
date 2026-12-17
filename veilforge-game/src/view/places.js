// The painted places of the Seamlands (tools/places). They stand behind menus, story and battles, so no screen gives a character away.
ART.p={};
const useP=k=>{const i=PUSED.indexOf(k);if(i===PUSED.length-1&&i>=0)return;if(i>=0)PUSED.splice(i,1);PUSED.push(k)};
const needP=k=>{useP(k);return once('p-'+k,async()=>{await RAW('p-'+k);await G.load('p.'+k,ART.p[k]);while(PUSED.length>MAXPL){const o=PUSED.shift();if(G.tex['p.'+o]){G.gl.deleteTexture(G.tex['p.'+o].t);delete G.tex['p.'+o]}delete WAIT['p-'+o]}})};
// hz: where the horizon is in each picture
const HORIZ={city:.6,academy:.36,harbour:.4,dock:.36,snow:.36,market:.38,moonwell:.38,tower:.38,road:.36,festival:.38,forest:.36,storm:.38,ashen:.38,hollow:.36,forge:.4};
// nobody fights on open water or in the hub's skyline
const ARENA={harbour:'dock',city:'market'};
// the light of each place falls on the fighters in it, so they belong there
// bright places are drawn darker in a fight, so that fighters and effects stay readable
const PDIM={snow:.74,dock:.8,academy:.84,road:.86,forest:.88,tower:.9};
const PLIGHT={market:[1.06,.95,.84],festival:[1.02,.92,1.06],storm:[.9,.9,.98],ashen:[1.1,.88,.8],snow:[.94,1,1.1],forest:[.88,1.02,.88],hollow:[.95,.86,1.12],moonwell:[.82,.9,1.14],dock:[1.04,.97,.9],harbour:[1.04,.97,.9],road:[1.05,.97,.88],academy:[.96,1,1.02],tower:[.92,.94,1.06],forge:[1.1,.92,.82]};
// one place for each chapter, for menus. Scenes carry their own
const CHP=['','academy','moonwell','festival','tower','snow','ashen','forest','ashen','storm','hollow'],ARMP={ash:'ashen',rime:'snow',thorn:'forest',oni:'storm',void:'hollow'},ELP={fire:'ashen',water:'dock',grass:'forest',storm:'storm',void:'hollow'};
const chPlace=n=>CHP[n]||'city';
const stagePlace=g=>g.kind==='story'?SCENES[g.i].stage:g.kind==='tower'?ARMP[g.army]:g.kind==='stage'?g.i>7?'ashen':['academy','market','dock','snow','market','road','ashen','moonwell'][g.i]:g.kind==='trial'?ELP[trialEl(dayNow())]:ELP[byId[g.boss].el];
// at: how far down the screen its horizon should be
function scene(k,o={}){if(!G.tex['p.'+k]){needP(k);const b=o.old||'city';if(G.tex['p.'+b]&&b!==k)return scene(b,{...o,old:b});G.q(K.fill,G.W/2,450,G.W,450,0,[.16,.13,.36],1,0,0,0);return}
 useP(k);const z=o.z||1.14,d=o.dim??.94,vis=1/z,hz=HORIZ[k],at=o.at,top=at==null?clamp(.5-vis/2+(o.y||0),0,1-vis):clamp(hz-at*vis,0,1-vis);G.bg('p.'+k,{zoom:z,x:o.x||0,y:top+vis/2-.5,tint:(o.tint||[1,1,1]).map(v=>v*d)})}
// behind the menus: drifts slowly, and swings in when the place changes
const Back={k:null,was:null,t:9,dir:1,
 of(){const t=UI.tab;return t==='home'?'city':UI.det||t==='roster'||t==='party'?'academy':t==='story'?chPlace(UI.ch):t==='stages'?UI.sp===2?'tower':UI.sp===1?'ashen':'road':t==='events'?UI.ev==='raid'?ELP[byId[raidBoss(dayNow())].el]:UI.ev==='trial'?ELP[trialEl(dayNow())]:'festival':t==='shop'?'market':t==='weapons'?'forge':t==='history'?'moonwell':'city'},
 draw(dt,o={}){const k=this.of();if(k!==this.k){if(G.tex['p.'+k]){this.was=this.k;this.k=k;this.t=0;this.dir=UI.dir||1}else{needP(k);if(!this.k)return scene(k)}}this.t+=dt;const q=ease.out(clamp(this.t/.8,0,1));scene(this.k,{z:1.16+(1-q)*.22+Math.sin(G.T*.11)*.015,x:Math.sin(G.T*.07)*.02+(1-q)*.07*this.dir,y:Math.sin(G.T*.09)*.01,...o})}};
// A fighter's whole painting in a slanted frame. Nothing is cut out, so nothing can be cropped badly.
// When real transparent cut-outs arrive from the art side, draw those here instead
function person(id,o){const t=G.tex[id+'.full'];if(!t)return;if(!G.pfr)G.pfr=G.prog('attribute vec2 a;uniform vec2 R;uniform vec4 P,C;varying vec2 v;void main(){v=a;vec2 p=P.xy+a*P.zw;vec2 c=R*.5;p=(p-c-C.xy)*C.z+c;gl_Position=vec4(p/R*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}','precision mediump float;varying vec2 v;uniform sampler2D S;uniform vec4 M,F,Y,L;void main(){float y=(v.y-Y.x)/Y.y;float s=(y-.5)*F.x;float x=v.x+s;float w=F.y;float d=min(x-w,1.-w-x);float e=smoothstep(0.,.004,d);float b=1.-smoothstep(.0,.006,abs(d-.012));vec3 c=mix(texture2D(S,v).rgb,vec3(1.),F.z)*M.rgb;c=mix(c,L.rgb*M.rgb,b);c+=L.rgb*.35*(1.-smoothstep(0.,.05,d))*M.rgb;e*=M.a;gl_FragColor=vec4(c*e,e);}',['a']);
 G.flush();const gl=G.gl,u=G.pfr.u,f=byId[id].face,w=Math.max(o.w*1.12,900*t.a*1.02),h=w/t.a,y=clamp((o.fy??300)-f[1]/100*h,900-h,0)+(o.dy||0)*0;gl.useProgram(G.pfr.p);gl.uniform2f(u.R,G.W,G.H);gl.uniform4f(u.P,o.x-w/2,y,w,h);gl.uniform4f(u.C,...G.cam);gl.uniform4f(u.M,...(o.tint||[1,1,1]),o.alpha??1);gl.uniform4f(u.F,.16,.085,o.flash||0,0);gl.uniform4f(u.Y,-y/h,900/h,0,0);gl.uniform4f(u.L,...elc(id).map(v=>v*.6+.4),0);gl.bindTexture(gl.TEXTURE_2D,t.t);G.at([[0,2,0,0]],G.bb);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
