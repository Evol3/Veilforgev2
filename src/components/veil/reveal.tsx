import { useEffect, useState } from "react";
import { getUnit } from "@/game/data";
import { useGame } from "@/game/store";
import { sfx } from "@/game/sfx";
import type { PullCard } from "@/game/types";
import { GoldButton, Portrait, RarityTag, Stars, cn, frameClass } from "@/components/veil/bits";

type PullPhase = "anticipation" | "rarity" | "reveal" | "summary";

export function Reveal({ cards, onClose }: { cards: PullCard[]; onClose: () => void }) {
  const sound = useGame((state) => state.sound);
  const [opened, setOpened] = useState(0);
  const [phase, setPhase] = useState<PullPhase>("anticipation");

  useEffect(() => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) {
      setPhase("summary");
      setOpened(cards.length);
      return;
    }
    const timer = window.setTimeout(() => setPhase("rarity"), 800);
    return () => window.clearTimeout(timer);
  }, [cards.length]);

  useEffect(() => {
    if (phase !== "rarity") return;
    if (opened >= cards.length) {
      setPhase("summary");
      return;
    }
    const card = cards[opened];
    if (!card) return;
    const timer = window.setTimeout(() => {
      if (card.rarity === "eclipse") sfx.eclipse(sound);
      else if (card.rarity === "nova") sfx.nova(sound);
      else sfx.tick(sound);
      if (card.rarity === "eclipse") setPhase("reveal");
      else setOpened((value) => value + 1);
    }, 320);
    return () => window.clearTimeout(timer);
  }, [phase, opened, cards, sound]);

  function skip() {
    sfx.tick(sound);
    setOpened(cards.length);
    setPhase("summary");
  }

  function leaveReveal() {
    setOpened((value) => value + 1);
    setPhase("rarity");
  }

  const focus = phase === "reveal" ? cards[opened] : null;
  const impact = phase === "rarity" ? cards[opened] : null;
  const focusUnit = focus ? getUnit(focus.unitId) : null;
  const fresh = cards.filter((card) => card.isNew).length;
  const eclipses = cards.filter((card) => card.rarity === "eclipse");

  return (
    <div className="absolute inset-0 z-40 flex flex-col bg-ink">
      {phase === "anticipation" && (
        <div className="relative flex flex-1 items-center justify-center overflow-hidden">
          <img src="/veilforge/altar.jpg" alt="" className="absolute inset-0 h-full w-full object-cover opacity-60" />
          <div className="absolute inset-0 bg-ink/50" />
          <div className="rift-spin absolute h-72 w-72 rounded-full border border-gold/50" />
          <div className="rift-pulse absolute h-44 w-44 rounded-full border-2 border-rift" />
          <p className="relative font-display text-xl tracking-widest text-gold">THE RIFT OPENS</p>
          <button type="button" onClick={skip} className="absolute right-3 bottom-4 min-h-11 px-3 text-sm text-bone">
            Skip
          </button>
        </div>
      )}

      {focus && focusUnit && (
        <button type="button" onClick={leaveReveal} className="relative flex flex-1 flex-col text-left">
          <img src={focusUnit.art} alt="" className="absolute inset-0 h-full w-full object-cover object-top" />
          <div className="absolute inset-0 bg-gradient-to-t from-ink via-ink/20 to-ink/40" />
          <div className="relative mt-auto space-y-2 p-6 pb-10">
            <p className="font-display text-sm tracking-widest text-gold">ECLIPSE</p>
            <h2 className="font-display text-4xl">{focusUnit.name}</h2>
            <p className="text-sm text-mist">{focusUnit.title}</p>
            <p className="text-sm text-bone">{focus.isNew ? "A new pact." : `Star ${focus.starsAfter}. The bond thickens.`}</p>
            <p className="pt-2 text-xs tracking-widest text-gold uppercase">Tap to continue</p>
          </div>
        </button>
      )}

      {(phase === "rarity" || phase === "summary") && (
        <div className="flex flex-1 flex-col overflow-y-auto px-3 pt-4 pb-4">
          <div className="mb-3 flex items-end justify-between">
            <div>
              <p className="font-display text-xs tracking-widest text-gold">SUMMON</p>
              <h2 className="font-display text-2xl">{phase === "summary" ? "The rift closes" : "Drawing names"}</h2>
            </div>
            {phase !== "summary" && (
              <button type="button" onClick={skip} className="min-h-11 px-3 text-sm text-mist">
                Skip
              </button>
            )}
          </div>
          <div className="grid grid-cols-5 gap-1.5">
            {cards.map((card, index) => {
              const unit = getUnit(card.unitId);
              const shown = phase === "summary" || index < opened;
              return (
                <div
                  key={`${card.unitId}-${index}`}
                  className={cn(
                    "relative aspect-[2/3] overflow-hidden rounded-md border-2 bg-panel",
                    shown ? frameClass(card.rarity) : "border-line",
                  )}
                >
                  {shown ? (
                    <>
                      <Portrait id={unit.id} />
                      {card.isNew && (
                        <span className="absolute top-1 left-1 rounded bg-gold px-1 font-display text-xs text-ink">NEW</span>
                      )}
                    </>
                  ) : (
                    <div className="flex h-full items-center justify-center">
                      <span className="rift-pulse h-6 w-6 rounded-full border border-gold" />
                    </div>
                  )}
                </div>
              );
            })}
          </div>
          {phase === "rarity" && impact && (
            <p className="mt-3 font-display text-sm tracking-widest text-gold uppercase">{impact.rarity}</p>
          )}
          {phase === "summary" && (
            <div className="mt-4 space-y-3 vf-rise">
              <p className="text-sm text-mist">
                {fresh} new {fresh === 1 ? "pact" : "pacts"}
                {eclipses.length > 0
                  ? ` · ${eclipses.map((card) => getUnit(card.unitId).name).join(", ")}`
                  : " · no Eclipse this rift"}
              </p>
              <div className="flex flex-wrap gap-2">
                {cards
                  .filter((card) => card.isNew || card.rarity === "eclipse" || card.rarity === "nova")
                  .slice(0, 4)
                  .map((card) => {
                    const unit = getUnit(card.unitId);
                    return (
                      <span key={card.unitId + card.starsAfter} className="inline-flex items-center gap-2 text-xs text-bone">
                        <RarityTag rarity={unit.rarity} />
                        {unit.name}
                        {!card.isNew && <Stars count={card.starsAfter} />}
                      </span>
                    );
                  })}
              </div>
              <GoldButton onClick={onClose}>Take them in</GoldButton>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
