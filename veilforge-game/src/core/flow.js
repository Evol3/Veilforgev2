// Idle -> PullRequest -> Anticipation -> RarityImpact -> Reveal -> Summary -> Idle
export const STATES=['Idle','PullRequest','Anticipation','RarityImpact','Reveal','Summary'];
const NEXT={Idle:{request:'PullRequest'},PullRequest:{accept:'Anticipation',reject:'Idle'},Anticipation:{impact:'RarityImpact',skip:'Summary'},RarityImpact:{reveal:'Reveal',skip:'Summary'},Reveal:{card:'Reveal',summary:'Summary',skip:'Summary'},Summary:{close:'Idle'}};
export class PullFlow{
  constructor(onEnter=()=>{}){this.state='Idle';this.trail=['Idle'];this.index=-1;this.cards=[];this.onEnter=onEnter}
  can(e){return!!NEXT[this.state][e]}
  send(e,data){const to=NEXT[this.state][e];if(!to)return false;const from=this.state;
    if(e==='accept'){this.cards=data.cards;this.hints=data.hints;this.index=-1}
    if(to==='Reveal'){if(this.index>=this.cards.length-1)return this.send('summary');this.index++}
    this.state=to;if(to!==from)this.trail.push(to);if(to==='Idle'&&from==='Summary')this.trail=['Idle'];this.onEnter(to,from,e);return true}
  get card(){return this.cards[this.index]}
}
