// Weapons. Every fighter owns their signature from the first day and can never lose it. Anything else is a choice.
import {UNITS,ALL,POOL,byId} from './data.js';
import {BANNERS,liveBanner} from './gacha.js';
export const TYPES={blade:'Blade',spear:'Spear',chain:'Chain',heavy:'Heavy',ranged:'Ranged',dagger:'Dagger',focus:'Focus'};
export const WMAX=10,WCOST={1:100,10:1000},WRATES={UR:.03,SSR:.1,SR:.42,R:.45},WSOFT=35,WHARD=50,SPARK=100;
// type, name, trait, and how it looks
const SIGW={
nyxara:['blade','Moonfall',{on:'keep',en:30}],kael:['heavy','Ember Arm',{on:'cleave',m:.4}],seraphine:['focus','Margin Quill',{on:'link',en:6}],vorr:['chain','Star Anchor',{on:'counter',m:.8}],mira:['spear','Tidewright Rapier',{on:'echo',m:.4}],rook:['ranged','Ash Repeater',{on:'execute',up:.5}],lunette:['dagger','Nine Ribbons',{on:'perfect',en:14}],jin:['blade','Twin Rain',{on:'quick'}],halden:['focus','Hundred-Year Beads',{on:'ward',p:.07}],
brine:['heavy','Kraken Hook',{on:'hurt',back:['weak',1],chance:.4}],ylva:['ranged','Grown Bow',{on:'hit',fx:['slow',1],chance:.35}],ivyne:['spear','Measured Glass',{on:'turn',low:.05}],puck:['heavy','Doorstop',{on:'hit',fx:['crack',1],chance:.35}],wynn:['focus','Chapel Lantern',{on:'ward',p:.05}],aoi:['blade','Academy Steel',{on:'perfect',en:10}],pell:['spear','Errand Spear',{on:'execute',up:.35}],toma:['dagger','Compass Knife',{on:'hit',fx:['mark',1],chance:.35}],dren:['chain','Split Chain',{on:'hit',fx:['stun',1],chance:.12}],sable:['dagger','Mute Hook',{on:'hit',fx:['mute',1],chance:.3}],
shirase:['heavy','Kuren, the Last Petal',{on:'execute',up:.5}],renka:['heavy','Parade Ruby',{on:'echo',m:.4}],emiri:['heavy','Hisui Greatsword',{on:'leech',up:.12}],mao:['blade','Loud Pink',{on:'quick'}],hotaru:['heavy','Lantern Cleaver',{on:'hurt',en:8}],mio:['blade','Lakebed Sword',{on:'hit',fx:['poison',1],chance:.35}],beniko:['heavy','Forge Heart',{on:'counter',m:.7}],
asahi:['focus','First Light',{on:'link',en:6}],yomi:['focus','Answering Staff',{on:'hit',fx:['mute',1],chance:.35}],kagari:['focus','Hymnal of Ash',{on:'hit',fx:['burn',2],chance:.4}],reika:['focus','Regent’s Icicle',{on:'ward',p:.07}],iori:['ranged','Living Bow',{on:'hit',fx:['poison',2],chance:.4}],akemi:['chain','Red Sickle',{on:'leech',up:.12}],ginka:['dagger','Moon-Iron Claws',{on:'echo',m:.4}],
tsurara:['focus','Silence Staff',{on:'ward',p:.05}],suzuha:['focus','Midnight Bell',{on:'link',en:5}],mikan:['dagger','Left and Right',{on:'quick'}],kohana:['spear','Hedge Pike',{on:'cleave',m:.35}],mugi:['blade','Breakfast Knife',{on:'counter',m:.6}],rin:['dagger','Matched Pair',{on:'execute',up:.45}],toki:['ranged','Wader',{on:'fresh',up:.3}],sayo:['blade','Thin Hour',{on:'crit',up:.14}],kaede:['ranged','Leaf Bow',{on:'perfect',en:13}],
suzume:['heavy','West Road Slab',{on:'start',shield:.14}],kotone:['blade','Gold Leaf',{on:'crit',up:.12}],yoru:['heavy','Midnight Post',{on:'fresh',up:.25}],himari:['heavy','Briar Cross',{on:'turn',low:.05}],shizuku:['heavy','Cold Drop',{on:'ward',p:.05}],sora:['heavy','Lightning Rod',{on:'perfect',en:12}],hinata:['blade','Orchard Steel',{on:'hurt',back:['weak',1],chance:.35}]};
const FOUND={ // three for every type
blade:[['R','Yard Sword',{on:'perfect',en:4}],['SR','Levy Sabre',{on:'fresh',up:.15}],['SSR','Orchard Edge',{on:'echo',m:.3}]],
spear:[['R','Fence Pole',{on:'fresh',up:.08}],['SR','Ferry Pike',{on:'execute',up:.2}],['SSR','Lighthouse Spear',{on:'cleave',m:.3}]],
chain:[['R','Dock Chain',{on:'hurt',en:3}],['SR','Bell Rope',{on:'counter',m:.4}],['SSR','Tether of Mercy',{on:'hit',fx:['slow',1],chance:.35}]],
heavy:[['R','Tar Mallet',{on:'start',shield:.06}],['SR','Breaker Bar',{on:'hit',fx:['crack',1],chance:.2}],['SSR','Gate Ram',{on:'counter',m:.6}]],
ranged:[['R','Levy Rifle',{on:'crit',up:.04}],['SR','Antler Short Bow',{on:'hit',fx:['mark',1],chance:.2}],['SSR','Roof Gun',{on:'quick'}]],
dagger:[['R','Kitchen Knife',{on:'leech',up:.04}],['SR','Smuggler’s Edge',{on:'hit',fx:['poison',2],chance:.25}],['SSR','Harbour Pass',{on:'start',self:[['haste',3]],en:15}]],
focus:[['R','Prayer Card',{on:'turn',low:.02}],['SR','Menders’ Lamp',{on:'ward',p:.03}],['SSR','Dated Page',{on:'link',en:4}]]};
export const TYPE_OF=Object.fromEntries(ALL.map(u=>[u.id,SIGW[u.id]?.[0]||({Finisher:'blade',Duelist:'blade',Marksman:'ranged',Vanguard:'heavy',Skirmisher:'dagger',Warden:'focus',Bulwark:'chain'})[u.role]]));
export const sigId=id=>'sig-'+id;
const sigOf=u=>({id:sigId(u.id),name:SIGW[u.id]?.[1]||`${u.name.split(' ')[0]}’s ${TYPES[TYPE_OF[u.id]]}`,type:TYPE_OF[u.id],rarity:'UR',own:u.id,trait:SIGW[u.id]?.[2]||{on:'perfect',en:10}});
export const WEAPONS=[...UNITS.map(sigOf),...Object.entries(FOUND).flatMap(([type,l])=>l.map(([rarity,name,trait],i)=>({id:type+'-'+i,name,type,rarity,trait})))];
// also knows the weapons of fighters who are on hold, for tests; those are in no list a player can see
export const wById=Object.fromEntries([...ALL.map(sigOf),...WEAPONS].map(w=>[w.id,w]));
const GROW={R:[.02,.006],SR:[.04,.009],SSR:[.06,.011],UR:[.06,.016]};
// attack bonus. A signature gives a little more in its own fighter's hands, so it ends up the best fit once raised
export const wAtk=(w,lv,holder)=>{const[a,b]=GROW[wById[w].rarity];return a+b*(lv-1)+(wById[w].own===holder?.02:0)};
export const ownsW=(s,w)=>!!s.w[w]||!!(wById[w]?.own&&s.units[wById[w].own]);
export const wLevel=(s,w)=>s.w[w]?.lv||1;
// what a fighter is holding: their choice, or their signature
export const held=(s,id)=>{const e=s.eq[id];const w=e&&canHold(s,id,e)?e:sigId(id);return{id:w,lv:wLevel(s,w)}};
// same type only, and nobody borrows the signature of a fighter you have
export function canHold(s,id,w){const x=wById[w];return!!x&&x.type===TYPE_OF[id]&&ownsW(s,w)&&(!x.own||x.own===id||!s.units[x.own])}
export function equip(s,id,w){if(!s.units[id]||!canHold(s,id,w))return null;const eq={...s.eq};for(const k in eq)if(eq[k]===w)delete eq[k];if(w===sigId(id))delete eq[id];else eq[id]=w;return{...s,eq}}
// the first copy is the weapon, every later copy is a level, and a full weapon turns into ore
export const FULL_ORE={R:8,SR:20,SSR:60,UR:150};
export function addWeapon(s,w){const had=ownsW(s,w),lv=wLevel(s,w),x=s.w[w];if(!had)return{save:{...s,w:{...s.w,[w]:{lv:1,n:1}}},isNew:true,lv:1,ore:0};if(lv>=WMAX){const ore=FULL_ORE[wById[w].rarity];return{save:{...s,ore:s.ore+ore,w:{...s.w,[w]:{lv,n:(x?.n||1)+1}}},isNew:false,lv,ore}}return{save:{...s,w:{...s.w,[w]:{lv:lv+1,n:(x?.n||1)+1}}},isNew:false,lv:lv+1,ore:0}}
export const raiseCost=lv=>10+lv*10;
export function raise(s,w){if(!ownsW(s,w))return null;const lv=wLevel(s,w),c=raiseCost(lv);if(lv>=WMAX||s.ore<c)return null;return{...s,ore:s.ore-c,w:{...s.w,[w]:{lv:lv+1,n:s.w[w]?.n||1}}}}
// drops: odds of R, SR, SSR by how hard the fight was
export const DROPS={easy:[.7,.3,0],mid:[.4,.52,.08],hard:[.15,.6,.25],boss:[0,.5,.5]};
export function drop(kind,rng){const[a,b]=DROPS[kind],x=rng(),r=x<a?'R':x<a+b?'SR':'SSR',l=WEAPONS.filter(w=>!w.own&&w.rarity===r);return l[Math.floor(rng()*l.length)].id}
// ---------- the weapon banner: its own pity, its own guarantee, its own tokens ----------
// the weapon banner always carries the limited fighter's own weapon. The screen says what day it is
let WEEK_OF='kael';
export const setWeek=day=>{WEEK_OF=BANNERS[liveBanner(day)].head};
export const featured=()=>sigId(WEEK_OF);
export const freshW=()=>({pity:0,sure:false});
export function wRatesAt(p){const n=p+1;if(n<WSOFT)return{...WRATES};const x=n>=WHARD?1-WRATES.UR:(1-WRATES.UR)*(n-WSOFT+1)/(WHARD-WSOFT+1),k=1-x/(1-WRATES.UR);return{UR:WRATES.UR+x,SSR:WRATES.SSR*k,SR:WRATES.SR*k,R:WRATES.R*k}}
export function wPullOne(st,rng){const r=wRatesAt(st.pity);let x=rng(),rarity='R';for(const k of['UR','SSR','SR']){if(x<r[k]){rarity=k;break}x-=r[k]}if(rarity==='R'&&r.R<=0)rarity='UR';let id,flip=null,sure=st.sure;
  if(rarity==='UR'){const up=featured(),won=sure||rng()<.5;flip=sure?'sure':won?'won':'lost';if(won){id=up;sure=false}else{const l=POOL.map(u=>sigId(u.id)).filter(w=>w!==up);id=l[Math.floor(rng()*l.length)];sure=true}}
  else{const l=WEAPONS.filter(w=>!w.own&&w.rarity===rarity);id=l[Math.floor(rng()*l.length)].id}
  return{card:{id,rarity,flip,at:st.pity+1},st:{pity:rarity==='UR'?0:st.pity+1,sure}}}
