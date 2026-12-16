import { ChevronRight } from "lucide-react";
import { HARD_PITY, STAGES, getUnit } from "@/game/data";
import { nextStage, partyPower, unitStats } from "@/game/engine";
import { todayKey, useGame } from "@/game/store";
import type { Tab } from "@/game/types";
import { ElementTag, GoldButton, Portrait, RarityTag, Stars, fmt } from "@/components/veil/bits";

export function HomeScreen({
  onGo,
  onChronicle,
  onCasting,
}: {
  onGo: (tab: Tab) => void;
  onChronicle: () => void;
  onCasting: () => void;
}) {
  const shards = useGame((state) => state.shards);
  const owned = useGame((state) => state.owned);
  const party = useGame((state) => state.party);
  const pity = useGame((state) => state.featuredPity);
  const guarantee = useGame((state) => state.featuredGuarantee);
  const clears = useGame((state) => state.clears);
  const lastDaily = useGame((state) => state.lastDaily);
  const claimDaily = useGame((state) => state.claimDaily);
  const leaderId = party[0];
  const leader = leaderId ? getUnit(leaderId) : null;
  const card = leaderId ? owned[leaderId] : null;
  const stats = leader && card ? unitStats(leader, card.level, card.stars) : null;
  const upcoming = nextStage(clears, STAGES);
  const dailyReady = lastDaily !== todayKey();

  return (
    <div>
      <section className="relative h-[62dvh] overflow-hidden">
        {leader ? (
          <Portrait id={leader.id} className="absolute inset-0" />
        ) : (
          <img src="/veilforge/altar.jpg" alt="" className="absolute inset-0 h-full w-full object-cover" />
        )}
        <div className="absolute inset-0 bg-gradient-to-t from-deep from-8% via-deep/10 to-ink/30" />
        <div className="absolute inset-x-0 bottom-0 space-y-1 px-4 pb-4">
          {leader && card ? (
            <>
              <div className="flex items-center gap-2">
                <RarityTag rarity={leader.rarity} />
                <ElementTag element={leader.element} />
                <span className="text-xs text-bone">Power {fmt(partyPower(party, owned))}</span>
              </div>
              <h1 className="font-display text-4xl tracking-wide">{leader.name}</h1>
              <p className="text-sm text-bone">{leader.title}</p>
              <div className="flex items-center gap-3 pt-1 text-xs text-bone">
                <Stars count={card.stars} />
                <span>Lv {card.level}</span>
                <span>ATK {fmt(stats?.atk ?? 0)}</span>
              </div>
            </>
          ) : (
            <h1 className="font-display text-3xl">The altar is quiet</h1>
          )}
        </div>
      </section>

      <div className="space-y-2 px-4 pt-3 pb-4">
        <div>
          <div className="mb-1 flex items-center justify-between text-xs text-mist">
            <span>Festival</span>
            <span className="text-bone">
              {guarantee ? "Featured promised" : `${HARD_PITY - pity} until an Eclipse`}
            </span>
          </div>
          <div className="h-1 overflow-hidden rounded-full bg-line">
            <div className="h-full bg-gold" style={{ width: `${(pity / HARD_PITY) * 100}%` }} />
          </div>
        </div>

        <GoldButton onClick={() => onGo("summon")}>
          {shards >= 1000 ? "Summon · 10 ready" : "Open the rift"}
        </GoldButton>

        <Row
          kicker="Next rift"
          title={upcoming.name}
          detail={upcoming.chapterName}
          onClick={() => onGo("battle")}
        />
        <Row kicker="Chronicle" title="Vesper’s war" detail="Ten chapters" onClick={onChronicle} />
        <Row kicker="Casting" title="The hundred" detail="Choose who gets drawn" onClick={onCasting} />
        <button
          type="button"
          onClick={() => claimDaily()}
          disabled={!dailyReady}
          className="flex min-h-12 w-full items-center justify-between px-1 text-left disabled:opacity-40"
        >
          <span className="text-sm text-mist">Morning rite · 180 shards</span>
          <span className="font-display text-sm text-gold">{dailyReady ? "Claim" : "Taken"}</span>
        </button>
      </div>
    </div>
  );
}

function Row({
  kicker,
  title,
  detail,
  onClick,
}: {
  kicker: string;
  title: string;
  detail: string;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className="flex min-h-14 w-full items-center justify-between border-t border-line py-2 text-left"
    >
      <span>
        <span className="block text-xs tracking-widest text-gold uppercase">{kicker}</span>
        <span className="font-display text-lg">{title}</span>
        <span className="block text-xs text-mist">{detail}</span>
      </span>
      <ChevronRight className="size-5 text-mist" aria-hidden="true" />
    </button>
  );
}