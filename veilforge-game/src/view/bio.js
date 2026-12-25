// The Story page of a fighter: who they are, and what the player has learned about them so far. The words and what is open are in core/bios.js
const Bio={
 tab(id){const b=bioOf(S,id),n=b.more.filter(p=>p.open).length;return`<div class="sc bio"><p class="who1">${b.text}</p>${b.more.length?`<h3>Learned in the story <small>${n} of ${b.more.length}</small></h3><ol>${b.more.map(p=>p.open?`<li><i>${p.ch}</i><div><b>${p.t}</b><p>${p.text}</p></div></li>`:`<li class="shut"><i>${p.ch}</i><div><p>Opens after chapter ${p.ch}</p></div></li>`).join('')}</ol>`:''}</div>`}};
