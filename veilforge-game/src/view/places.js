// The painted places of the Seamlands (tools/places). They stand behind menus, story and battles, so no screen gives a character away.
ART.p={};
const useP=k=>{const i=PUSED.indexOf(k);if(i===PUSED.length-1&&i>=0)return;if(i>=0)PUSED.splice(i,1);PUSED.push(k)};
const needP=k=>{useP(k);return once('p-'+k,async()=>{await RAW('p-'+k);await G.load('p.'+k,ART.p[k]);while(PUSED.length>MAXPL){const o=PUSED.shift();if(G.tex['p.'+o]){G.gl.deleteTexture(G.tex['p.'+o].t);delete G.tex['p.'+o]}delete WAIT['p-'+o]}})};
// hz: where the horizon is in each picture
const HORIZ={siege:.36,wreck:.36,throne:.37,undercroft:.36,grove:.33,icethrone:.4,city:.6,academy:.36,harbour:.4,dock:.36,snow:.36,aurora:.43,market:.36,moonwell:.35,tower:.34,road:.38,festival:.37,forest:.34,storm:.35,ashen:.36,hollow:.36,forge:.36,academyn:.39,dockn:.36,office:.36,hall:.36,moonlake:.4,roof:.36,alley:.36,dockship:.36,raid:.36,moonroof:.46};
// nobody fights on open water or in the hub's skyline
const ARENA={harbour:'dock',city:'market'};
// the light of each place falls on the fighters in it, so they belong there
// bright places are drawn darker in a fight, so that fighters and effects stay readable
const PDIM={siege:.78,icethrone:.8,snow:.74,aurora:.8,dock:.8,academy:.85,road:.86,forest:.88,tower:.9};
// how each painting itself moves, see FB in gl.js: [lamps and fires flicker, water on the ground, leaves sway, hot air, clouds pass]
const STIR={siege:[.5,0,0,.0011,.16],wreck:[.3,.0011,0,0,.1],throne:[.35,0,0,.0004,.06],undercroft:[.45,0,0,0,0],grove:[.3,0,.0012,0,.08],icethrone:[.2,.0004,0,0,.14],city:[.4,0,0,0,.12],academy:[0,0,.0011,0,.1],academyn:[.4,0,.0009,0,.12],harbour:[.15,.0008,0,0,.12],dock:[.15,.0009,0,0,.12],dockn:[.45,.0011,0,0,.14],snow:[.3,0,.0005,0,.1],aurora:[.3,.0004,.0004,0,.2],market:[.45,.0004,.0005,0,.08],moonwell:[.3,.0011,0,0,.14],tower:[.35,0,0,0,.14],road:[0,0,.0012,0,.12],festival:[.5,.0004,.0006,0,.08],forest:[0,0,.0012,0,.1],storm:[.3,.0008,.0006,0,.22],ashen:[.2,0,0,.0014,.16],hollow:[.4,0,0,.0008,.18],forge:[.6,0,0,.0016,.05],office:[.35,0,0,0,0],hall:[.4,0,0,.0006,.04],moonlake:[.3,.0012,.0004,0,.12],roof:[0,.0004,.0008,0,.12],alley:[.6,0,0,.0012,.1],dockship:[.35,.0009,0,0,.12],raid:[.6,0,0,.0014,.14],moonroof:[.6,.0009,0,.0012,.18]};
const PLIGHT={siege:[1.1,.92,.84],wreck:[1.05,.98,.86],throne:[1.08,.92,.9],undercroft:[1.08,.96,.82],grove:[.86,1.04,.9],icethrone:[.95,1.02,1.1],market:[1.08,.94,.82],festival:[1.06,.96,.9],storm:[.9,.9,.98],ashen:[1.1,.88,.8],snow:[.94,1,1.1],aurora:[.95,1.02,1.1],forest:[.88,1.02,.88],hollow:[.95,.86,1.12],moonwell:[.82,.9,1.14],dock:[1.08,.96,.84],harbour:[1.04,.97,.9],road:[1.05,.97,.88],academy:[.96,1,1.02],tower:[1.04,.98,.9],forge:[1.1,.92,.82],academyn:[.78,.84,1.08],dockn:[.78,.84,1.08],hall:[1.08,.94,.82],office:[.84,.92,1.04],roof:[1.12,.92,.78],alley:[1.1,.92,.82],dockship:[1.04,.94,.88],raid:[.82,1.04,.92],moonlake:[.92,.9,1.1],moonroof:[1.06,.95,.96]};
// behind a fight every place goes soft, paler in the middle and darker at the edges, so dark and light fighters both stand out
// painted by hand with a calm floor of their own, so they need less of it
const OILS=['road','moonwell','dockn','academyn','market','dock','academy','storm','tower','ashen','forest','festival','hollow','forge','wreck','throne','siege','undercroft','grove','icethrone','office','hall','roof','alley','dockship','raid','moonlake'];
const CALM=k=>k==='aurora'?[.5,.68,.78,.16,.16]:[...(PLIGHT[k]||[1,1,1]).map((v,i)=>v**2*[.42,.4,.5][i]),...(OILS.includes(k)?[.2,.3]:[.36,.34])];
// one place for each chapter, for menus. Scenes carry their own
const CHP=['','academy','moonwell','festival','tower','snow','ashen','forest','ashen','storm','hollow'],ELP={fire:'ashen',water:'dock',grass:'forest',storm:'storm',void:'hollow'};
// where the tower, the Reliquary, the rift and the later road battles are fought: they walk through a few places, so two fights in a row look different
const WAYS={ash:['ashen','forge','siege','throne'],rime:['aurora','snow','icethrone'],thorn:['forest','grove','road'],oni:['storm','festival','wreck'],void:['hollow','tower','moonwell']};
const wayPlace=(a,i)=>{const l=(WAYS[a]||['ashen']).filter(k=>HORIZ[k]);return l[i%l.length]};
const ROADS=['academy','market','dock','aurora','market','road','ashen','moonwell','forest','storm','undercroft','tower','wreck','siege','forge','throne'];
const chPlace=n=>CHP[n]||'city';
const stagePlace=g=>g.kind==='duel'?'moonroof':g.kind==='story'?SCENES[g.i].stage:g.kind==='map'?g.at:g.kind==='fair'?'snow':g.kind==='tower'?wayPlace(g.army,g.i%10===9?0:g.i):g.kind==='relic'||g.kind==='run'?wayPlace(g.army,g.i??(parseInt(String(g.node).replace(/\D/g,''))||0)):g.kind==='stage'?HORIZ[ROADS[g.i]]?ROADS[g.i]:'ashen':g.kind==='trial'?ELP[trialEl(dayNow())]:ELP[byId[g.boss].el];
// at: how far down the screen its horizon should be
// places with a small silent film of themselves (tools/motion/loop.py). It is poured over the still picture frame by frame, so if it can't play the picture just stays
const LOOPS=['alley'],Loop={k:null,v:null,at:-1,off:0,
 pour(k){if(!LOOPS.includes(k)||calm())return;if(k!==this.k){this.v?.pause();const v=document.createElement('video');v.muted=v.loop=v.playsInline=true;v.setAttribute('playsinline','');v.src=`art/l-${k}.mp4`;this.k=k;this.v=v;this.at=-1}
  const v=this.v,g=G.gl;if(v.paused&&!v.error)v.play().catch(()=>{});clearTimeout(this.off);this.off=setTimeout(()=>v.pause(),400);
  if(v.readyState<2||v.currentTime===this.at)return;this.at=v.currentTime;g.bindTexture(g.TEXTURE_2D,G.tex['p.'+k].t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);try{g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,v)}catch{}}};
function scene(k,o={}){if(!G.tex['p.'+k]){needP(k);const b=o.old||'city';if(G.tex['p.'+b]&&b!==k)return scene(b,{...o,old:b});G.q(K.fill,G.W/2,450,G.W,450,0,[.16,.13,.36],1,0,0,0);return}
 useP(k);Loop.pour(k);const z=o.z||1.14,d=o.dim??.94,vis=1/z,hz=HORIZ[k.replace('_boss','')],at=o.at,top=at==null?clamp(.5-vis/2+(o.y||0),0,1-vis):clamp(hz-at*vis,0,1-vis);const st=calm()?null:STIR[k.replace('_boss','')];G.bg('p.'+k,{live:st&&[...st,hz],zoom:z,x:o.x||0,y:top+vis/2-.5,sat:o.sat,calm:o.calm,alpha:o.alpha,tint:(o.tint||[1,1,1]).map(v=>v*d)})}
// behind the menus: drifts slowly, and swings in when the place changes
const Back={k:null,was:null,t:9,dir:1,
 of(){const t=UI.tab;return t==='home'?'city':UI.det||t==='roster'||t==='party'?'academy':t==='story'?Trail.list?chPlace(UI.ch):Trail.place():t==='stages'?UI.sp===2?'tower':UI.sp===1?'ashen':'road':t==='events'?UI.ev==='raid'?ELP[byId[raidBoss(dayNow())].el]:UI.ev==='trial'?ELP[trialEl(dayNow())]:UI.ev==='relic'?'moonwell':'festival':t==='rift'?S.run?'hollow':'moonwell':t==='fair'?'snow':t==='shop'?'market':t==='weapons'?'forge':t==='history'?'moonwell':'city'},
 draw(dt,o={}){const k=this.of();if(k!==this.k){if(G.tex['p.'+k]){this.was=this.k;this.k=k;this.t=0;this.dir=UI.dir||1}else{needP(k);if(!this.k)return scene(k)}}this.t+=dt;const q=ease.out(clamp(this.t/.8,0,1));scene(this.k,{z:1.16+(1-q)*.22+Math.sin(G.T*.11)*.015,x:Math.sin(G.T*.07)*.02+(1-q)*.07*this.dir,y:Math.sin(G.T*.09)*.01,...o})}};
// One fighter standing in front of a place: menus and story. A soft light behind them, and a little breath in the pose
function person(id,o){if(!has(id))return;const c=elc(id),w=o.w*1.5;G.q(K.glow,o.x,430,o.w*.95,560,0,c.map(v=>v*.55+.1),.3*(o.alpha??1));paint(id,{x:o.x,w,fy:o.fy??280,dy:o.dy,alpha:o.alpha,tint:o.tint,flash:o.flash,flip:o.flip})}
