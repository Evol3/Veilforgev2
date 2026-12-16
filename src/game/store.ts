import { create } from "zustand";
import { persist, createJSONStorage } from "zustand/middleware";
import {
  BUNDLES,
  DAILY_MEDALS,
  DAILY_SHARDS,
  DAILY_SINGLE_COST,
  MULTI_COST,
  SINGLE_COST,
  STAGES,
  getUnit,
} from "@/game/data";
import { addExp, planSummon } from "@/game/engine";
import type { Owned, Plan, PullCard, PullLog } from "@/game/types";

const RARITY_SCORE = { eclipse: 400, nova: 300, blaze: 200, spark: 100 };

export type SaveData = {
  shards: number;
  medals: number;
  owned: Record<string, Owned>;
  party: string[];
  featuredPity: number;
  standardPity: number;
  featuredGuarantee: boolean;
  clears: Record<string, number>;
  claimedBundles: string[];
  lastDaily: string | null;
  dailySingle: string | null;
  seenIntro: boolean;
  sound: boolean;
  accountExp: number;
  history: PullLog[];
};

export function todayKey(): string {
  const now = new Date();
  return `${now.getFullYear()}-${now.getMonth() + 1}-${now.getDate()}`;
}

export function singleCost(dailySingle: string | null, today: string): number {
  return dailySingle === today ? SINGLE_COST : DAILY_SINGLE_COST;
}

const initial: SaveData = {
  shards: 0,
  medals: 0,
  owned: {},
  party: [],
  featuredPity: 0,
  standardPity: 0,
  featuredGuarantee: false,
  clears: {},
  claimedBundles: [],
  lastDaily: null,
  dailySingle: null,
  seenIntro: false,
  sound: true,
  accountExp: 0,
  history: [],
};

const PARTY_MAX = 5;

function fillParty(owned: Record<string, Owned>, party: string[]): string[] {
  const keep = party.filter((id) => owned[id]);
  if (keep.length >= PARTY_MAX) return keep.slice(0, PARTY_MAX);
  const rest = Object.keys(owned)
    .filter((id) => !keep.includes(id))
    .sort((a, b) => {
      const score = (id: string) =>
        RARITY_SCORE[getUnit(id).rarity] + owned[id].stars * 6 + owned[id].level;
      return score(b) - score(a);
    });
  return [...keep, ...rest].slice(0, PARTY_MAX);
}

function applyPlans(ownedIn: Record<string, Owned>, plans: Plan[]) {
  const owned = { ...ownedIn };
  let medalBonus = 0;
  const cards: PullCard[] = [];
  for (const plan of plans) {
    const prev = owned[plan.unitId];
    if (!prev) {
      owned[plan.unitId] = { id: plan.unitId, level: 1, exp: 0, stars: 0 };
      cards.push({
        unitId: plan.unitId,
        rarity: plan.rarity,
        isFeatured: plan.isFeatured,
        isNew: true,
        starsAfter: 0,
        convertedMedals: 0,
      });
    } else if (prev.stars >= 5) {
      medalBonus += 5;
      cards.push({
        unitId: plan.unitId,
        rarity: plan.rarity,
        isFeatured: plan.isFeatured,
        isNew: false,
        starsAfter: 5,
        convertedMedals: 5,
      });
    } else {
      const stars = prev.stars + 1;
      owned[plan.unitId] = { ...prev, stars };
      cards.push({
        unitId: plan.unitId,
        rarity: plan.rarity,
        isFeatured: plan.isFeatured,
        isNew: false,
        starsAfter: stars,
        convertedMedals: 0,
      });
    }
  }
  return { owned, medalBonus, cards };
}

export type Reward = { shards: number; medals: number; exp: number; first: boolean };

type Store = SaveData & {
  pull: (bannerId: string, count: 1 | 10, opts?: { free?: boolean; tutorial?: boolean }) => PullCard[] | null;
  claimDaily: () => boolean;
  claimBundle: (id: string) => boolean;
  exchange: (unitId: string) => "ok" | "poor" | "max" | "no";
  toggleParty: (id: string) => void;
  quickDeploy: () => void;
  grantVictory: (stageId: string) => Reward | null;
  setSound: (on: boolean) => void;
  reset: () => void;
};

export const useGame = create<Store>()(
  persist(
    (set, get) => ({
      ...initial,
      pull: (bannerId, count, opts) => {
        const state = get();
        const today = todayKey();
        const cost = opts?.free ? 0 : count === 10 ? MULTI_COST : singleCost(state.dailySingle, today);
        if (state.shards < cost) return null;
        const featured = bannerId !== "standard";
        const planned = planSummon({
          bannerId,
          count,
          pity: featured ? state.featuredPity : state.standardPity,
          guarantee: featured ? state.featuredGuarantee : false,
          tutorial: !!opts?.tutorial,
        });
        const applied = applyPlans(state.owned, planned.plans);
        const entry: PullLog = {
          id: `${Date.now()}-${bannerId}`,
          bannerId,
          count,
          at: Date.now(),
          lines: applied.cards.map((card) => ({
            unitId: card.unitId,
            rarity: card.rarity,
            isFeatured: card.isFeatured,
            isNew: card.isNew,
          })),
        };
        set({
          shards: state.shards - cost + (opts?.tutorial ? 500 : 0),
          medals: state.medals + count + applied.medalBonus,
          owned: applied.owned,
          party: fillParty(applied.owned, state.party),
          featuredPity: featured ? planned.pity : state.featuredPity,
          standardPity: featured ? state.standardPity : planned.pity,
          featuredGuarantee: featured ? planned.guarantee : state.featuredGuarantee,
          dailySingle: !opts?.free && count === 1 ? today : state.dailySingle,
          seenIntro: opts?.tutorial ? true : state.seenIntro,
          history: [entry, ...state.history].slice(0, 24),
        });
        return applied.cards;
      },
      claimDaily: () => {
        const state = get();
        const today = todayKey();
        if (state.lastDaily === today) return false;
        set({
          shards: state.shards + DAILY_SHARDS,
          medals: state.medals + DAILY_MEDALS,
          lastDaily: today,
        });
        return true;
      },
      claimBundle: (id) => {
        const bundle = BUNDLES.find((item) => item.id === id);
        const state = get();
        if (!bundle || state.claimedBundles.includes(id)) return false;
        set({
          shards: state.shards + bundle.shards,
          medals: state.medals + bundle.medals,
          claimedBundles: [...state.claimedBundles, id],
        });
        return true;
      },
      exchange: (unitId) => {
        const unit = getUnit(unitId);
        const cost = unit.rarity === "nova" ? 40 : unit.id === "nyxara" || unit.id === "kael" ? 100 : null;
        const state = get();
        if (cost == null) return "no";
        if ((state.owned[unitId]?.stars ?? 0) >= 5) return "max";
        if (state.medals < cost) return "poor";
        const applied = applyPlans(state.owned, [{ unitId, rarity: unit.rarity, isFeatured: true }]);
        set({
          medals: state.medals - cost + applied.medalBonus,
          owned: applied.owned,
          party: fillParty(applied.owned, state.party),
        });
        return "ok";
      },
      toggleParty: (id) =>
        set((state) => {
          if (!state.owned[id]) return {};
          if (state.party.includes(id)) return { party: state.party.filter((slot) => slot !== id) };
          if (state.party.length < PARTY_MAX) return { party: [...state.party, id] };
          return { party: [...state.party.slice(0, PARTY_MAX - 1), id] };
        }),
      quickDeploy: () => set((state) => ({ party: fillParty(state.owned, []) })),
      grantVictory: (stageId) => {
        const stage = STAGES.find((item) => item.id === stageId);
        if (!stage) return null;
        const state = get();
        const prev = state.clears[stageId] ?? 0;
        const first = prev === 0;
        const shards = first ? stage.firstShards : stage.repeatShards;
        const medals = first ? stage.firstMedals : 0;
        const exp = stage.exp;
        const owned = { ...state.owned };
        for (const id of state.party) {
          if (owned[id]) owned[id] = addExp(owned[id], exp);
        }
        set({
          shards: state.shards + shards,
          medals: state.medals + medals,
          accountExp: state.accountExp + exp,
          clears: { ...state.clears, [stageId]: prev + 1 },
          owned,
        });
        return { shards, medals, exp, first };
      },
      setSound: (on) => set({ sound: on }),
      reset: () => set({ ...initial }),
    }),
    {
      name: "veilforge-save-v1",
      storage: createJSONStorage(() => localStorage),
      skipHydration: true,
      partialize: (state) => ({
        shards: state.shards,
        medals: state.medals,
        owned: state.owned,
        party: state.party,
        featuredPity: state.featuredPity,
        standardPity: state.standardPity,
        featuredGuarantee: state.featuredGuarantee,
        clears: state.clears,
        claimedBundles: state.claimedBundles,
        lastDaily: state.lastDaily,
        dailySingle: state.dailySingle,
        seenIntro: state.seenIntro,
        sound: state.sound,
        accountExp: state.accountExp,
        history: state.history,
      }),
    },
  ),
);
