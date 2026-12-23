// Seam Sight: the Binder's own power, inside every fight. Everything made has seams, and the Binder sees them.
// Each enemy shows one seam. It asks for a strike, a skill, or an element. The right attack cuts it: more damage, a deep bite out of the Break bar, a spark, and the enemy's next attack is a third weaker. Then a new seam appears.
// The wrong attack still lands, but softly. An ultimate cuts any seam.
export const SEAM_UP=1.5,SEAM_OFF=.7,SEAM_BITE=3,SEAM_SOFT=.65;
// What each kind of soldier does for its side, so that whom you hit first matters. All of it stops while they are Broken or stunned
export const SJOBS={
wall:{n:'Covers',t:'While it stands, attacks on one of its allies lose 45% of their force. Break it or bring it down first',up:.55},
serg:{n:'Rallies',t:'While it stands, the other enemies hit 25% harder',up:1.25},
acol:{n:'Chants',t:'Each round, the other enemies gain 20 energy, so their ultimates come sooner',en:20},
pike:{n:'Set spears',t:'Hits back at half force after a strike. Skills are safe',m:.5},
bolt:{n:'Takes aim',t:'Hits 40% harder, always at the fighter it has marked',up:1.4},
skulk:{n:'Hunts the weak',t:'Always goes for the ally with the least health'},
brute:{n:'Thick hide',t:'Attacks that hit everyone do half damage to it',up:.5}};
export const jobOf=c=>c.npc?SJOBS[c.job]:null;
const SEAM_ELS=['fire','water','grass','storm','void'];
// the seams a squad could cut: a strike, a skill, and every element somebody standing still has
export const seamsFor=els=>['strike','skill',...SEAM_ELS.filter(e=>els.includes(e))];
// never the same seam twice running, so one move can't be repeated for a whole fight
export function nextSeam(rng,els,last){const l=seamsFor(els).filter(s=>s!==last);return l[Math.floor(rng()*l.length)]}
export const cutsSeam=(seam,type,el)=>type==='ult'||type[0]==='j'||seam===el||(type==='strike'?seam==='strike':seam==='skill');
