export type ChronicleCast = {
  id: string;
  name: string;
  title: string;
  role: "hero" | "villain" | "side";
  blurb: string;
  art: string;
  weapon?: string;
};

export const CHRONICLE: ChronicleCast[] = [
  {
    id: "nyxara",
    name: "Nyxara Vale",
    title: "The Moon That Hunts",
    role: "hero",
    blurb: "She left a dead moon and now hunts anyone who tries to open it again.",
    art: "/veilforge/sheets/nyxara-front.jpg",
  },
  {
    id: "sable",
    name: "Sable Marrow",
    title: "The Quiet Gate",
    role: "villain",
    blurb: "She stitches one eye shut so the rift will speak only to her. The Mute Hook drinks sound.",
    art: "/veilforge/cast/sable.jpg",
    weapon: "/veilforge/cast/sable-weapon.jpg",
  },
  {
    id: "dren",
    name: "Dren Halix",
    title: "Split Current",
    role: "villain",
    blurb: "A tide-coat traitor. His chain-needle sews people to the tear so they cannot step back.",
    art: "/veilforge/cast/dren.jpg",
    weapon: "/veilforge/cast/dren-weapon.jpg",
  },
  {
    id: "toma",
    name: "Toma Quill",
    title: "Ink Mile",
    role: "side",
    blurb: "Ash Academy's cartographer. He maps a rift a breath before it widens, usually while running.",
    art: "/veilforge/cast/toma.jpg",
  },
  {
    id: "wynn",
    name: "Sister Wynn",
    title: "Mend of the Gate",
    role: "side",
    blurb: "She keeps the lantern that closes small tears, and she does not trust miracles.",
    art: "/veilforge/cast/wynn.jpg",
  },
];

export const CHAPTERS: { id: string; title: string; body: string }[] = [
  {
    id: "the-drill-that-answered",
    title: "The drill that answered",
    body: "Ash Academy's courtyard echoed a voice that was not a student's. The morning drill stopped mid-step, and the stone under the lines went thin as paper. Pell's hawk froze on her glove and would not fly. Aoi drew steel anyway.",
  },
  {
    id: "the-quiet-gate",
    title: "The Quiet Gate",
    body: "Sable Marrow walked out of a rift the lanterns had already sealed, one eye stitched shut. The courtyard went quiet enough to hear thread pull. She asked Ash Academy to stop mending the world. Every stitch they laid, she said, was a door the Quiet Gate would open wider.",
  },
  {
    id: "names-on-the-tide",
    title: "Names on the tide",
    body: "The tide rose through the courtyard drains, and Dren Halix walked it in a coat that still wore the academy's mark. His chain-needle pinned three students to a tear so they could not step back. Toma Quill mapped the stitch from a sprint, ink flying ahead of his feet. Sister Wynn cut the living ones free and left the dead thread where it hung.",
  },
  {
    id: "the-moon-decides",
    title: "The moon decides",
    body: "Nyxara Vale arrived uninvited, and the lantern-light left the steps. She did not join Ash Academy, and she did not ask for a place. She told Sable the moon was already dead, and that she was what had walked out of it.",
  },
];
