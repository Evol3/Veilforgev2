export type Rarity = "spark" | "blaze" | "nova" | "eclipse";
export type Element = "flame" | "tide" | "storm" | "void" | "bloom";
export type Tab = "home" | "summon" | "roster" | "battle" | "shop";

export type Skill = {
  name: string;
  blurb: string;
  mult: number;
  pierce: number;
  atkBuff: number;
  heal: number;
  defDown: number;
};

export type Unit = {
  id: string;
  name: string;
  title: string;
  rarity: Rarity;
  element: Element;
  role: string;
  lore: string;
  art: string;
  hp: number;
  atk: number;
  def: number;
  spd: number;
  hpG: number;
  atkG: number;
  defG: number;
  skill: Skill;
};

export type Owned = {
  id: string;
  level: number;
  exp: number;
  stars: number;
};

export type Banner = {
  id: string;
  name: string;
  kind: "featured" | "standard";
  featuredId: string | null;
  kicker: string;
  blurb: string;
  ends: string;
  rates: Record<Rarity, number>;
};

export type Stage = {
  id: string;
  chapter: number;
  chapterName: string;
  name: string;
  blurb: string;
  power: number;
  enemies: { unitId: string; level: number; boss?: boolean }[];
  firstShards: number;
  firstMedals: number;
  repeatShards: number;
  exp: number;
};

export type Bundle = {
  id: string;
  name: string;
  shards: number;
  medals: number;
  tag: string;
  blurb: string;
};

export type PullCard = {
  unitId: string;
  rarity: Rarity;
  isNew: boolean;
  isFeatured: boolean;
  starsAfter: number;
  convertedMedals: number;
};

export type PullLog = {
  id: string;
  bannerId: string;
  count: number;
  at: number;
  lines: { unitId: string; rarity: Rarity; isFeatured: boolean; isNew: boolean }[];
};

export type Plan = {
  unitId: string;
  rarity: Rarity;
  isFeatured: boolean;
};
