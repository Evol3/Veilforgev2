// Fighter art loads when it is needed, so the cast can grow without a longer start.
// phones close a page that holds too many pictures, so only the last few fighters and places stay in memory
const MAXART=8,MAXPL=4,PUSED=[];
const WAIT={},USED=[],RAW=id=>new Promise((ok,no)=>{const s=document.createElement('script');s.src='art/'+id+'.js';s.onload=()=>{s.remove();ok()};s.onerror=()=>{s.remove();no(Error('art '+id))};document.head.append(s)});
const once=(k,f)=>WAIT[k]||=f().catch(e=>{delete WAIT[k];console.warn(e.message)});
// full art, ready to draw. A picture that fails to load leaves a gap but never stops the game
function need(ids){ids=[...new Set(ids)].filter(id=>!byId[id].npc);for(const id of ids){const i=USED.indexOf(id);if(i>=0)USED.splice(i,1);USED.push(id)}
 const keep=new Set([...ids,UI.hero,UI.prev?.id,HERO]);for(let i=0;USED.length>MAXART&&i<USED.length;)if(keep.has(USED[i]))i++;else{const id=USED.splice(i,1)[0];delete WAIT[id];for(const k of[id+'.cut',id+'.bg',id+'.full'])if(G.tex[k]){G.gl.deleteTexture(G.tex[k].t);delete G.tex[k]}}
 return Promise.all(ids.map(id=>once(id,async()=>{await RAW(id);const a=ART.u[id];delete ART.u[id];await Promise.all([G.load(id+'.cut',a.cut),a.bg&&G.load(id+'.bg',a.bg),a.full&&G.load(id+'.full',a.full)]);if(!USED.includes(id)){for(const k of[id+'.cut',id+'.bg',id+'.full'])if(G.tex[k]){G.gl.deleteTexture(G.tex[k].t);delete G.tex[k]}}})))}
// the painted ultimate pictures
const needF=ids=>Promise.all([...new Set(ids)].filter(id=>!byId[id].npc).map(id=>once('f-'+id,async()=>{await RAW('f-'+id);if(!ART.f[id])return;await G.load(id+'.f',ART.f[id]);delete ART.f[id]})));
function dropF(keep){for(const k in G.tex)if(k.endsWith('.f')&&!keep.includes(k.slice(0,-2))){G.gl.deleteTexture(G.tex[k].t);delete G.tex[k];delete WAIT['f-'+k.slice(0,-2)]}}
// The whole painting as one picture with soft sides, so nothing is ever laid over a second copy of itself.
// x is its centre, w its width. The face sits near fy
function paint(id,o={}){const t=G.tex[id+(o.tall?'.f':'.full')];if(!t){G.ch(id+'.cut',{face:byId[id].face,x:o.x,y:1010,w:o.w*.8,alpha:o.alpha,tint:o.tint,flash:o.flash,fade:.02});return}if(!G.pn)G.pn=G.prog('attribute vec2 a;uniform vec2 R;uniform vec4 P;varying vec2 v;void main(){v=a;vec2 p=P.xy+a*P.zw;gl_Position=vec4(p/R*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}','precision mediump float;varying vec2 v;uniform sampler2D S;uniform vec4 M,F;void main(){float e=smoothstep(0.,F.x,v.x)*smoothstep(0.,F.y,1.-v.x);vec3 c=texture2D(S,v).rgb;c=mix(c,vec3(1.),F.z)*M.rgb;e*=M.a;gl_FragColor=vec4(c*e,e);}',['a']);
 G.flush();const gl=G.gl,u=G.pn.u,w=Math.max(o.w,600),h=w/t.a,f=byId[id].face,y=o.y??clamp((o.fy??330)-f[1]/100*h,900-h,0)+(o.dy||0);gl.useProgram(G.pn.p);gl.uniform2f(u.R,G.W,G.H);gl.uniform4f(u.P,o.x-w/2,y,w,h);gl.uniform4f(u.M,...(o.tint||[1,1,1]),o.alpha??1);gl.uniform4f(u.F,o.l??.3,o.r??.3,o.flash||0,0);gl.bindTexture(gl.TEXTURE_2D,t.t);G.at([[0,2,0,0]],G.bb);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)}
// The painted sky over the city, in any colour. Used behind stories and battles
const SKYC={fire:[1.25,.62,.6],water:[.55,.85,1.2],grass:[.65,1,.8],storm:[1,.9,.85],void:[.95,.75,1.25]};
function place(id,o={}){const c=SKYC[byId[id].el],d=o.dim??.8,n=id.charCodeAt(0)+id.charCodeAt(1);if(G.tex['hub.bg'])G.bg('hub.bg',{zoom:1.06+(n%5)*.07+(o.z||0),y:-.3+(n%4)*.045,x:(n%3-1)*.02+(o.x||0),tint:c.map(v=>v*d)});else BG(id);G.q(K.mist,G.W/2,o.floor||880,G.W*.8,110,0,c.map(v=>v*.22),.8,0,n,0)}
const has=id=>!!G.tex[id+'.cut'];
// small pictures for cards
const thumb=id=>ART.t[id]?`background-image:url(${ART.t[id]});`:'';
function fill(root){for(const e of root.querySelectorAll('[data-pl]')){const k=e.dataset.pl;needP(k).then(()=>{if(ART.p[k])e.style.backgroundImage=`url(${ART.p[k]})`})}for(const e of root.querySelectorAll('[data-th]')){const id=e.dataset.th;const a=byId[id]?.army,f='t-'+(a?'army'+ARMIES.find(x=>x.id===a).p:byId[id]?.npc?'npc':'g'+Math.floor(UNITS.findIndex(u=>u.id===id)/8));if(!ART.t[id])once(f,()=>RAW(f)).then(()=>{if(ART.t[id])e.style.backgroundImage=`url(${ART.t[id]})`})}}
// a fighter's own backdrop, or a night sky in their colour
function BG(id,o={}){if(G.tex[id+'.bg'])return G.bg(id+'.bg',o);const c=elc(id),t=o.tint||[1,1,1],W=G.W,x=W*(.72-(o.x||0)*1.4);G.sky({x,y:300,r:150,glow:.8*t[0],cloud:1,c1:c.map((v,i)=>(v*.07+.015)*t[i]),c2:c.map((v,i)=>(v*.34+.1)*t[i])});G.chunk(MOON.full[0],{x,y:300,r:150,tint:t.map((v,i)=>v*(.55+c[i]*.45))});G.sp('ruins',{x:W/2-(o.x||0)*W*.7,y:900,w:W*1.5,py:1,tint:t.map((v,i)=>v*(.6+c[i]))})}
