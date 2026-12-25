// Which song plays where. The songs are Rafael's own, from Drive; tools/sounds/tracks.py turns them into loops.
// p: what it costs in gems to choose it for the hub, in the shop's music box. 0 is there from the start
export const SONGS={tracks:{n:'Lanterns by the Tracks',t:'Warm and wistful. The hub’s own song',p:0},menu:{n:'Classic',t:'The first hub music',p:0},
sunlight:{n:'The Last Hour of Sunlight',t:'Chamber strings, heard at the veil',p:150},shrine:{n:'The Lanterns’ Quiet Path',t:'Soft and dark, heard in the story',p:150},gate:{n:'Lanterns at the Iron Gate',t:'Folk song of the Rift Tower',p:150},
velum:{n:'Velum Scinditur',t:'Dark choir and orchestra, for the Rift Runs',p:200},
throne:{n:'Beneath the Shattered Throne',t:'Slow and dark, for story fights and the scenes before a boss',p:200},sovereign:{n:'The Sovereign’s Fall',t:'Fast orchestra, for the story’s bosses',p:200},
mundus:{n:'Mundus Crematur',t:'Choir and metal, for the trials',p:200},imperium:{n:'Imperium in Cruore',t:'A choir on the march, for events',p:200},
ironmoon:{n:'Iron Moon Rising',t:'Battle',p:200},arid:{n:'Arid Moon Duel',t:'Flamenco metal, for the weekly raid',p:200},perimeter:{n:'Iron Perimeter',t:'Electronic, for the reliquary',p:200},pride:{n:'Unsheathed Pride',t:'Heavy, for road patrols',p:200},coldiron:{n:'Crown of Cold Iron',t:'Orchestra, for leaders',p:200},frozen:{n:'Decree of the Frozen Peak',t:'Orchestra, for tower guardians',p:200}};
export const HOME_SONG='tracks';
// the song of a screen, and of a fight
export const songOf=(tab,home=HOME_SONG)=>tab==='summon'||tab==='history'?'sunlight':SONGS[home]?home:HOME_SONG;
export const songOfFight=g=>g.kind==='run'?'velum':g.kind==='raid'?'arid':g.kind==='tower'?g.boss?'frozen':'gate':g.kind==='trial'?'mundus':g.kind==='fair'?'imperium':g.kind==='relic'?'perimeter':g.kind==='story'?g.hard||g.boss?'sovereign':'throne':g.kind==='map'&&g.hard?'pride':g.hard||g.boss?'coldiron':'ironmoon';
export const STORY_SONG='shrine';
