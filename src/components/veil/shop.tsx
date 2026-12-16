import { useState } from "react";
import { BUNDLES, UNITS, medalCost } from "@/game/data";
import { todayKey, useGame } from "@/game/store";
import { sfx } from "@/game/sfx";
import { GoldButton, Portrait, RarityTag, Stars, fmt } from "@/components/veil/bits";

export function ShopScreen() {
  const medals = useGame((state) => state.medals);
  const shards = useGame((state) => state.shards);
  const owned = useGame((state) => state.owned);
  const claimed = useGame((state) => state.claimedBundles);
  const lastDaily = useGame((state) => state.lastDaily);
  const claimDaily = useGame((state) => state.claimDaily);
  const claimBundle = useGame((state) => state.claimBundle);
  const exchange = useGame((state) => state.exchange);
  const sound = useGame((state) => state.sound);
  const [note, setNote] = useState<string | null>(null);
  const dailyReady = lastDaily !== todayKey();
  const stock = UNITS.filter((unit) => medalCost(unit) != null);

  function say(message: string, ok = true) {
    setNote(message);
    if (ok) sfx.nova(sound);
    else sfx.fail(sound);
  }

  return (
    <div className="space-y-4 p-4">
      <div>
        <p className="text-xs tracking-widest text-gold uppercase">Supply</p>
        <h1 className="font-display text-2xl tracking-wide">Contracts and medals</h1>
        <p className="text-sm leading-relaxed text-mist">
          These rites are honored free, once. No waking-world coin changes hands. You are holding {fmt(shards)} shards and{" "}
          {fmt(medals)} medals.
        </p>
      </div>

      {note && <p className="rounded-xl border border-line bg-panel px-3 py-2 text-sm text-bone">{note}</p>}

      <section className="space-y-2">
        <h2 className="font-display text-sm tracking-widest text-gold">Morning</h2>
        <article className="flex items-center justify-between gap-3 rounded-2xl border border-line bg-panel p-3">
          <div>
            <p className="font-display text-bone">Altar cooling</p>
            <p className="text-sm text-mist">180 shards · 1 medal</p>
          </div>
          <button
            type="button"
            disabled={!dailyReady}
            onClick={() => {
              if (claimDaily()) say("The morning rite is yours.");
            }}
            className="min-h-11 rounded-xl bg-gold px-3 font-display text-sm text-ink disabled:opacity-40"
          >
            {dailyReady ? "Claim" : "Taken"}
          </button>
        </article>
      </section>

      <section className="space-y-2">
        <h2 className="font-display text-sm tracking-widest text-gold">Contracts</h2>
        {BUNDLES.map((bundle) => {
          const taken = claimed.includes(bundle.id);
          return (
            <article key={bundle.id} className="space-y-2 rounded-2xl border border-line bg-panel p-3">
              <div className="flex items-start justify-between gap-3">
                <div>
                  <p className="text-xs tracking-widest text-gold uppercase">{bundle.tag}</p>
                  <h3 className="font-display text-xl">{bundle.name}</h3>
                </div>
                <p className="text-right text-sm text-bone">
                  {fmt(bundle.shards)} shards
                  {bundle.medals > 0 ? ` · ${bundle.medals} medals` : ""}
                </p>
              </div>
              <p className="text-sm text-mist">{bundle.blurb}</p>
              <GoldButton
                disabled={taken}
                onClick={() => {
                  if (claimBundle(bundle.id)) say(`${bundle.name} is signed.`);
                }}
              >
                {taken ? "Honored" : "Sign the contract"}
              </GoldButton>
            </article>
          );
        })}
      </section>

      <section className="space-y-2">
        <h2 className="font-display text-sm tracking-widest text-gold">Medal exchange</h2>
        <p className="text-sm text-mist">Featured Eclipses are 100. Novas are 40. A finished five-star pact cannot be bought again.</p>
        {stock.map((unit) => {
          const cost = medalCost(unit) ?? 0;
          const mine = owned[unit.id];
          const maxed = (mine?.stars ?? 0) >= 5;
          return (
            <article key={unit.id} className="flex gap-3 rounded-2xl border border-line bg-panel p-2">
              <div className="h-20 w-14 overflow-hidden rounded-lg">
                <Portrait id={unit.id} />
              </div>
              <div className="flex min-w-0 flex-1 flex-col justify-between">
                <div>
                  <RarityTag rarity={unit.rarity} />
                  <p className="truncate font-display text-bone">{unit.name}</p>
                  {mine ? <Stars count={mine.stars} /> : <p className="text-xs text-mist">Unbound</p>}
                </div>
                <button
                  type="button"
                  disabled={maxed || medals < cost}
                  onClick={() => {
                    const result = exchange(unit.id);
                    if (result === "ok") say(mine ? `${unit.name} gains a star.` : `${unit.name} answers the medal.`);
                    else if (result === "max") say("That pact is already complete.", false);
                    else say("Not enough medals.", false);
                  }}
                  className="min-h-11 self-start rounded-lg border border-gold px-3 text-sm text-gold disabled:opacity-40"
                >
                  {maxed ? "Complete" : `${cost} medals`}
                </button>
              </div>
            </article>
          );
        })}
      </section>
    </div>
  );
}
