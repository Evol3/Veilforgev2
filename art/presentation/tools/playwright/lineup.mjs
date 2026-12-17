import { chromium } from '/workspace/veilforgev2/node_modules/playwright/index.mjs';
const ids=['nyxara','kael','seraphine','vorr','mira','rook','lunette','jin','halden','brine','ylva','ivyne','puck','aoi','pell','sable','dren','toma','wynn'];
const owned=Object.fromEntries(ids.map(id=>[id,{id,level:20,exp:0,stars:1}]));
const mk=(party)=>({state:{shards:5000,medals:50,owned,party,featuredPity:3,standardPity:0,featuredGuarantee:false,clears:{},claimedBundles:[],lastDaily:null,dailySingle:null,seenIntro:true,sound:false,accountExp:500,history:[]},version:0});
const FIX = process.argv[2]==='fix';
const browser=await chromium.launch();
for (const vp of [{width:390,height:844},{width:360,height:640}]){
const c=await browser.newContext({viewport:vp,deviceScaleFactor:2});
await c.addInitScript(s=>{localStorage.setItem('veilforge-save-v1',s)},JSON.stringify(mk(['nyxara','kael','pell','aoi','brine'])));
const p=await c.newPage();await p.goto('http://127.0.0.1:8080/');await p.waitForTimeout(4000);
await p.getByRole('button',{name:'Pact',exact:true}).last().click();await p.waitForTimeout(800);
if (FIX) await p.addStyleTag({path:'/workspace/veilforgev2/art/presentation/framing/lineup-fix.css'});
await p.waitForTimeout(400);
const r=await p.evaluate(()=>{
 const grid=document.querySelector('div.grid.grid-cols-6'); const gr=grid.getBoundingClientRect();
 const head=grid.previousElementSibling.getBoundingClientRect();
 const codex=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='Codex'); const cr=codex.getBoundingClientRect();
 const hit=document.elementFromPoint(cr.x+cr.width/2,cr.y+cr.height/2);
 const slots=[...grid.querySelectorAll(':scope > button')].map(b=>{const s=b.querySelector('span');const ir=s.getBoundingClientRect();const lab=b.querySelector('span.mt-1');const lr=lab.getBoundingClientRect();const top=document.elementFromPoint(lr.x+lr.width/2, lr.y+lr.height/2);
  return {img:[ir.x,ir.y,ir.width,ir.height].map(Math.round), nameCovered: !!(top&&!b.contains(top)), visible: lr.bottom<=gr.bottom+1 && ir.y>=gr.y-1};});
 return {grid:[gr.y,gr.height,grid.scrollHeight].map(Math.round), headerBottom:Math.round(head.bottom), codexClickable: codex.contains(hit)||hit===codex, slots};
});
console.log(FIX?'FIX':'NOW', JSON.stringify(vp), JSON.stringify(r));
await p.screenshot({path:'/workspace/stagehand-p2/lineup-'+(FIX?'fix':'now')+'-'+vp.width+'x'+vp.height+'.png'});
await c.close();}
await browser.close();