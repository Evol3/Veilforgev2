// The Rift Runs leaderboard. This page has no server, so it can't know other players by itself. On the board are: you, friends whose score you added with a code,
// and rivals from the story, who are always marked as such. Never add made-up players: a name on this board is a character or a real person.
// When there is a server, its rows go into board() the same way as friends do.
import {byId} from './data.js';
import {makeRng} from './gacha.js';
import {weekOf} from './events.js';
export const LOG_RUNS=10,FRIENDS=20,PT_MAX=5000;
// the best a rival does in a week, more or less. Their score grows from Monday to Sunday, so the board moves while you play
export const RIVALS=[['nyxara',620,9],['shirase',505,8],['kael',430,6],['jin',365,5],['seraphine',310,4],['brine',255,3],['lunette',215,2],['aoi',170,2],['wynn',125,1],['toma',80,1]];
const mates=(id,r)=>{const l=RIVALS.map(x=>x[0]).filter(x=>x!==id);return[id,...[0,1].map(()=>l.splice(Math.floor(r()*l.length),1)[0])]};
export function rivalsOf(day){const w=weekOf(day),into=((day+3)%7+1)/7,r=makeRng(w*17+3);return RIVALS.map(([id,p,d])=>{const top=p*(.86+r()*.28),pace=.35+r()*.4;return{who:id,k:'rival',n:byId[id].name,p:Math.round(top*(pace+(1-pace)*into)),d,t:mates(id,r)}})}
const byPts=l=>l.sort((a,b)=>b.p-a.p||(a.k==='me'?-1:b.k==='me'?1:0)).map((x,i)=>({...x,at:i+1}));
// kind: week or ever. Rivals only race week by week, so the all-time board is you and your friends
export function board(s,day,kind){const w=weekOf(day),me=kind==='week'?(s.rift.w===w?s.rift.wk:null):s.rift.log[0],l=s.rift.pals.filter(f=>kind==='ever'||f.w===w).map(f=>({...f,k:'pal'}));if(kind==='week')l.push(...rivalsOf(day));if(me)l.push({...me,k:'me'});return byPts(l)}
export const rankOf=(s,day)=>board(s,day,'week').find(x=>x.k==='me')?.at||0;
// a finished run goes in your own list of ten, and is your score for the week if it is your best
export function noteRun(f,R,win,day){if(R.pts<1)return f;const e={p:Math.min(PT_MAX,R.pts),d:R.depth,win:win?1:0,t:R.team.map(u=>u.id),day};return{...f,wk:!f.wk||e.p>f.wk.p?e:f.wk,log:[...f.log,e].sort((a,b)=>b.p-a.p).slice(0,LOG_RUNS)}}
// ---------- a score as a code, to send to a friend ----------
const IDS=()=>Object.keys(byId).filter(id=>!byId[id].npc).sort(),sum_=t=>[...t].reduce((a,c)=>(a*33+c.codePointAt(0))%1296,7).toString(36).padStart(2,'0'),tidy=n=>String(n).replace(/[^\p{L}\p{N} '’.-]/gu,'').replace(/\s+/g,' ').trim().slice(0,20);
export function scoreCode(name,e,w){const b=[encodeURIComponent(tidy(name)||'Binder').replace(/%/g,'*').replace(/\./g,'*2E'),e.p.toString(36),e.d.toString(36),w.toString(36),...e.t].join('.');return`VEIL.${b}.${sum_(b)}`}
export function readCode(text){const m=/VEIL\.(\S+)\.([0-9a-z]{2})(?![\w.])/.exec(String(text).slice(0,600));if(!m||sum_(m[1])!==m[2])return null;try{const[n,p,d,w,...t]=m[1].split('.');return palOk({n:decodeURIComponent(n.replace(/\*/g,'%')),p:parseInt(p,36),d:parseInt(d,36),w:parseInt(w,36),t})}catch{return null}}
const palOk=f=>{const n=tidy(f.n);return n&&Number.isInteger(f.p)&&f.p>0&&f.p<=PT_MAX&&Number.isInteger(f.d)&&f.d>0&&f.d<=10&&Number.isInteger(f.w)&&f.w>=0&&f.w<1e6&&Array.isArray(f.t)&&f.t.length>0&&f.t.length<=5&&f.t.every(id=>IDS().includes(id))?{n,p:f.p,d:f.d,w:f.w,t:f.t.slice()}:null};
// one row for each friend: a newer week or a better score replaces the old one
export function addPal(s,f,day){if(!f||f.w>weekOf(day))return null;const l=s.rift.pals,was=l.find(x=>x.n===f.n);if(was?was.w>f.w||was.w===f.w&&was.p>=f.p:l.length>=FRIENDS)return null;return{...s,rift:{...s.rift,pals:[...l.filter(x=>x!==was),f]}}}
export const dropPal=(s,n)=>({...s,rift:{...s.rift,pals:s.rift.pals.filter(x=>x.n!==n)}});
export function cleanBoard(f,x){const run=e=>{try{return e&&Number.isInteger(e.day)&&e.day>0&&palOk({...e,n:'x',w:0})?{p:e.p,d:e.d,win:e.win?1:0,t:e.t.slice(),day:e.day}:null}catch{return null}},l=a=>Array.isArray(a)?a:[];f.log=l(x.log).map(run).filter(Boolean).sort((a,b)=>b.p-a.p).slice(0,LOG_RUNS);f.wk=run(x.wk);f.pals=l(x.pals).map(p=>{try{return palOk(p)}catch{return null}}).filter((p,i,q)=>p&&q.findIndex(y=>y?.n===p.n)===i).slice(0,FRIENDS)}
