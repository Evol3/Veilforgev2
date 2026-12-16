import type { CastingElement } from "./types";

export type FoeRank = "grunt" | "elite" | "boss";

export type Foe = {
  id: string;
  name: string;
  rank: FoeRank;
  element: CastingElement;
  kit: string;
};

/** Reused by chapter. Bosses who are already on the hundred use those ids instead. */
export const FOES: Foe[] = [
  { id: "g-echo", name: "Yard Echo", rank: "grunt", element: "void", kit: "Copies the last swing a half-step late, edge turned the wrong way." },
  { id: "g-thin", name: "Thin Hands", rank: "grunt", element: "void", kit: "Pulls a boot into flagstone that used to be solid." },
  { id: "g-quiet", name: "Quiet Soldier", rank: "grunt", element: "void", kit: "Advances without drums. Footfalls do not arrive." },
  { id: "g-marine", name: "Glass Marine", rank: "grunt", element: "tide", kit: "Boarding axe, low, packed shoulder to shoulder." },
  { id: "g-boat", name: "Landing Crew", rank: "grunt", element: "tide", kit: "Comes in under the smoke. Dies with the pier or takes it." },
  { id: "g-beast", name: "Driven Herd", rank: "grunt", element: "tide", kit: "Frost-burned things pushed onto the road. Not a duel." },
  { id: "g-ash", name: "Ash Clerk", rank: "grunt", element: "flame", kit: "Burns one page and leaves. The road is the wound." },
  { id: "g-shield", name: "Sick Shield", rank: "grunt", element: "bloom", kit: "Shoves the ill ahead of the line so you hesitate." },
  { id: "g-pike", name: "Orchard Pike", rank: "grunt", element: "flame", kit: "Holds a cart-lane. Dies if the carts are still on it." },
  { id: "g-stitch", name: "Green Stitch", rank: "grunt", element: "tide", kit: "A needle already through a coat. The wearer cannot step back." },
  { id: "g-signal", name: "False Flare", rank: "grunt", element: "storm", kit: "Lights the wrong color. Friendly fire starts itself." },
  { id: "g-oar", name: "Strait Rower", rank: "grunt", element: "tide", kit: "Oars in a mile too narrow to turn." },
  { id: "e-second", name: "The Second Sword", rank: "elite", element: "void", kit: "The echo's own blade. It does not obey Hold." },
  { id: "e-chain", name: "Chain Left Behind", rank: "elite", element: "tide", kit: "Kaien's work without Kaien. Three pins, then it slackens." },
  { id: "e-gun", name: "Lighthouse Gun", rank: "elite", element: "tide", kit: "One polite shot. The tender, not the town." },
  { id: "e-driver", name: "Herd Driver", rank: "elite", element: "storm", kit: "Boot-tracks at the edge of the beasts. Kill the driver and the herd stalls." },
  { id: "e-square", name: "Square Captain", rank: "elite", element: "bloom", kit: "Keeps the sick between you and the shields." },
  { id: "e-toll", name: "Bridge Toll", rank: "elite", element: "flame", kit: "Charges a life to cross. The carts are the price if you refuse." },
  { id: "e-diver", name: "Wreck Diver", rank: "elite", element: "void", kit: "Comes up through the ribs of Mercy with a chain already wet." },
  { id: "e-riot", name: "Riot Clerk", rank: "elite", element: "void", kit: "Reads a true sentence into a mess line and steps back." },
  { id: "e-flag", name: "Glass Flag", rank: "elite", element: "tide", kit: "Maris's signal officer. The bow is an order to the fleet." },
  { id: "e-hook", name: "Mute Sergeant", rank: "elite", element: "void", kit: "A smaller hook. Drinks one shout, then the next order fails." },
  { id: "b-clerk", name: "The Clerk in the Yard", rank: "boss", element: "void", kit: "Not a body yet. Says a name that is already written down, and the stone answers." },
];

export type ChapterUse = {
  chapter: number;
  title: string;
  gruntIds: string[];
  eliteIds: string[];
  bossId: string;
};

/** What each chapter is allowed to field. Boss ids may point at the hundred. */
export const CHAPTER_USE: ChapterUse[] = [
  { chapter: 1, title: "The Name That Answered", gruntIds: ["g-echo", "g-thin"], eliteIds: ["e-second"], bossId: "b-clerk" },
  { chapter: 2, title: "The Quiet Gate", gruntIds: ["g-quiet", "g-stitch"], eliteIds: ["e-chain"], bossId: "sable" },
  { chapter: 3, title: "What Walked Out", gruntIds: ["g-quiet"], eliteIds: ["e-hook", "e-second"], bossId: "sable" },
  { chapter: 4, title: "Harbor Oath", gruntIds: ["g-marine", "g-boat"], eliteIds: ["e-gun"], bossId: "maris" },
  { chapter: 5, title: "The Antler Mile", gruntIds: ["g-beast", "g-ash"], eliteIds: ["e-driver"], bossId: "orla" },
  { chapter: 6, title: "The Last Dose", gruntIds: ["g-shield"], eliteIds: ["e-square"], bossId: "rhea" },
  { chapter: 7, title: "Red Orchard", gruntIds: ["g-pike", "g-marine"], eliteIds: ["e-toll"], bossId: "rhea" },
  { chapter: 8, title: "Mercy, Wrecked", gruntIds: ["g-stitch"], eliteIds: ["e-diver", "e-chain"], bossId: "dren" },
  { chapter: 9, title: "The Marshal's Weather", gruntIds: ["g-signal"], eliteIds: ["e-riot"], bossId: "isolde" },
  { chapter: 10, title: "Narrow Mercy", gruntIds: ["g-oar", "g-marine"], eliteIds: ["e-flag", "e-hook"], bossId: "cassian" },
];

export function foeById(id: string): Foe | undefined {
  return FOES.find((foe) => foe.id === id);
}
