import { RARITY_ORDER, UNITS } from "@/game/data";
import { partyPower } from "@/game/engine";
import { useGame } from "@/game/store";
import { ElementMark, Portrait, Stars, cn, fmt } from "@/components/veil/bits";

const SLOTS = [
  { column: "3 / span 2", tall: "h-36" },
  { column: "1 / span 3", tall: "h-40" },
  { column: "4 / span 3", tall: "h-40" },
  { column: "1 / span 3", tall: "h-44" },
  { column: "4 / span 3", tall: "h-44" },
];

export function LineupStage({ onRead, onCodex }: { onRead: (id: string) => void; onCodex: () => void }) {
  const owned = useGame((state) => state.owned);
  const party = useGame((state) => state.party);
  const toggleParty = useGame((state) => state.toggleParty);
  const quickDeploy = useGame((state) => state.quickDeploy);
  const power = partyPower(party, owned);
  const next = party.length < SLOTS.length ? party.length : -1;
  const bench = Object.values(owned).sort((a, b) => {
    const ua = UNITS.find((unit) => unit.id === a.id);
    const ub = UNITS.find((unit) => unit.id === b.id);
    const ra = ua ? RARITY_ORDER.indexOf(ua.rarity) : 9;
    const rb = ub ? RARITY_ORDER.indexOf(ub.rarity) : 9;
    return ra - rb || b.level - a.level;
  });

  return (
    <div className="flex h-full min-h-0 flex-col bg-ink">
      <div className="flex items-center justify-between px-3 pt-3">
        <div>
          <h1 className="font-display text-2xl tracking-wide text-gold">Lineup</h1>
          <p className="text-sm text-mist">
            Power <span className="text-bone">{fmt(power)}</span>
          </p>
        </div>
        <div className="flex items-center gap-2">
          <button type="button" onClick={onCodex} className="min-h-11 px-2 text-sm text-mist">
            Codex
          </button>
          <button
            type="button"
            onClick={() => quickDeploy()}
            className="min-h-11 rounded-xl border border-gold bg-gold px-3 text-sm font-medium text-ink"
          >
            Quick deploy
          </button>
        </div>
      </div>

      <div className="grid min-h-0 flex-1 grid-cols-6 content-center gap-x-2 gap-y-3 px-3 py-2">
        {SLOTS.map((slot, index) => {
          const id = party[index];
          const unit = id ? UNITS.find((item) => item.id === id) : undefined;
          const card = id ? owned[id] : undefined;
          const hot = index === next;
          return (
            <button
              key={index}
              type="button"
              onClick={() => id && onRead(id)}
              style={{ gridColumn: slot.column }}
              className="flex min-w-0 flex-col items-center"
              aria-label={unit ? unit.name : hot ? "Next ring" : "Empty ring"}
            >
              <span
                className={cn(
                  "block w-full overflow-hidden rounded-lg border-2 bg-panel",
                  slot.tall,
                  id ? "border-gold" : hot ? "border-gold/70" : "border-line",
                )}
              >
                {unit && card ? (
                  <Portrait id={unit.id} className="object-[center_18%]" />
                ) : (
                  <span className="block h-full w-full bg-ink" />
                )}
              </span>
              <span className="mt-1 max-w-full truncate text-xs text-bone">
                {unit ? unit.name.split(" ")[0] : hot ? "Open" : "Empty"}
              </span>
            </button>
          );
        })}
      </div>

      <div className="border-t border-line bg-deep px-3 py-2">
        <p className="mb-2 text-center text-xs text-bone">
          <span className="rounded border border-rift px-2 py-1 text-rift">Deployable {party.length}/5</span>
          <span className="ml-2 text-mist">
            {next >= 0 ? "Next ring is open." : "Line full. Tap a ring to clear it."}
          </span>
        </p>
        <div className="flex gap-2 overflow-x-auto pb-1">
          {bench.length === 0 && <p className="py-6 text-sm text-mist">Bind a name on the altar before you deploy.</p>}
          {bench.map((card) => {
            const unit = UNITS.find((item) => item.id === card.id);
            if (!unit) return null;
            const inParty = party.includes(card.id);
            return (
              <button
                key={card.id}
                type="button"
                onClick={() => toggleParty(card.id)}
                className={cn(
                  "w-16 shrink-0 overflow-hidden rounded-lg border-2 bg-panel text-left",
                  inParty ? "border-gold" : "border-line",
                )}
              >
                <span className="relative block h-16">
                  <Portrait id={card.id} />
                  <span className="absolute top-0.5 right-0.5 rounded bg-ink/80 p-0.5">
                    <ElementMark element={unit.element} />
                  </span>
                </span>
                <span className="block px-1 py-1">
                  <Stars count={card.stars} />
                </span>
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
}
