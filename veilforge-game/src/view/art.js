// Every fighter is one free-standing figure (.cut) and a sharper picture of the same face (.hd), from tools/cast. Art loads when it is needed, so the cast can grow without a longer start.
// phones close a page that holds too many pictures, so only the last few fighters and places stay in memory
const MAXART=12,MAXPL=5,PUSED=[];
ART.z={};const WAIT={},USED=[],RAW=id=>new Promise((ok,no)=>{const s=document.createElement('script');s.src='art/'+id+'.js';s.onload=()=>{s.remove();ok()};s.onerror=()=>{s.remove();no(Error('art '+id))};document.head.append(s)});
const once=(k,f)=>WAIT[k]||=f().catch(e=>{delete WAIT[k];console.warn(e.message)});
// full art, ready to draw. A picture that fails to load leaves a gap but never stops the game
function need(ids){ids=[...new Set(ids)].filter(id=>!byId[id].npc);for(const id of ids){const i=USED.indexOf(id);if(i>=0)USED.splice(i,1);USED.push(id)}
 const keep=new Set([...ids,UI.hero,UI.prev?.id,HERO]);for(let i=0;USED.length>MAXART&&i<USED.length;)if(keep.has(USED[i]))i++;else{const id=USED.splice(i,1)[0];delete WAIT[id];for(const k of[id+'.cut',id+'.hd'])if(G.tex[k]){G.gl.deleteTexture(G.tex[k].t);delete G.tex[k]}}
 for(const id of ids.slice(-3))if(byId[id].home)needP(byId[id].home);
 return Promise.all(ids.map(id=>once(id,async()=>{await RAW(id);const a=ART.u[id];delete ART.u[id];await Promise.all([G.load(id+'.cut',a.cut),a.hd&&G.load(id+'.hd',a.hd)]);if(a.hr&&G.tex[id+'.cut'])G.tex[id+'.cut'].hr=a.hr;if(!USED.includes(id)){for(const k of[id+'.cut',id+'.hd'])if(G.tex[k]){G.gl.deleteTexture(G.tex[k].t);delete G.tex[k]}}})))}
// A fighter, free-standing, with the eyes at x,fy. w is the width of the whole figure's picture, which is mostly air
function paint(id,o={}){if(!has(id))return;const u=byId[id],w=o.w*(u.full?.98:.8),f=u.face;G.ch(id+'.cut',{face:f,x:o.x+(.5-f[0]/100)*w*(o.flip?-1:1),y:(o.fy??330)+(o.dy||0)+(1-f[1]/100)*w*1.5,w,flip:o.flip,alpha:o.alpha,tint:o.tint,flash:o.flash,rim:o.rim,over:o.over,fade:u.full?.001:.02,lean:o.lean})}
// The painted sky over the city, in any colour. Used behind stories and battles
const SKYC={fire:[1.25,.62,.6],water:[.55,.85,1.2],grass:[.65,1,.8],storm:[1,.9,.85],void:[.95,.75,1.25]};
// the place a fighter calls home, behind them
function place(id,o={}){const c=SKYC[byId[id].el],d=o.dim??.8,h=byId[id].home;if(h&&G.tex['p.'+h]){const z=1.2+(o.z||0);scene(h,{z,x:o.x||0,y:-.02,dim:d,tint:c.map(v=>.6+v*.4)})}else if(G.tex['hub.bg'])G.bg('hub.bg',{zoom:1.1+(o.z||0),y:-.2,x:o.x||0,tint:c.map(v=>v*d)});else BG(id);G.q(K.mist,G.W/2,o.floor||880,G.W*.8,110,0,c.map(v=>v*.22),.8,0,1,0)}
const has=id=>!!G.tex[id+'.cut'];
// small pictures for cards
const thumb=id=>ART.t[id]?`background-image:url(${ART.t[id]});`:'';
// the sharp half-length picture of a fighter, for the tall panels. The last dozen stay in memory
// how far down the picture the hair, horns or crown begin (0 to 1), so every head can rise over its frame by the same amount
const HAIR={},headOf=src=>new Promise(done=>{const i=new Image();i.onerror=()=>done(.1);i.onload=()=>{const w=48,h=Math.round(48*i.height/i.width),c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0,w,h);try{const d=x.getImageData(0,0,w,h).data;for(let y=0;y<h*.5;y++){let n=0;for(let k=8;k<w-8;k++)if(d[(y*w+k)*4+3]>150)n++;if(n>3)return done(y/h)}}catch{}done(.1)};i.src=src});
const BUST={},bustOf=id=>BUST[id]?`background-image:url(${BUST[id]});`:'',bust=id=>once('b.'+id,async()=>{await RAW(id);const a=ART.u[id];delete ART.u[id];BUST[id]=a.hd||a.cut;HAIR[id]??=await headOf(BUST[id]);const l=Object.keys(BUST);if(l.length>12){const o=l.find(k=>k!==id&&!S.squad.includes(k));delete BUST[o];delete WAIT['b.'+o]}});
function fill(root){for(const e of root.querySelectorAll('[data-bust]')){const id=e.dataset.bust;if(!BUST[id])bust(id).then(()=>{if(BUST[id]){e.style.backgroundImage=`url(${BUST[id]})`;e.style.setProperty('--hy',HAIR[id])}})}for(const e of root.querySelectorAll('[data-pl]')){const k=e.dataset.pl;needP(k).then(()=>{if(ART.p[k])e.style.backgroundImage=`url(${ART.p[k]})`})}for(const e of root.querySelectorAll('[data-th]')){const id=e.dataset.th;const a=byId[id]?.army,f='t-'+(a?'army'+ARMIES.find(x=>x.id===a).p:byId[id]?.npc?'npc':'g'+Math.floor(UNITS.findIndex(u=>u.id===id)/8));if(!ART.t[id])once(f,()=>RAW(f)).then(()=>{if(ART.t[id])e.style.backgroundImage=`url(${ART.t[id]})`})}}
// a fighter's own backdrop, or a night sky in their colour
function BG(id,o={}){const h=byId[id].home;if(h&&G.tex['p.'+h])return G.bg('p.'+h,{...o,zoom:Math.max(1.08,(o.zoom||1.2)*.86)});const c=elc(id),t=o.tint||[1,1,1],W=G.W,x=W*(.72-(o.x||0)*1.4);G.sky({x,y:300,r:150,glow:.8*t[0],cloud:1,c1:c.map((v,i)=>(v*.07+.015)*t[i]),c2:c.map((v,i)=>(v*.34+.1)*t[i])});G.chunk(MOON.full[0],{x,y:300,r:150,tint:t.map((v,i)=>v*(.55+c[i]*.45))});G.sp('ruins',{x:W/2-(o.x||0)*W*.7,y:900,w:W*1.5,py:1,tint:t.map((v,i)=>v*(.6+c[i]))})}
