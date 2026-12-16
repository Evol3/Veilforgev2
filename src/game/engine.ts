import { UNITS, getBanner, getUnit } from "@/game/data";
import { planPulls, rarityWeights } from "@/game/gacha-math";
import { getKit } from "@/game/kits";
import type { Element, Owned, Plan, Rarity, Skill, Stage, Unit } from "@/game/types";

const BEATS: Record<Element, Element | null> = {
  flame: "bloom",
  bloom: "tide",
  tide: "storm",
  storm: "flame",
  void: null,
};

export function elementMult(att: Element, def: Element): number {
  if (att === "void") return 1.15;
  if (def === "void") return 1;
  if (BEATS[att] === def) return 1.3;
  if (BEATS[def] === att) return 0.78;
  return 1;
}

export function elementEdge(att: Element, def: Element): "advantage" | "disadvantage" | "even" {
  const m = elementMult(att, def);
  if (m > 1.05) return "advantage";
  if (m < 0.95) return "disadvantage";
  return "even";
}

export function expToNext(level: number): number {
  return 28 + level * 16;
}

export function unitStats(unit: Unit, level: number, stars: number) {
  const growth = Math.max(0, level - 1);
  const mult = 1 + stars * 0.08;
  return {
    hp: Math.round((unit.hp + growth * unit.hpG) * mult),
    atk: Math.round((unit.atk + growth * unit.atkG) * mult),
    def: Math.round((unit.def + growth * unit.defG) * mult),
    spd: unit.spd + Math.floor(growth / 4),
  };
}

export function powerOf(stats: { hp: number; atk: number; def: number; spd: number }): number {
  return Math.round(stats.hp * 0.18 + stats.atk * 2.4 + stats.def * 1.3 + stats.spd);
}

export function addExp(card: Owned, amount: number): Owned {
  let level = card.level;
  let exp = card.exp + amount;
  while (level < 40 && exp >= expToNext(level)) {
    exp -= expToNext(level);
    level += 1;
  }
  if (level >= 40) exp = 0;
  return { ...card, level, exp };
}

export function rankOf(accountExp: number): { level: number; title: string } {
  const level = Math.floor(accountExp / 120) + 1;
  const titles = ["Unbound", "Ash Binder", "Rift Hand", "Moon Bidder", "Eclipse Heir"];
  const title = titles[Math.min(titles.length - 1, Math.floor((level - 1) / 2))] ?? "Unbound";
  return { level, title };
}

export function rateText(rate: number): string {
  return `${(rate * 100).toFixed(1)}%`;
}

function ofRarity(rarity: Rarity): Unit[] {
  return UNITS.filter((unit) => unit.rarity === rarity);
}

export function rateWeights(rates: Record<Rarity, number>, pity: number): Record<Rarity, number> {
  return rarityWeights(rates, pity);
}

export function planSummon(opts: {
  bannerId: string;
  count: number;
  pity: number;
  guarantee: boolean;
  tutorial: boolean;
  rng?: () => number;
}): { plans: Plan[]; pity: number; guarantee: boolean } {
  const banner = getBanner(opts.bannerId);
  const pools = {
    spark: ofRarity("spark").map((unit) => unit.id),
    blaze: ofRarity("blaze").map((unit) => unit.id),
    nova: ofRarity("nova").map((unit) => unit.id),
    eclipse: ofRarity("eclipse").map((unit) => unit.id),
  };
  return planPulls({
    rates: banner.rates,
    pools,
    featuredId: banner.featuredId,
    featuredBanner: banner.kind === "featured",
    count: opts.count,
    pity: opts.pity,
    guarantee: opts.guarantee,
    rng: opts.rng ?? Math.random,
    tutorial: opts.tutorial,
  });
}

export type Combatant = {
  key: string;
  unitId: string;
  name: string;
  art: string;
  side: "ally" | "enemy";
  element: Element;
  maxHp: number;
  hp: number;
  atk: number;
  def: number;
  spd: number;
  gauge: number;
  skill: Skill;
  atkBuff: number;
  defDown: number;
  heat: number;
  brace: number;
  marked: boolean;
  bargain: boolean;
  boss: boolean;
};

export function partyPower(party: string[], owned: Record<string, Owned>): number {
  return party.reduce((sum, id) => {
    const card = owned[id];
    if (!card) return sum;
    return sum + powerOf(unitStats(getUnit(id), card.level, card.stars));
  }, 0);
}

export function outlook(partyPower: number, stagePower: number): "Favored" | "Even" | "Outmatched" {
  if (partyPower >= stagePower * 1.05) return "Favored";
  if (partyPower >= stagePower * 0.82) return "Even";
  return "Outmatched";
}

export function buildCombatants(stage: Stage, party: string[], owned: Record<string, Owned>): Combatant[] {
  const elements = party.map((id) => getUnit(id).element);
  const counts = new Map<Element, number>();
  for (const element of elements) counts.set(element, (counts.get(element) ?? 0) + 1);

  const allies = party.flatMap((id) => {
    const card = owned[id];
    if (!card) return [];
    const unit = getUnit(id);
    const stats = unitStats(unit, card.level, card.stars);
    const n = counts.get(unit.element) ?? 1;
    const bonus = n >= 3 ? 1.18 : n >= 2 ? 1.1 : 1;
    return [
      {
        key: `ally-${id}`,
        unitId: id,
        name: unit.name,
        art: unit.art,
        side: "ally" as const,
        element: unit.element,
        maxHp: stats.hp,
        hp: stats.hp,
        atk: Math.round(stats.atk * bonus),
        def: stats.def,
        spd: stats.spd,
        gauge: 0,
        skill: unit.skill,
        atkBuff: 0,
        defDown: 0,
        heat: 0,
        brace: 0,
        marked: false,
        bargain: true,
        boss: false,
      },
    ];
  });

  const enemies = stage.enemies.map((enemy, index) => {
    const unit = getUnit(enemy.unitId);
    const stats = unitStats(unit, enemy.level, 0);
    const hp = Math.round(stats.hp * (enemy.boss ? 1.35 : 1));
    return {
      key: `enemy-${enemy.unitId}-${index}`,
      unitId: enemy.unitId,
      name: enemy.boss ? unit.name : `${unit.name} Echo`,
      art: unit.art,
      side: "enemy" as const,
      element: unit.element,
      maxHp: hp,
      hp,
      atk: Math.round(stats.atk * (enemy.boss ? 1.08 : 0.92)),
      def: stats.def,
      spd: stats.spd,
      gauge: enemy.boss ? 30 : 0,
      skill: unit.skill,
      atkBuff: 0,
      defDown: 0,
      heat: 0,
      brace: 0,
      marked: false,
      bargain: true,
      boss: !!enemy.boss,
    };
  });

  return [...allies, ...enemies];
}

export function livingOrder(list: Combatant[]): Combatant[] {
  return list.filter((unit) => unit.hp > 0).sort((a, b) => b.spd - a.spd || a.name.localeCompare(b.name));
}

export type HitResult = {
  damage: number;
  crit: boolean;
  heal: number;
  mendLow: number;
  mendAll: number;
};

export function resolveHit(
  actor: Combatant,
  target: Combatant,
  kind: "strike" | "skill" | "ult",
): HitResult {
  const kit = getKit(actor.unitId);
  const move = kit ? kit[kind] : null;
  const skill = kind !== "strike";
  let mult = move ? move.mult : skill ? actor.skill.mult : 1;
  let pierce = move ? move.pierce : skill ? actor.skill.pierce : 0;
  let critChance = skill ? 0.2 : 0.12;
  let forceCrit = false;

  if (actor.unitId === "kael") {
    if (kind === "ult") {
      mult *= 1 + actor.heat * 0.3;
    }
  }
  if (actor.unitId === "nyxara") {
    const low = target.hp / target.maxHp < 0.5;
    if (low) critChance += 0.2;
    if (kind === "ult" && low) forceCrit = true;
  }
  if (actor.unitId === "mira") {
    if (target.marked && kind !== "ult") mult *= 1.3;
    if (kind === "ult" && target.marked) mult = 2.4;
  }

  const heatAtk = actor.unitId === "kael" ? 1 + actor.heat * 0.12 : 1;
  const buffAtk = actor.unitId !== "kael" && actor.atkBuff > 0 ? 1.3 : 1;
  const atk = actor.atk * heatAtk * buffAtk;
  const def = Math.max(0, target.def * (1 - pierce) * (target.defDown > 0 ? 0.75 : 1));
  const edge = elementMult(actor.element, target.element);
  const raw = atk * mult * edge * (100 / (100 + def * 0.5));
  const crit = forceCrit || Math.random() < critChance;
  const variance = 0.93 + Math.random() * 0.14;
  let damage = Math.max(1, Math.round(raw * variance * (crit ? 1.5 : 1)));

  if (target.unitId === "vorr" && target.brace > 0) damage = Math.max(1, Math.round(damage * (1 - 0.12 * target.brace)));
  if (target.unitId === "vorr" && target.bargain) {
    damage = Math.max(1, Math.round(damage * 0.7));
    target.bargain = false;
  }

  const heatSpent = actor.unitId === "kael" && kind === "ult" ? actor.heat : 0;
  if (actor.unitId === "kael") {
    if (kind === "strike" || kind === "skill") actor.heat = Math.min(3, actor.heat + 1);
    if (kind === "ult") actor.heat = 0;
  }
  if (actor.unitId === "mira") {
    if (kind === "ult") target.marked = false;
    else target.marked = true;
  }
  if (actor.unitId === "vorr") {
    if (kind === "skill") actor.brace = Math.min(2, actor.brace + 1);
    if (kind === "ult") actor.brace = 2;
  }

  const healRatio = move ? move.heal : skill ? actor.skill.heal : 0;
  let heal = Math.round(actor.maxHp * healRatio);
  if (actor.unitId === "kael" && kind === "ult") heal = Math.round(actor.maxHp * 0.06 * heatSpent);

  const mendLow = actor.unitId === "seraphine" ? Math.round(actor.maxHp * 0.05) : 0;
  const mendAll = actor.unitId === "seraphine" && kind === "ult" ? Math.round(actor.maxHp * 0.1) : 0;

  return { damage, crit, heal, mendLow, mendAll };
}

export function isUnlocked(stageId: string, clears: Record<string, number>, stages: Stage[]): boolean {
  const index = stages.findIndex((stage) => stage.id === stageId);
  if (index <= 0) return true;
  const prev = stages[index - 1];
  if (!prev) return true;
  return (clears[prev.id] ?? 0) > 0;
}

export function nextStage(clears: Record<string, number>, stages: Stage[]): Stage {
  return stages.find((stage) => (clears[stage.id] ?? 0) === 0) ?? stages[stages.length - 1]!;
}

export function pactLine(elements: Element[]): string | null {
  const counts = new Map<Element, number>();
  for (const element of elements) counts.set(element, (counts.get(element) ?? 0) + 1);
  const lines: string[] = [];
  for (const [element, count] of counts) {
    if (count >= 3) lines.push(`${element} pact +18% attack`);
    else if (count >= 2) lines.push(`${element} pact +10% attack`);
  }
  if (lines.length === 0) return null;
  return lines.join(" · ");
}
