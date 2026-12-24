// What flies off a blow. Every element throws its own things: fire leaves flames, embers and black smoke, water splashes and drips, grass sheds leaves,
// storm crackles and rains hot sparks, void lets dark splinters and wisps rise. A plain weapon throws sparks and grit. V.parts (v.js) moves them.
//   blast(element or 'steel', x, y, {pw: strength 0.5 to 3, gy: where the ground is, dir: which way the blow went, dirt: colour of the ground})
const lit=(c,k)=>c.map(v=>v+(1-v)*k),shade=(c,k)=>c.map(v=>v*k);
const BLAST={
 fire(x,y,p,c){V.parts(5*p.pw,x,y+10,c,{k:K.flame,a:-1.57,sp:1.5,v:430,g:-520,s:42,d:.85,r:64*p.pw**.5,gr:.6,dr:2,al:.85,wait:.02});V.parts(12*p.pw,x,y,[1,.58,.16],{k:K.glow,a:-1.57,sp:1.5,v:640,g:-170,s:9,d:1.7,tb:420,r:40});V.parts(5*p.pw,x,y,[1,.7,.3],{k:K.spark,v:900,g:900,s:9,d:.7});V.parts(3*p.pw,x,y-20,[.2,.15,.15],{k:K.smoke,a:-1.57,sp:1,v:240,g:-170,s:46,d:1.5,gr:1.7,add:0,al:.4,r:50,wait:.26})},
 water(x,y,p,c){V.parts(16*p.pw,x,y,lit(c,.35),{k:K.spark,a:-1.57,sp:1.3,v:1000,g:1900,s:11,d:1,fl:p.gy,bn:.22});V.parts(8*p.pw,x,y,lit(c,.6),{k:K.glow,a:-1.57,sp:1.5,v:760,g:1500,s:13,d:.9,fl:p.gy,bn:.2});V.parts(2*p.pw,x,y,lit(c,.55),{k:K.smoke,v:260,g:40,s:50,d:.8,gr:1.3,add:.2,al:.32,r:50});for(let i=0;i<3;i++)V.f(K.ring,x+rnd(-60,60)*p.pw,p.gy+rnd(-6,8),90+i*34,20+i*8,0,lit(c,.5),.55,{delay:.16+i*.1,al:.8})},
 grass(x,y,p,c){V.parts(13*p.pw,x,y,c,{k:K.petal,v:900,g:170,s:16,d:1.6,tb:420,dr:2.4,add:0,r:20});V.parts(7*p.pw,x,y,shade(c,.62),{k:K.petal,v:700,g:200,s:12,d:1.6,tb:380,dr:2.2,add:0,r:26});V.parts(8*p.pw,x,y,lit(c,.4),{k:K.glow,a:-1.57,sp:1.5,v:440,g:-90,s:10,d:1.3,tb:200,r:40})},
 storm(x,y,p,c){for(let i=0;i<1+p.pw*2;i++){const a=rnd(-1.4,1.4);V.f(K.bolt,x+Math.sin(a)*110,y-Math.cos(a)*110,44,150,a,lit(c,.3),.2,{delay:i*.045})}V.parts(20*p.pw,x,y,lit(c,.4),{k:K.spark,v:1300,g:1500,s:10,d:.7,fl:p.gy,bn:.5});V.parts(6*p.pw,x,y,c,{k:K.glow,v:520,g:0,s:11,d:.8,tb:900,r:30})},
 void(x,y,p,c){V.parts(4*p.pw,x,y,shade(c,.34),{k:K.shard,v:1050,g:-90,s:20,d:1.1,dr:3,add:0,r:14});V.parts(3*p.pw,x,y,shade(c,.3),{k:K.smoke,v:300,g:-140,s:50,d:1.3,gr:1.4,add:0,al:.55,r:50});V.parts(12*p.pw,x,y,c,{k:K.glow,v:820,g:-260,s:12,d:1.3,tb:700,dr:2.6,r:22});V.f(K.ring,x,y,150*p.pw**.5,150*p.pw**.5,0,c,.42,{al:.7})},
 steel(x,y,p){const o={sp:.75,k:K.spark,a:p.dir<0?3.5:-.36,g:1500,fl:p.gy,bn:.45};V.parts(15*p.pw,x,y,[1,.86,.55],{...o,v:1400,s:10,d:.7});V.parts(7*p.pw,x,y,[1,.6,.24],{...o,sp:1.2,v:900,s:12,d:.9})}
};
// stones and dust, for blows that reach the ground
function grit(x,p){const c=p.dirt||[.5,.47,.44];V.parts(5*p.pw,x,p.gy-8,shade(c,.75),{k:K.shard,a:-1.57,sp:1,v:820,g:1900,s:15,d:1.2,fl:p.gy,bn:.36,add:0,r:40});for(const s of[-1,1])V.parts(2.4*p.pw,x+s*50,p.gy-2,lit(c,.12),{k:K.smoke,a:s>0?-.12:-3.02,sp:.2,v:760,g:-30,s:38,d:1,gr:1.5,dr:3,add:0,al:.3,r:12,flat:.55})}
function blast(el,x,y,o={}){const p={pw:1,gy:y+110,dir:1,...o},c=ELEMENTS[el]?hex(ELEMENTS[el].c):GOLD;BLAST[el](x,y,p,c);if(p.pw>=1.5)grit(x,p)}
