export type Move = {
  name: string;
  motion: string;
  blurb: string;
  mult: number;
  pierce: number;
  heal: number;
  defDown: number;
  cost: number;
  gain: number;
};

export type Kit = {
  passive: { name: string; blurb: string };
  strike: Move;
  skill: Move;
  ult: Move;
};

function move(
  name: string,
  motion: string,
  blurb: string,
  mult: number,
  extra: Partial<Move> = {},
): Move {
  return { name, motion, blurb, mult, pierce: 0, heal: 0, defDown: 0, cost: 0, gain: 0, ...extra };
}

/** Five fighters with a real kit. Everyone else still strikes and uses their old skill. */
export const KITS: Record<string, Kit> = {
  nyxara: {
    passive: {
      name: "Moon Debt",
      blurb:
        "Under half health, the target is in her debt. Those strikes and skills crit 20% more often. A killing blow gives 20 gauge back.",
    },
    strike: move(
      "Crescent Step",
      "She steps in on the lead foot and cuts once.",
      "One cut. Builds 24 gauge.",
      1,
      { gain: 24 },
    ),
    skill: move(
      "Veil Cross",
      "She crosses the platform and cuts on the way through.",
      "Costs 50 gauge. Ignores 25% of defense.",
      1.55,
      { pierce: 0.25, cost: 50 },
    ),
    ult: move(
      "Moonfall",
      "She leaves the ground. The crescent comes down on the one she named.",
      "Costs 100 gauge. Ignores 40% of defense. If they are under half health, the blow crits.",
      2.3,
      { pierce: 0.4, cost: 100 },
    ),
  },
  kael: {
    passive: {
      name: "Ember Crown",
      blurb:
        "Strikes and the skill grant 1 Heat, up to 3. Each Heat raises his attack by 12% until the ultimate spends it.",
    },
    strike: move(
      "Cinder Hook",
      "The dragon arm hooks in a short step.",
      "One hook. Grants 1 Heat and 22 gauge.",
      1,
      { gain: 22 },
    ),
    skill: move(
      "Throne Arc",
      "He plants and swings a wide lava arc.",
      "Costs 50 gauge. Grants 1 Heat and drops the target's guard for 2 turns.",
      1.5,
      { defDown: 2, cost: 50 },
    ),
    ult: move(
      "Dragonwake",
      "He rises and slams the arm down, spending every Heat.",
      "Costs 100 gauge. Damage rises 30% per Heat spent. He mends 6% of his max health per Heat.",
      1.8,
      { cost: 100 },
    ),
  },
  seraphine: {
    passive: {
      name: "Margin",
      blurb: "Whenever she acts, the lowest living ally mends for 5% of her max health.",
    },
    strike: move(
      "Ink Prick",
      "A short jab with the needle. She barely leaves her mark on the stone.",
      "A light hit. Builds 22 gauge. The passive mend still happens.",
      0.85,
      { gain: 22 },
    ),
    skill: move(
      "Cross Out",
      "She steps through and strikes a name out of the guard.",
      "Costs 50 gauge. Drops defense for 2 turns and mends her for 12% of max health.",
      1.4,
      { defDown: 2, heal: 0.12, cost: 50 },
    ),
    ult: move(
      "Unwritten End",
      "She lifts the needle and edits the blow before it lands.",
      "Costs 100 gauge. Ignores 20% of defense. Every living ally mends for 10% of her max health.",
      2,
      { pierce: 0.2, cost: 100 },
    ),
  },
  vorr: {
    passive: {
      name: "The Bargain",
      blurb:
        "The first hit he takes each round deals 30% less. Brace, from his skill and ultimate, cuts a further 12% per stack, up to 2.",
    },
    strike: move(
      "Chain Tap",
      "He steps once and snaps the chain across.",
      "A heavy tap. Builds 20 gauge.",
      0.95,
      { gain: 20 },
    ),
    skill: move(
      "Bind the Name",
      "The chain pulls him into them and he braces.",
      "Costs 50 gauge. Drops their guard for 2 turns and grants 1 Brace.",
      1.35,
      { defDown: 2, cost: 50 },
    ),
    ult: move(
      "Star Chain",
      "He leaves the platform and brings the chain down with him.",
      "Costs 100 gauge. Ignores 15% of defense and sets Brace to 2.",
      2.2,
      { pierce: 0.15, cost: 100 },
    ),
  },
  mira: {
    passive: {
      name: "Riptide",
      blurb: "Her strike and skill mark the target. A marked target takes 30% more from her. The ultimate spends the mark.",
    },
    strike: move(
      "Tide Feint",
      "A half-step, then a thrust.",
      "Marks the target. Builds 26 gauge.",
      1,
      { gain: 26 },
    ),
    skill: move(
      "Black Lunge",
      "One lunge across the platform, sword extended.",
      "Costs 50 gauge. Marks them and ignores 15% of defense.",
      1.65,
      { pierce: 0.15, cost: 50 },
    ),
    ult: move(
      "Third Tide",
      "Three cuts in the space of one step. She finishes on the back foot.",
      "Costs 100 gauge. 1.9×, or 2.4× if they are marked. The mark is spent.",
      1.9,
      { cost: 100 },
    ),
  },
};

export function getKit(id: string): Kit | null {
  return KITS[id] ?? null;
}
