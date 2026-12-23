// Pictures of the profile: node e2e/profile.mjs width height tag [names]
import {open} from './open.mjs';const[w,h,tag]=[+process.argv[2]||844,+process.argv[3]||390,process.argv[4]||'p'],only=process.argv[5]?.split(',');const{b,p,errs,adv,shot}=await open(w,h),V=(f,a)=>p.evaluate(f,a);
const met=()=>V(()=>{__vf.Office.met=(d=>d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate())(new Date())}),pic=async(n,f,a,t=1.2)=>{if(only&&!only.includes(n))return;await V(f,a);await p.waitForTimeout(700);await adv(t);await shot(tag+'-'+n)};
await V(()=>{const s=__vf.S;s.name={g:'Itsuki',f:'Hayase'};s.story={v:2,at:40,seen:40,pick:{gift:'1'}};s.gifts=3;s.daily=99999999});await met();
await pic('new',()=>__vf.UI.go('profile'));
await V(()=>{const s=__vf.S,U=__vf.UNITS;for(const u of U.slice(0,17))s.units[u.id]={lv:22,xp:0,star:1,n:1};s.squad=['nyxara','kael','aoi','pell','brine'];s.cleared=10;s.tower=33;s.relic=2;s.pxp=900;s.pulls=184;s.stars=[7,7,3,7,5,7,1,3,7,1,0,0,0,0,0,0];const d=s.me.last;
 s.me={...s.me,sec:67440,days:19,streak:6,top:9,since:d-23,perfect:412,parry:126,breaks:88,dmg:1284300,best:21480,k:{story:[31,26],stage:[44,40],tower:[38,33],trial:[12,11],raid:[9,0],relic:[7,7]},who:Object.fromEntries(U.slice(0,12).map((u,i)=>[u.id,[132-i*11,110-i*9]])),fav:['kael','nyxara','aoi'],title:'climb'};__vf.S=s});
await pic('me',()=>__vf.UI.go('profile'));for(const t of['go','who','rec','rank'])await pic(t,t=>__vf.ACT.ptab(t),t);
await V(()=>__vf.ACT.ptab('me'));await pic('favs',()=>__vf.ACT.pfav());await V(()=>__vf.ACT.shut(1));await pic('titles',()=>__vf.ACT.ptitles());await V(()=>__vf.ACT.shut(1));await pic('name',()=>__vf.ACT.pname());await V(()=>__vf.ACT.shut?.(1));
await pic('hub',()=>{__vf.S={...__vf.S,me:{...__vf.S.me,hub:true}};__vf.UI.go('home')});await pic('menu',()=>__vf.ACT.menu());
console.log(errs);await b.close();
