import { useMemo, useState } from "react";
import { ELEMENT_LABEL, RARITY_LABEL, RARITY_ORDER, UNITS, bannerForUnit, medalCost } from "@/game/data";
import { expToNext, unitStats } from "@/game/engine";
import { getKit } from "@/game/kits";
import { useGame } from "@/game/store";
import type { Rarity } from "@/game/types";
import { ElementTag, GhostButton, Portrait, RarityTag, Stars, cn, frameClass, fmt } from "@/components/veil/bits";
import { LineupStage } from "@/components/veil/lineup";

export function RosterScreen({ onSeek }: { onSeek: (bannerId: string) => void }) {
  const owned = useGame((state) => state.owned);
  const party = useGame((state) => state.party);
  const toggleParty = useGame((state) => state.toggleParty);
  const [rarity, setRarity] = useState<Rarity | "all">("all");
  const [ownedOnly, setOwnedOnly] = useState(false);
  const [selected, setSelected] = useState<string | null>(null);
  const [view, setView] = useState<"lineup" | "codex">("lineup");

  const list = useMemo(() => {
    return UNITS.filter((unit) => (rarity === "all" ? true : unit.rarity === rarity))
      .filter((unit) => (ownedOnly ? !!owned[unit.id] : true))
      .slice()
      .sort((a, b) => RARITY_ORDER.indexOf(a.rarity) - RARITY_ORDER.indexOf(b.rarity));
  }, [owned, ownedOnly, rarity]);

  const unit = selected ? UNITS.find((item) => item.id === selected) ?? null : null;
  const card = unit ? owned[unit.id] : undefined;

  return (
    <div className="h-full min-h-0">
      {view === "lineup" ? (
        <LineupStage onRead={setSelected} onCodex={() => setView("codex")} />
      ) : (
    <div className="h-full space-y-3 overflow-y-auto p-4">
      <div className="flex items-start justify-between gap-3">
        <div>
          <p className="text-xs tracking-widest text-gold uppercase">The pact</p>
          <h1 className="font-display text-2xl tracking-wide">Bound and hunted</h1>
          <p className="text-sm text-mist">Tap a fighter to read them. The sheet still sets the five rings.</p>
        </div>
        <button type="button" onClick={() => setView("lineup")} className="min-h-11 shrink-0 text-sm text-gold">
          Lineup
        </button>
      </div>

      <div className="flex gap-2 overflow-x-auto">
        <Filter on={rarity === "all"} onClick={() => setRarity("all")}>
          All
        </Filter>
        {RARITY_ORDER.map((item) => (
          <Filter key={item} on={rarity === item} onClick={() => setRarity(item)}>
            {RARITY_LABEL[item]}
          </Filter>
        ))}
        <Filter on={ownedOnly} onClick={() => setOwnedOnly((value) => !value)}>
          Bound
        </Filter>
      </div>

      <div className="grid grid-cols-3 gap-2">
        {list.map((item) => {
          const mine = owned[item.id];
          const inParty = party.includes(item.id);
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => setSelected(item.id)}
              className={cn(
                "overflow-hidden rounded-xl border-2 bg-panel text-left",
                frameClass(item.rarity),
                inParty && "ring-2 ring-gold",
              )}
            >
              <div className="relative h-32">
                <Portrait id={item.id} dim={!mine} />
                {!mine && (
                  <span className="absolute top-1 left-1 rounded bg-ink/80 px-1.5 py-0.5 text-xs text-mist">Unbound</span>
                )}
              </div>
              <div className="space-y-0.5 px-2 py-1.5">
                <p className="truncate text-xs text-bone">{item.name}</p>
                {mine ? <Stars count={mine.stars} /> : <p className="text-xs text-mist">{RARITY_LABEL[item.rarity]}</p>}
              </div>
            </button>
          );
        })}
      </div>

      </div>
      )}

      {unit && (
        <div className="fixed inset-0 z-50 flex justify-center bg-ink/75">
          <div className="flex h-full w-full max-w-md flex-col bg-deep">
            <div className="relative h-80 shrink-0">
              <Portrait id={unit.id} dim={!card} />
              <div className="absolute inset-0 bg-gradient-to-t from-deep via-transparent to-deep/30" />
              <button
                type="button"
                onClick={() => setSelected(null)}
                className="absolute top-3 right-3 min-h-11 rounded-full border border-line bg-ink/70 px-3 text-sm"
              >
                Close
              </button>
              <div className="absolute inset-x-0 bottom-0 space-y-1 p-4">
                <div className="flex items-center gap-2">
                  <RarityTag rarity={unit.rarity} />
                  <ElementTag element={unit.element} />
                </div>
                <h2 className="font-display text-3xl">{unit.name}</h2>
                <p className="text-sm text-mist">{unit.title}</p>
              </div>
            </div>
            <div className="flex-1 space-y-3 overflow-y-auto p-4">
              <p className="text-sm leading-relaxed text-bone">{unit.lore}</p>
              {getKit(unit.id) ? (
                <div className="space-y-2">
                  {(
                    [
                      ["Passive", getKit(unit.id)!.passive.name, getKit(unit.id)!.passive.blurb],
                      ["Strike", getKit(unit.id)!.strike.name, `${getKit(unit.id)!.strike.motion} ${getKit(unit.id)!.strike.blurb}`],
                      ["Skill", getKit(unit.id)!.skill.name, `${getKit(unit.id)!.skill.motion} ${getKit(unit.id)!.skill.blurb}`],
                      ["Ultimate", getKit(unit.id)!.ult.name, `${getKit(unit.id)!.ult.motion} ${getKit(unit.id)!.ult.blurb}`],
                    ] as const
                  ).map(([kicker, name, text]) => (
                    <div key={kicker} className="rounded-2xl border border-line bg-panel p-3">
                      <p className="text-[10px] tracking-widest text-mist uppercase">{kicker}</p>
                      <p className="font-display text-gold">{name}</p>
                      <p className="text-sm text-mist">{text}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="rounded-2xl border border-line bg-panel p-3">
                  <p className="font-display text-gold">{unit.skill.name}</p>
                  <p className="text-sm text-mist">{unit.skill.blurb}</p>
                </div>
              )}
              {card ? (
                <StatsBlock
                  hp={unitStats(unit, card.level, card.stars).hp}
                  atk={unitStats(unit, card.level, card.stars).atk}
                  def={unitStats(unit, card.level, card.stars).def}
                  spd={unitStats(unit, card.level, card.stars).spd}
                  level={card.level}
                  exp={card.exp}
                  stars={card.stars}
                />
              ) : (
                <p className="text-sm text-mist">
                  Not bound. Base rite: {unit.hp} HP · {unit.atk} ATK · {unit.role}.
                </p>
              )}
              {card ? (
                <GhostButton onClick={() => toggleParty(unit.id)}>
                  {party.includes(unit.id) ? "Leave the line" : party.length >= 5 ? "Replace the last" : "Stand on a ring"}
                </GhostButton>
              ) : (
                <GhostButton
                  onClick={() => {
                    setSelected(null);
                    onSeek(bannerForUnit(unit.id));
                  }}
                >
                  Seek on {bannerForUnit(unit.id) === "standard" ? "the standard veil" : "their festival"}
                </GhostButton>
              )}
              {medalCost(unit) != null && (
                <p className="text-center text-xs text-mist">Supply will sell this pact for {medalCost(unit)} medals.</p>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function Filter({ on, onClick, children }: { on: boolean; onClick: () => void; children: string }) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={cn(
        "min-h-11 shrink-0 rounded-full border px-3 text-sm",
        on ? "border-gold bg-gold text-ink" : "border-line bg-panel text-bone",
      )}
    >
      {children}
    </button>
  );
}

function StatsBlock({
  hp,
  atk,
  def,
  spd,
  level,
  exp,
  stars,
}: {
  hp: number;
  atk: number;
  def: number;
  spd: number;
  level: number;
  exp: number;
  stars: number;
}) {
  const need = expToNext(level);
  return (
    <div className="space-y-2 rounded-2xl border border-line bg-panel p-3">
      <div className="flex items-center justify-between">
        <span className="text-sm">Level {level}</span>
        <Stars count={stars} />
      </div>
      <div className="h-1.5 overflow-hidden rounded-full bg-ink">
        <div className="h-full bg-nova" style={{ width: level >= 40 ? "100%" : `${(exp / need) * 100}%` }} />
      </div>
      <div className="grid grid-cols-4 gap-2 text-center text-sm">
        <Stat label="HP" value={hp} />
        <Stat label="ATK" value={atk} />
        <Stat label="DEF" value={def} />
        <Stat label="SPD" value={spd} />
      </div>
      <p className="text-xs text-mist">{ELEMENT_LABEL.flame} beats Bloom · Bloom beats Tide · Tide beats Storm · Storm beats Flame. Void cuts everyone.</p>
    </div>
  );
}

function Stat({ label, value }: { label: string; value: number }) {
  return (
    <div>
      <p className="font-display text-bone">{fmt(value)}</p>
      <p className="text-xs text-mist">{label}</p>
    </div>
  );
}
