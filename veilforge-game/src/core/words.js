// The story's own words, explained once, beside the first line that uses each. Nothing here may tell what the story hasn't told yet.
// [the word as shown, how to find it, what it means]
export const WORDS=[
['The Veil',/\bVeil\b/,'The curtain of light across the sky. When a world ends, the Veil sometimes catches a piece of it.'],
['Binder',/\bBinder\b/,'Someone who can call people through the Veil and bind them with an oath.'],
['Ashen Sovereign',/Sovereign/,'The ruler of the Ashen Legion, an army without faces.'],
['Eclipse',/Eclipse/,'The highest of four ranks: Spark, Blaze, Nova, Eclipse.'],
['Mender',/\bMender/,'A healer of Ash Academy.'],
['Oath',/\b[Oo]aths?\b/,'The promise that ties a person from another world to a Binder.'],
['Seamlands',/Seamlands?\b/,'The land itself, sewn together from pieces of worlds that ended.'],
['Tear',/\bTear\b|\btear opens|\btear in mid-air/,'A rip where two pieces of the land are sewn together. Things come through.'],
['Moonwell',/Moonwell/,'A still lake in the north. It shows a moon that isn’t in the sky.'],
['Name Shard',/Name Shards?/,'A piece of somebody’s name. Whoever loses one forgets that part of themselves.'],
['Raikō',/Raikō/,'A city of storms. Only its broken gate is left.'],
['Aria',/\baria\b/,'The words a fighter says to call their greatest move.'],
['Tithe',/\bTithe\b/,'Giving letters of your name to the Forge, in exchange for no more pain.'],
['Unravel',/\b[Uu]nravel/,'What happens to a person when the oath that holds them here is gone.']];
// puts each note on the first spoken or told line that has the word. Status windows and "Next:" lines are passed over
export function noteWords(scenes){const left=[...WORDS];for(const b of scenes)for(const l of[...b.pre,...b.post]){if(!l.text||l.win||/^Next:/.test(l.text))continue;const i=left.findIndex(w=>w[1].test(l.text));if(i>=0){const[n,,t]=left.splice(i,1)[0];l.word={n,t}}}return left}
