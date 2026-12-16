import type { Rarity } from "./types";

export const SOFT_PITY = 30;
export const HARD_PITY = 40;
const SSR_STEP = 0.035;

export type GachaPlan = { unitId: string; rarity: Rarity; isFeatured: boolean };

export function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function rarityWeights(rates: Record<Rarity, number>, pity: number): Record<Rarity, number> {
  let eclipse = rates.eclipse;
  if (pity >= SOFT_PITY) {
    eclipse = Math.min(0.9, rates.eclipse + (pity - (SOFT_PITY - 1)) * SSR_STEP);
  }
  const extra = Math.max(0, eclipse - rates.eclipse);
  let spark = rates.spark - extra;
  let blaze = rates.blaze;
  const nova = rates.nova;
  if (spark < 0.02) {
    blaze = Math.max(0.02, blaze + (spark - 0.02));
    spark = 0.02;
  }
  const sum = spark + blaze + nova + eclipse;
  return { spark: spark / sum, blaze: blaze / sum, nova: nova / sum, eclipse: eclipse / sum };
}

export function rollRarity(rates: Record<Rarity, number>, pity: number, rng: () => number): Rarity {
  if (pity >= HARD_PITY - 1) return "eclipse";
  const w = rarityWeights(rates, pity);
  const roll = rng();
  if (roll < w.eclipse) return "eclipse";
  if (roll < w.eclipse + w.nova) return "nova";
  if (roll < w.eclipse + w.nova + w.blaze) return "blaze";
  return "spark";
}

export function planPulls(opts: {
  rates: Record<Rarity, number>;
  pools: Record<Rarity, string[]>;
  featuredId: string | null;
  featuredBanner: boolean;
  count: number;
  pity: number;
  guarantee: boolean;
  rng: () => number;
  tutorial?: boolean;
}): { plans: GachaPlan[]; pity: number; guarantee: boolean } {
  let pity = opts.pity;
  let guarantee = opts.guarantee;
  const plans: GachaPlan[] = [];
  const pick = (ids: string[]) => ids[Math.floor(opts.rng() * ids.length)] ?? ids[0]!;

  for (let i = 0; i < opts.count; i += 1) {
    const tutorialSlot = !!opts.tutorial && i === opts.count - 1;
    const rarity = tutorialSlot ? "eclipse" : rollRarity(opts.rates, pity, opts.rng);
    let unitId = pick(opts.pools[rarity]);
    let isFeatured = false;
    if (rarity === "eclipse" && opts.featuredBanner && opts.featuredId) {
      const force = tutorialSlot || guarantee;
      const win = force || opts.rng() < 0.5;
      if (win) {
        unitId = opts.featuredId;
        isFeatured = true;
      } else {
        const others = opts.pools.eclipse.filter((id) => id !== opts.featuredId);
        unitId = others.length ? pick(others) : opts.featuredId;
        isFeatured = unitId === opts.featuredId;
      }
    }
    if (rarity === "eclipse") {
      pity = 0;
      if (opts.featuredBanner) guarantee = !isFeatured;
    } else {
      pity += 1;
    }
    plans.push({ unitId, rarity, isFeatured });
  }

  if (opts.count === 10 && !plans.some((plan) => plan.rarity === "nova" || plan.rarity === "eclipse")) {
    const nova = pick(opts.pools.nova);
    plans[9] = { unitId: nova, rarity: "nova", isFeatured: false };
  }

  return { plans, pity, guarantee };
}
