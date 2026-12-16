import { useState } from "react";
import { BANNERS, HARD_PITY, MULTI_COST, SOFT_PITY, getUnit } from "@/game/data";
import { rateText } from "@/game/engine";
import { singleCost, todayKey, useGame } from "@/game/store";
import { unlockAudio, sfx } from "@/game/sfx";
import type { PullCard } from "@/game/types";
import { GhostButton, GoldButton, Portrait, cn } from "@/components/veil/bits";

export function SummonScreen({
  bannerId,
  onBanner,
  onReveal,
  onShop,
}: {
  bannerId: string;
  onBanner: (id: string) => void;
  onReveal: (cards: PullCard[]) => void;
  onShop: () => void;
}) {
  const pull = useGame((state) => state.pull);
  const pityFeatured = useGame((state) => state.featuredPity);
  const pityStandard = useGame((state) => state.standardPity);
  const guarantee = useGame((state) => state.featuredGuarantee);
  const dailySingle = useGame((state) => state.dailySingle);
  const sound = useGame((state) => state.sound);
  const history = useGame((state) => state.history);
  const [ratesOpen, setRatesOpen] = useState(false);
  const [historyOpen, setHistoryOpen] = useState(false);
  const [note, setNote] = useState<string | null>(null);
  const banner = BANNERS.find((item) => item.id === bannerId) ?? BANNERS[0]!;
  const featured = banner.featuredId ? getUnit(banner.featuredId) : getUnit("nyxara");
  const pity = banner.kind === "featured" ? pityFeatured : pityStandard;
  const oneCost = singleCost(dailySingle, todayKey());
  const featuredRate = banner.kind === "featured" ? banner.rates.eclipse * (guarantee ? 1 : 0.5) : 0;

  function spend(count: 1 | 10) {
    unlockAudio();
    const cards = pull(banner.id, count);
    if (!cards) {
      sfx.fail(sound);
      setNote("The altar is short on shards.");
      return;
    }
    setNote(null);
    onReveal(cards);
  }

  return (
    <div className="relative">
      <div className="relative h-80 overflow-hidden">
        <Portrait id={featured.id} className="absolute inset-0" />
        <div className="absolute inset-0 bg-gradient-to-t from-deep via-deep/20 to-deep/30" />
        <div className="absolute inset-x-0 bottom-0 space-y-1 p-4">
          <p className="text-xs tracking-widest text-gold uppercase">{banner.kicker}</p>
          <h1 className="font-display text-3xl tracking-wide">{banner.name}</h1>
          <p className="text-sm text-bone">{banner.kind === "featured" ? featured.name : "The whole veil"}</p>
          <p className="text-xs text-mist">{banner.ends}</p>
        </div>
      </div>

      <div className="flex gap-2 overflow-x-auto px-4 pt-3">
        {BANNERS.map((item) => (
          <button
            key={item.id}
            type="button"
            onClick={() => onBanner(item.id)}
            className={cn(
              "min-h-11 shrink-0 rounded-full border px-3 text-sm",
              item.id === banner.id ? "border-gold bg-gold text-ink" : "border-line bg-panel text-bone",
            )}
          >
            {item.name}
          </button>
        ))}
      </div>

      <div className="space-y-3 p-4">
        <p className="text-sm leading-relaxed text-mist">{banner.blurb}</p>
        <div className="rounded-2xl border border-line bg-panel p-3">
          <div className="mb-2 flex items-center justify-between text-xs text-mist">
            <span>{banner.kind === "featured" ? "Festival pity" : "Standard pity"}</span>
            <span className="text-bone">
              {pity}/{HARD_PITY}
            </span>
          </div>
          <div className="h-2 overflow-hidden rounded-full bg-line">
            <div className="h-full bg-gold" style={{ width: `${(pity / HARD_PITY) * 100}%` }} />
          </div>
          <p className="mt-2 text-sm text-bone">
            {banner.kind === "featured" && guarantee
              ? `Next Eclipse is ${featured.name}.`
              : `${HARD_PITY - pity} until a promised Eclipse.`}
          </p>
        </div>

        {note && (
          <p className="rounded-xl border border-rift/50 bg-panel px-3 py-2 text-sm text-rift">
            {note}{" "}
            <button type="button" className="font-display text-gold" onClick={onShop}>
              Open supply
            </button>
          </p>
        )}

        <GoldButton onClick={() => spend(10)}>10 rifts · {MULTI_COST}</GoldButton>
        <GhostButton onClick={() => spend(1)}>
          1 rift · {oneCost}
          {oneCost < 100 ? " · morning price" : ""}
        </GhostButton>
        <button type="button" onClick={() => setRatesOpen(true)} className="min-h-11 w-full text-sm text-mist">
          Rates, pity, and the coin flip
        </button>
        <button type="button" onClick={() => setHistoryOpen(true)} className="min-h-11 w-full text-sm text-mist">
          Banner history · {history.length}
        </button>
      </div>

      {ratesOpen && (
        <div className="fixed inset-0 z-50 flex justify-center bg-ink/80" role="dialog" aria-modal="true">
          <div className="flex h-full w-full max-w-md flex-col bg-deep p-4">
            <div className="mb-3 flex items-center justify-between">
              <h2 className="font-display text-2xl">How the rift rolls</h2>
              <button type="button" className="min-h-11 px-3 text-sm text-gold" onClick={() => setRatesOpen(false)}>
                Close
              </button>
            </div>
            <div className="space-y-3 overflow-y-auto text-sm leading-relaxed text-mist">
              <p>
                SSR Eclipse {rateText(banner.rates.eclipse)} · SR Nova {rateText(banner.rates.nova)} · R{" "}
                {rateText(banner.rates.spark + banner.rates.blaze)} (Spark {rateText(banner.rates.spark)}, Blaze{" "}
                {rateText(banner.rates.blaze)})
              </p>
              {banner.kind === "featured" && (
                <p>
                  On this festival, {featured.name} is {rateText(featuredRate)}
                  {guarantee ? " — the promise is already yours." : ". That is half of every Eclipse, until you miss."}
                </p>
              )}
              <p>
                A 10-rift summon promises at least one Nova. Soft pity starts at {SOFT_PITY}: the Eclipse chance climbs
                each pull. Hard pity at {HARD_PITY} is an Eclipse no matter what. Featured Eclipse is a 50/50. A loss
                guarantees the featured fighter on the next Eclipse.
              </p>
              <p>
                Festival banners share one pity. Lose the coin flip and the next Eclipse on any festival is the
                featured fighter. The standard veil keeps a separate count and never flips that coin.
              </p>
              <p>Every rift also drops a pact medal. 100 medals buy the featured Eclipse. 40 buy a Nova.</p>
              <p>Rolled on this device. Nothing here is sold for waking-world money.</p>
            </div>
          </div>
        </div>
      )}

      {historyOpen && (
        <div className="fixed inset-0 z-50 flex justify-center bg-ink/80" role="dialog" aria-modal="true">
          <div className="flex h-full w-full max-w-md flex-col bg-deep p-4">
            <div className="mb-3 flex items-center justify-between">
              <h2 className="font-display text-2xl">Banner history</h2>
              <button type="button" className="min-h-11 px-3 text-sm text-gold" onClick={() => setHistoryOpen(false)}>
                Close
              </button>
            </div>
            <div className="space-y-3 overflow-y-auto text-sm">
              {history.length === 0 && <p className="text-mist">No rifts recorded on this device yet.</p>}
              {history.map((entry) => (
                <div key={entry.id} className="border-t border-line pt-2">
                  <p className="text-xs tracking-widest text-gold uppercase">
                    {entry.bannerId} · {entry.count}
                  </p>
                  {entry.lines.map((line, index) => (
                    <p key={`${entry.id}-${index}`} className="text-bone">
                      {getUnit(line.unitId).name}
                      <span className="text-mist">
                        {" "}
                        · {line.rarity}
                        {line.isFeatured ? " · featured" : ""}
                        {line.isNew ? " · new" : ""}
                      </span>
                    </p>
                  ))}
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
