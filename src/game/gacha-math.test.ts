import assert from "node:assert/strict";
import test from "node:test";
import { HARD_PITY, SOFT_PITY, mulberry32, planPulls, rarityWeights, rollRarity } from "./gacha-math.ts";

const FESTIVAL = { spark: 0.42, blaze: 0.28, nova: 0.22, eclipse: 0.08 };
const POOLS = {
  spark: ["spark-a"],
  blaze: ["blaze-a"],
  nova: ["nova-a", "nova-b"],
  eclipse: ["featured", "off-a", "off-b"],
};

test("base rates sum to 1 and soft pity raises SSR", () => {
  const base = rarityWeights(FESTIVAL, 0);
  const sum = base.spark + base.blaze + base.nova + base.eclipse;
  assert.ok(Math.abs(sum - 1) < 1e-9);
  assert.ok(Math.abs(base.eclipse - 0.08) < 1e-9);
  const soft = rarityWeights(FESTIVAL, SOFT_PITY);
  assert.ok(soft.eclipse > base.eclipse);
  const rShare = base.spark + base.blaze;
  assert.ok(Math.abs(rShare - 0.7) < 1e-9);
});

test("hard pity forces SSR and clears the counter", () => {
  const rng = mulberry32(1);
  assert.equal(rollRarity(FESTIVAL, HARD_PITY - 1, rng), "eclipse");
  const planned = planPulls({
    rates: FESTIVAL,
    pools: POOLS,
    featuredId: "featured",
    featuredBanner: true,
    count: 1,
    pity: HARD_PITY - 1,
    guarantee: false,
    rng: () => 0.99,
  });
  assert.equal(planned.plans[0]?.rarity, "eclipse");
  assert.equal(planned.pity, 0);
});

test("50/50 loss guarantees the featured SSR next", () => {
  const rolls = [0, 0.99, 0, 0.99];
  let i = 0;
  const rng = () => rolls[i++] ?? 0;
  const lost = planPulls({
    rates: FESTIVAL,
    pools: POOLS,
    featuredId: "featured",
    featuredBanner: true,
    count: 1,
    pity: HARD_PITY - 1,
    guarantee: false,
    rng,
  });
  assert.equal(lost.plans[0]?.isFeatured, false);
  assert.equal(lost.guarantee, true);
  const won = planPulls({
    rates: FESTIVAL,
    pools: POOLS,
    featuredId: "featured",
    featuredBanner: true,
    count: 1,
    pity: HARD_PITY - 1,
    guarantee: lost.guarantee,
    rng,
  });
  assert.equal(won.plans[0]?.unitId, "featured");
  assert.equal(won.plans[0]?.isFeatured, true);
  assert.equal(won.guarantee, false);
});

test("a seeded 10-pull is stable and never all R", () => {
  const run = () =>
    planPulls({
      rates: FESTIVAL,
      pools: POOLS,
      featuredId: "featured",
      featuredBanner: true,
      count: 10,
      pity: 0,
      guarantee: false,
      rng: mulberry32(42),
    });
  const a = run();
  const b = run();
  assert.deepEqual(a, b);
  assert.ok(a.plans.some((plan) => plan.rarity === "nova" || plan.rarity === "eclipse"));
});

test("ten commons are lifted to at least one SR", () => {
  const planned = planPulls({
    rates: FESTIVAL,
    pools: POOLS,
    featuredId: "featured",
    featuredBanner: true,
    count: 10,
    pity: 0,
    guarantee: false,
    rng: () => 0.99,
  });
  assert.equal(planned.plans.filter((plan) => plan.rarity === "nova").length, 1);
  assert.equal(planned.plans[9]?.rarity, "nova");
});
