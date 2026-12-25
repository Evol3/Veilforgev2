// Pixel effects. Shared ones live in x.js, weapons in x-wp.js; each fighter's own are in x-<id>.js, and only their owner can use one.
// V.x puts one on the stage: its anchor sits on x,y, and s is stage units per sheet pixel
const XF={};
const loadX=f=>once(f,async()=>{await RAW(f);const d=ART.x;ART.x=null;await Promise.all(Object.entries(d).map(async([k,j])=>{await G.load('x.'+k,j.src,true);FXI[k]={src:j.src,n:j.n,w:j.w,h:j.h,peak:j.peak};delete j.src;XF[k]=j}))});
const needX=ids=>Promise.all([loadX('x'),loadX('x-wp'),loadX('x-mo'),loadX('x-fx'),...[...new Set(ids)].filter(id=>KITFX[id]||MOTION.includes(id)).map(id=>loadX('x-'+id))]);
function dropX(keep){for(const id in KITFX)if(WAIT['x-'+id]&&!keep.includes(id)&&Object.values(KITFX[id]).every(k=>G.tex['x.'+k])){for(const k of Object.values(KITFX[id])){G.gl.deleteTexture(G.tex['x.'+k].t);delete G.tex['x.'+k];delete XF[k]}delete WAIT['x-'+id]}}
const SPELL={fire:'fire-burst',water:'ice-shard-burst',grass:'nature-thorn-bloom',storm:'lightning-strike',void:'void-rift'},SWING={heavy:'heavy-crescent-slash',blade:'sword-slash-arc',spear:'sword-slash-arc',dagger:'double-x-slash',chain:'double-x-slash',ranged:'hit-spark',focus:'hit-spark'};
const spell=id=>SPELL[byId[id].el],swing=id=>SWING[byId[id].npc?{foot:'blade',pike:'spear',wall:'heavy',bolt:'ranged',skulk:'dagger',acol:'focus',serg:'blade',brute:'heavy'}[byId[id].job]||'blade':TYPE_OF[id]];
// the effect an ultimate is built around: the fighter's own if they have one, or their element's
// OWNX: painted ones, from art/motion, for a redrawn fighter. The two skills are named one by one. e: what their weapon leaves in the air
const OWNX={kael:{u:'kael-slam',c:'kael-spark',s:['kael-spark','kael-lava']},seraphine:{u:'seraphine-stroke',c:'seraphine-page',s:['seraphine-petal','seraphine-line'],e:'seraphine-line'}};
const sigX=id=>OWNX[id]?.u||KITFX[id]?.u||spell(id),chargeX=id=>OWNX[id]?.c||KITFX[id]?.c||'charge-up',skillX=(id,ty)=>OWNX[id]?.s[ty==='s1'?1:0]||KITFX[id]?.s;
// the basic attack: the fighter's own, or the one for their weapon
const JOBX={foot:'broadsword-and-buckler',pike:'spear-thrust',wall:'tower-shield-bash',bolt:'longbow-shot',skulk:'dual-blade-flurry',acol:'staff-cast',serg:'katana-slash',brute:'hammer-smash-steam'},TYPEX={heavy:'greatsword-cleave',blade:'katana-slash',spear:'spear-thrust',dagger:'dual-blade-flurry',chain:'chain-flail-crack',ranged:'longbow-shot',focus:'staff-cast'};
const basicX=id=>KITFX[id]?.b||(byId[id].npc?JOBX[byId[id].job]:TYPEX[TYPE_OF[id]])||'katana-slash';
const TINTS=['sword-slash-arc','heavy-crescent-slash','double-x-slash','hit-spark','charge-up','battle-aura-gold','buff-power-up'];
// seconds from the start until it lands
const landX=(k,sp=1)=>XF[k]?(XF[k].hits[0]??XF[k].peak)/XF[k].fps/sp:0;
function drawX(k,t,x,y,s,o={}){const j=XF[k],tx=G.tex['x.'+k];if(!j||!tx)return;let f=Math.floor(t*j.fps);if(o.f!=null)f=o.f;else if(j.loop)f%=j.n;if(f<0||f>=j.n)return;
 if(!G.pxf)G.pxf=G.prog('attribute vec2 a;uniform vec2 R;uniform vec4 P,D,C,U;varying vec2 v;void main(){v=U.xy+a*U.zw;vec2 q=(a-D.xy)*P.zw;q.x*=D.w;float s=sin(D.z),o=cos(D.z);q=vec2(q.x*o-q.y*s,q.x*s+q.y*o);vec2 p=P.xy+q;vec2 c=R*.5;p=(p-c-C.xy)*C.z;s=sin(C.w);o=cos(C.w);p=vec2(p.x*o-p.y*s,p.x*s+p.y*o)+c;gl_Position=vec4(p/R*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}','precision mediump float;varying vec2 v;uniform sampler2D S;uniform vec4 M,E;void main(){vec4 c=texture2D(S,v);if(c.a<.04)discard;vec3 q=c.rgb/c.a;float l=max(q.r,max(q.g,q.b));q=mix(q,mix(M.rgb*l*1.25,vec3(1.),smoothstep(.82,1.,dot(q,vec3(.34)))),E.x);q=mix(q,vec3(1.),E.y);float a=c.a*M.a;gl_FragColor=vec4(q*a,a*(1.-E.z));}',['a']);
 G.flush();const gl=G.gl,u=G.pxf.u,c=o.col||[1,1,1];gl.useProgram(G.pxf.p);gl.uniform2f(u.R,G.W,G.H);gl.uniform4f(u.P,x,y,j.w*s,j.h*s);gl.uniform4f(u.D,j.ax/j.w,j.ay/j.h,o.rot||0,o.flip?-1:1);gl.uniform4f(u.C,...(o.fixed?[0,0,1,0]:G.cam));gl.uniform4f(u.U,(f%j.cols)/j.cols+.0002,Math.floor(f/j.cols)/j.rows,1/j.cols-.0004,1/j.rows);gl.uniform4f(u.M,...c,o.alpha??1);gl.uniform4f(u.E,o.col?.9:0,o.flash||0,o.add||0,0);gl.bindTexture(gl.TEXTURE_2D,tx.t);G.at([[0,2,0,0]],G.bb);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
V.x=function(k,x,y,s,o={}){const j=XF[k];if(!j)return;if(!o.hush)SX.play(k);const sp=o.sp||1;this.fx.push({x_:k,x,y,s,d:o.d||j.n/j.fps/sp,t:-(o.delay||0),sp,front:o.front??1,vx:o.vx||0,vy:o.vy||0,o:{...o,col:o.col||null}})};
