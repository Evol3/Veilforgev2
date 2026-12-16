import { useEffect, useRef, useState } from "react";
import { STAGES, getUnit } from "@/game/data";
import {
  buildCombatants,
  isUnlocked,
  livingOrder,
  outlook,
  pactLine,
  partyPower,
  resolveHit,
  type Combatant,
} from "@/game/engine";
import { sfx } from "@/game/sfx";
import { useGame, type Reward } from "@/game/store";
import type { Stage } from "@/game/types";
import { getKit } from "@/game/kits";
import { GhostButton, GoldButton, cn, fmt } from "@/components/veil/bits";
import { PlatformActor } from "@/components/veil/cast";

type FloatText = { id: number; key: string; text: string; crit: boolean };
type Phase = "fight" | "win" | "lose";

export function BattleScreen() {
  const [stageId, setStageId] = useState<string | null>(null);
  const stage = STAGES.find((item) => item.id === stageId) ?? null;
  if (!stage) return <StageList onPick={setStageId} />;
  return <Fight key={stage.id} stage={stage} onExit={() => setStageId(null)} />;
}

function StageList({ onPick }: { onPick: (id: string) => void }) {
  const clears = useGame((state) => state.clears);
  const party = useGame((state) => state.party);
  const owned = useGame((state) => state.owned);
  const power = partyPower(party, owned);
  const line = pactLine(party.map((id) => getUnit(id).element));

  return (
    <div className="space-y-4 p-4">
      <div>
        <p className="text-xs tracking-widest text-gold uppercase">Rifts</p>
        <h1 className="font-display text-2xl tracking-wide">Walk in and take a name</h1>
        <p className="text-sm text-mist">Party power {fmt(power)}. Two of one element share a pact. Three share a stronger one.</p>
        <p className={cn("text-xs capitalize", line ? "text-gold" : "text-mist")}>
          {line ?? "No elemental pact yet. Pair two of a kind."}
        </p>
      </div>
      {party.length === 0 && <p className="text-sm text-rift">Bind a party before you step through.</p>}
      {[...new Set(STAGES.map((stage) => stage.chapter))].map((chapter) => (
        <section key={chapter} className="space-y-2">
          <h2 className="font-display text-sm tracking-widest text-gold">
            {STAGES.find((stage) => stage.chapter === chapter)?.chapterName}
          </h2>
          {STAGES.filter((stage) => stage.chapter === chapter).map((stage) => {
            const open = isUnlocked(stage.id, clears, STAGES);
            const cleared = (clears[stage.id] ?? 0) > 0;
            const mood = outlook(power, stage.power);
            return (
              <button
                key={stage.id}
                type="button"
                disabled={!open || party.length === 0}
                onClick={() => onPick(stage.id)}
                className="flex min-h-16 w-full items-center justify-between gap-3 rounded-xl border border-line bg-panel px-3 py-2 text-left disabled:opacity-40"
              >
                <span>
                  <span className="block font-display text-bone">{stage.name}</span>
                  <span className="block text-xs text-mist">{stage.blurb}</span>
                </span>
                <span className="shrink-0 text-right text-xs">
                  <span className={cn("block", mood === "Outmatched" ? "text-rift" : mood === "Favored" ? "text-gold" : "text-bone")}>
                    {open ? mood : "Sealed"}
                  </span>
                  <span className="text-mist">{cleared ? "Cleared" : `${stage.firstShards} shards`}</span>
                </span>
              </button>
            );
          })}
        </section>
      ))}
    </div>
  );
}

function Fight({ stage, onExit }: { stage: Stage; onExit: () => void }) {
  const party = useGame((state) => state.party);
  const owned = useGame((state) => state.owned);
  const sound = useGame((state) => state.sound);
  const clears = useGame((state) => state.clears);
  const grantVictory = useGame((state) => state.grantVictory);

  const initial = buildCombatants(stage, party, owned);
  const [fighters, setFighters] = useState<Combatant[]>(initial);
  const [order, setOrder] = useState<string[]>(() => livingOrder(initial).map((unit) => unit.key));
  const [cursor, setCursor] = useState(0);
  const [round, setRound] = useState(1);
  const [phase, setPhase] = useState<Phase>("fight");
  const [auto, setAuto] = useState(false);
  const [pin, setPin] = useState<string | null>(null);
  const [log, setLog] = useState<string[]>([`${stage.name}. The rift holds.`]);
  const [floats, setFloats] = useState<FloatText[]>([]);
  const [swing, setSwing] = useState<{
    id: number;
    actor: string;
    target: string;
    kind: "strike" | "skill" | "ult";
    name: string;
  } | null>(null);
  const [shake, setShake] = useState(false);
  const [retreat, setRetreat] = useState(false);
  const [taken, setTaken] = useState(false);
  const [reward, setReward] = useState<Reward | null>(null);

  const fightersRef = useRef(fighters);
  const orderRef = useRef(order);
  const cursorRef = useRef(cursor);
  const roundRef = useRef(round);
  const phaseRef = useRef(phase);
  const pinRef = useRef(pin);
  const lock = useRef(false);
  const floatId = useRef(1);
  fightersRef.current = fighters;
  orderRef.current = order;
  cursorRef.current = cursor;
  roundRef.current = round;
  phaseRef.current = phase;
  pinRef.current = pin;

  const actorKey = order[cursor];
  const actor = fighters.find((unit) => unit.key === actorKey);

  function perform(kind: "strike" | "skill" | "ult") {
    if (lock.current || phaseRef.current !== "fight") return;
    const list = fightersRef.current.map((unit) => ({ ...unit }));
    const currentOrder = orderRef.current;
    const index = cursorRef.current;
    const actorNow = list.find((unit) => unit.key === currentOrder[index]);
    if (!actorNow || actorNow.hp <= 0) return;
    const kit = getKit(actorNow.unitId);
    if (kit) {
      if (actorNow.gauge < kit[kind].cost) return;
    } else if (kind === "ult" || (kind === "skill" && actorNow.gauge < 100)) {
      return;
    }
    const foes = list.filter((unit) => unit.side !== actorNow.side && unit.hp > 0);
    if (foes.length === 0) return;
    const pinned = foes.find((unit) => unit.key === pinRef.current);
    const target =
      actorNow.side === "ally" && pinned
        ? pinned
        : foes.slice().sort((a, b) => a.hp / a.maxHp - b.hp / b.maxHp)[0]!;
    lock.current = true;
    const hit = resolveHit(actorNow, target, kind);
    target.hp = Math.max(0, target.hp - hit.damage);
    actorNow.hp = Math.min(actorNow.maxHp, actorNow.hp + hit.heal);
    const friends = list.filter((unit) => unit.side === actorNow.side && unit.hp > 0);
    if (hit.mendAll > 0) {
      for (const friend of friends) friend.hp = Math.min(friend.maxHp, friend.hp + hit.mendAll);
    }
    if (hit.mendLow > 0 && friends.length > 0) {
      const low = friends.slice().sort((a, b) => a.hp / a.maxHp - b.hp / b.maxHp)[0]!;
      low.hp = Math.min(low.maxHp, low.hp + hit.mendLow);
    }
    if (kit) {
      const move = kit[kind];
      actorNow.gauge = Math.min(100, Math.max(0, actorNow.gauge - move.cost + move.gain));
      if (move.defDown) target.defDown = move.defDown;
    } else if (kind === "skill") {
      actorNow.gauge = 0;
      if (actorNow.skill.atkBuff) actorNow.atkBuff = actorNow.skill.atkBuff;
      if (actorNow.skill.defDown) target.defDown = actorNow.skill.defDown;
    } else {
      actorNow.gauge = Math.min(100, actorNow.gauge + 34);
      if (actorNow.atkBuff > 0) actorNow.atkBuff -= 1;
    }
    if (actorNow.unitId === "nyxara" && target.hp <= 0) actorNow.gauge = Math.min(100, actorNow.gauge + 20);
    if (target.hp > 0) target.gauge = Math.min(100, target.gauge + 16);

    const id = floatId.current++;
    window.setTimeout(() => {
      setFloats((prev) => [...prev, { id, key: target.key, text: String(hit.damage), crit: hit.crit }]);
      if (hit.crit) {
        setShake(true);
        window.setTimeout(() => setShake(false), 180);
      }
      sfx.hit(sound);
    }, 420);
    window.setTimeout(() => setFloats((prev) => prev.filter((item) => item.id !== id)), 1200);
    const moveName = kit ? kit[kind].name : kind === "skill" ? actorNow.skill.name : "strikes";
    setLog((prev) => [`${actorNow.name} ${moveName} ${target.name} for ${hit.damage}${hit.crit ? " crit" : ""}.`, ...prev].slice(0, 4));
    const swingId = floatId.current;
    const swingMs = kind === "ult" ? 1100 : kind === "skill" ? 900 : 780;
    setSwing({
      id: swingId,
      actor: actorNow.key,
      target: target.key,
      kind,
      name: kit ? kit[kind].name : moveName,
    });
    window.setTimeout(() => {
      setSwing((current) => (current?.id === swingId ? null : current));
    }, swingMs);

    const alliesAlive = list.some((unit) => unit.side === "ally" && unit.hp > 0);
    const enemiesAlive = list.some((unit) => unit.side === "enemy" && unit.hp > 0);
    setFighters(list);
    if (!enemiesAlive || !alliesAlive) {
      setPhase(enemiesAlive ? "lose" : "win");
      if (enemiesAlive) sfx.fail(sound);
      else sfx.win(sound);
      return;
    }

    let next = index + 1;
    let nextOrder = currentOrder;
    let nextRound = roundRef.current;
    let guard = 0;
    while (guard < 24) {
      if (next >= nextOrder.length) {
        list.forEach((unit) => {
          if (unit.defDown > 0) unit.defDown -= 1;
          unit.bargain = true;
        });
        nextOrder = livingOrder(list).map((unit) => unit.key);
        next = 0;
        nextRound += 1;
      }
      const candidate = list.find((unit) => unit.key === nextOrder[next]);
      if (candidate && candidate.hp > 0) break;
      next += 1;
      guard += 1;
    }
    setOrder(nextOrder);
    setCursor(next);
    setRound(nextRound);
    if (pinRef.current && !list.some((unit) => unit.key === pinRef.current && unit.hp > 0)) setPin(null);
  }

  const performRef = useRef(perform);
  performRef.current = perform;

  useEffect(() => {
    lock.current = false;
  }, [cursor, phase]);

  useEffect(() => {
    if (phase !== "fight" || !actor || actor.hp <= 0) return;
    const shouldAuto = auto || actor.side === "enemy";
    if (!shouldAuto) return;
    const kit = actor ? getKit(actor.unitId) : null;
    const kind = kit
      ? actor.gauge >= 100
        ? "ult"
        : actor.gauge >= 50
          ? "skill"
          : "strike"
      : actor.gauge >= 100
        ? "skill"
        : "strike";
    const timer = window.setTimeout(() => performRef.current(kind), 720);
    return () => window.clearTimeout(timer);
  }, [phase, auto, actorKey, actor]);

  const yourTurn = phase === "fight" && actor?.side === "ally" && !auto;
  const previewFirst = useRef((clears[stage.id] ?? 0) === 0).current;

  function collect() {
    if (taken) return;
    setTaken(true);
    setReward(grantVictory(stage.id));
  }

  const allies = fighters.filter((unit) => unit.side === "ally");
  const enemies = fighters.filter((unit) => unit.side === "enemy");
  const actorKit = actor ? getKit(actor.unitId) : null;
  const actionOf = (key: string) => (swing?.actor === key ? swing.kind : "idle");

  return (
    <div className={cn("flex min-h-full flex-col", shake && "vf-shake")}>
      <div className="flex items-center justify-between px-4 pt-3">
        <div>
          <p className="text-xs tracking-widest text-gold uppercase">Round {round}</p>
          <h1 className="font-display text-xl">{stage.name}</h1>
        </div>
        <button type="button" className="min-h-11 px-2 text-sm text-mist" onClick={() => setRetreat(true)}>
          Retreat
        </button>
      </div>

      <div className="relative mx-3 mt-2 h-[48dvh] overflow-hidden rounded-xl bg-[#12100e]">
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_50%_0%,#3a2a18,transparent_58%)]" />
        <div className="absolute top-4 right-6 h-8 w-8 rounded-full bg-[#e8c56b]/25" />
        <div className="absolute inset-x-0 bottom-[30%] h-16 bg-[#1a1612] [clip-path:polygon(0_60%,8%_20%,16%_55%,24%_12%,34%_48%,46%_18%,58%_52%,70%_10%,82%_46%,100%_22%,100%_100%,0_100%)]" />
        <div className="absolute inset-x-0 bottom-[22%] h-1 bg-[#e6d3ae]" />
        <div
          className="absolute inset-x-0 bottom-0 h-[22%] bg-[#2a241c]"
          style={{ backgroundImage: "repeating-linear-gradient(90deg,#2a241c 0 22px,#221c16 22px 24px)" }}
        />
        <p className="absolute top-3 left-3 z-20 text-xs tracking-widest text-gold uppercase">
          {yourTurn ? "Your turn" : "Their turn"}
          {actor ? ` · ${actor.name}` : ""}
        </p>
        {(swing?.kind === "skill" || swing?.kind === "ult") && (
          <p className="vf-rise pointer-events-none absolute inset-x-0 top-8 z-20 text-center font-display text-2xl tracking-widest text-gold">
            {swing.name}
          </p>
        )}
        <p className="absolute inset-x-3 bottom-1 z-20 truncate text-center text-[11px] text-mist">{log[0]}</p>
        {allies.map((unit, index) => (
          <PlatformActor
            key={unit.key}
            unit={unit}
            home={`${4 + index * 11}%`}
            action={actionOf(unit.key)}
            active={unit.key === actorKey && phase === "fight"}
            floats={floats}
          />
        ))}
        {enemies.map((unit, index) => (
          <PlatformActor
            key={unit.key}
            unit={unit}
            home={`${58 + index * 13}%`}
            action={actionOf(unit.key)}
            active={unit.key === actorKey && phase === "fight"}
            pinned={unit.key === pin}
            floats={floats}
            onClick={() => unit.hp > 0 && setPin(unit.key)}
          />
        ))}
      </div>

      <div className="mt-auto space-y-2 border-t border-line p-4">
        {phase === "fight" && (
          <>
            {actorKit ? (
              <>
                <p className="text-sm text-bone">
                  <span className="text-gold">{actorKit.passive.name}.</span> {actorKit.passive.blurb}
                </p>
                <MoveButton
                  disabled={!yourTurn}
                  kicker="Strike"
                  name={actorKit.strike.name}
                  detail={`${actorKit.strike.motion} ${actorKit.strike.blurb}`}
                  onClick={() => perform("strike")}
                />
                <MoveButton
                  disabled={!yourTurn || (actor?.gauge ?? 0) < 50}
                  kicker={`Skill · ${actor?.gauge ?? 0}/50`}
                  name={actorKit.skill.name}
                  detail={`${actorKit.skill.motion} ${actorKit.skill.blurb}`}
                  onClick={() => perform("skill")}
                  gold
                />
                <MoveButton
                  disabled={!yourTurn || (actor?.gauge ?? 0) < 100}
                  kicker={`Ultimate · ${actor?.gauge ?? 0}/100`}
                  name={actorKit.ult.name}
                  detail={`${actorKit.ult.motion} ${actorKit.ult.blurb}`}
                  onClick={() => perform("ult")}
                  gold
                />
              </>
            ) : (
              <>
                <p className="text-sm text-bone">{actor ? `${actor.name}${yourTurn ? " — your turn" : ""}` : "…"}</p>
                <div className="grid grid-cols-2 gap-2">
                  <GhostButton onClick={() => perform("strike")} disabled={!yourTurn}>
                    Strike
                  </GhostButton>
                  <GoldButton onClick={() => perform("skill")} disabled={!yourTurn || (actor?.gauge ?? 0) < 100}>
                    {actor?.skill.name ?? "Skill"} · {actor?.gauge ?? 0}
                  </GoldButton>
                </div>
              </>
            )}
            <button
              type="button"
              onClick={() => setAuto((value) => !value)}
              className={cn("min-h-11 w-full rounded-xl border text-sm", auto ? "border-gold text-gold" : "border-line text-mist")}
            >
              {auto ? "Auto on" : "Auto off"}
            </button>
          </>
        )}
        {phase === "win" && (
          <div className="space-y-2">
            <h2 className="font-display text-2xl text-gold">The rift yields</h2>
            <p className="text-sm text-mist">
              {previewFirst ? "First clear." : "You have walked this rift before."}{" "}
              {previewFirst ? stage.firstShards : stage.repeatShards} shards
              {previewFirst ? ` · ${stage.firstMedals} medals` : ""} · {stage.exp} exp to the party.
            </p>
            {reward && <p className="text-sm text-bone">Claimed. The altar is heavier.</p>}
            <GoldButton onClick={collect} disabled={taken}>
              {taken ? "Claimed" : "Collect"}
            </GoldButton>
            <GhostButton onClick={onExit}>Return</GhostButton>
          </div>
        )}
        {phase === "lose" && (
          <div className="space-y-2">
            <h2 className="font-display text-2xl text-rift">Thrown back</h2>
            <p className="text-sm text-mist">The rift keeps its names. Level the party, or bring a meaner Eclipse.</p>
            <GoldButton onClick={onExit}>Leave</GoldButton>
          </div>
        )}
        {retreat && phase === "fight" && (
          <div className="space-y-2 rounded-xl border border-line bg-panel p-3">
            <p className="text-sm">Leave with nothing?</p>
            <div className="grid grid-cols-2 gap-2">
              <GhostButton onClick={() => setRetreat(false)}>Stay</GhostButton>
              <GoldButton onClick={onExit}>Retreat</GoldButton>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

function MoveButton({
  kicker,
  name,
  detail,
  disabled,
  gold,
  onClick,
}: {
  kicker: string;
  name: string;
  detail: string;
  disabled?: boolean;
  gold?: boolean;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      disabled={disabled}
      onClick={onClick}
      className={cn(
        "w-full rounded-xl border px-3 py-2 text-left disabled:opacity-40",
        gold ? "border-gold bg-gold/10" : "border-line bg-panel",
      )}
    >
      <p className="text-[10px] tracking-widest text-mist uppercase">{kicker}</p>
      <p className={cn("font-display text-base", gold && "text-gold")}>{name}</p>
      <p className="text-xs leading-snug text-mist">{detail}</p>
    </button>
  );
}
