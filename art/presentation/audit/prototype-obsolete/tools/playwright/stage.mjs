import { chromium } from '/workspace/veilforgev2/node_modules/playwright/index.mjs';
const ids=['nyxara','kael','seraphine','vorr','mira','rook','lunette','jin','halden','brine','ylva','ivyne','puck','aoi','pell','sable','dren','toma','wynn'];
const owned=Object.fromEntries(ids.map(id=>[id,{id,level:20,exp:0,stars:1}]));
const mk=(party)=>({state:{shards:5000,medals:50,owned,party,featuredPity:3,standardPity:0,featuredGuarantee:false,clears:{'1-1':1},claimedBundles:[],lastDaily:null,dailySingle:null,seenIntro:true,sound:false,accountExp:500,history:[]},version:0});
const browser=await chromium.launch();
for (const [w,h] of [[390,844],[360,640]]){
 const c=await browser.newContext({viewport:{width:w,height:h},deviceScaleFactor:2});
 await c.addInitScript(s=>{localStorage.setItem('veilforge-save-v1',s)},JSON.stringify(mk(['nyxara','kael','pell','aoi','brine'])));
 const p=await c.newPage();
 await p.goto('http://127.0.0.1:8080/');await p.waitForTimeout(5000);
 await p.getByRole('button',{name:'Rifts',exact:true}).last().click();await p.waitForTimeout(800);
 await p.locator('section button').nth(0).click(); await p.waitForTimeout(1200);
 const st = await p.evaluate(()=>{const e=[...document.querySelectorAll('div')].find(d=>d.className.includes('h-[48dvh]'));const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(v=>Math.round(v*10)/10)});
 console.log(w+'x'+h, JSON.stringify(st));
 await p.screenshot({path:'/workspace/stagehand-p2/battle-now-'+w+'x'+h+'.png'});
 await c.close();
}
await browser.close();