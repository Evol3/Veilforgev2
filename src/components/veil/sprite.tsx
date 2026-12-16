import { useEffect, useState } from "react";
import type { Element } from "@/game/types";
import { Portrait, cn } from "@/components/veil/bits";

export type SpritePose = "idle" | "attack" | "ult";
export type FxId = Element | "impact";

type SheetSet = Partial<Record<SpritePose, string>>;

/** Sheets that passed visual QC. Missing keys fall back to the portrait. */
export const UNIT_SHEETS: Record<string, SheetSet> = {
  nyxara: {
    idle: "/veilforge/sprites/nyxara/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/nyxara/attack/sheet-transparent.png",
  },
  kael: {
    idle: "/veilforge/sprites/kael/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/kael/attack/sheet-transparent.png",
  },
  pell: { idle: "/veilforge/sprites/pell/idle/sheet-transparent.png" },
  aoi: { idle: "/veilforge/sprites/aoi/idle/sheet-transparent.png" },
  brine: { idle: "/veilforge/sprites/brine/idle/sheet-transparent.png" },
  lunette: { idle: "/veilforge/sprites/lunette/idle/sheet-transparent.png" },
  seraphine: {
    idle: "/veilforge/sprites/seraphine/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/seraphine/attack/sheet-transparent.png",
  },
  vorr: {
    idle: "/veilforge/sprites/vorr/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/vorr/attack/sheet-transparent.png",
  },
  mira: {
    idle: "/veilforge/sprites/mira/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/mira/attack/sheet-transparent.png",
  },
  ylva: {
    idle: "/veilforge/sprites/ylva/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/ylva/attack/sheet-transparent.png",
  },
  ivyne: {
    idle: "/veilforge/sprites/ivyne/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/ivyne/attack/sheet-transparent.png",
  },
  puck: {
    idle: "/veilforge/sprites/puck/idle/sheet-transparent.png",
    attack: "/veilforge/sprites/puck/attack/sheet-transparent.png",
  },
};

export const FX_SHEETS: Partial<Record<FxId, string>> = {
  void: "/veilforge/sprites/fx/void/sheet-transparent.png",
  flame: "/veilforge/sprites/fx/flame/sheet-transparent.png",
  tide: "/veilforge/sprites/fx/tide/sheet-transparent.png",
  storm: "/veilforge/sprites/fx/storm/sheet-transparent.png",
  bloom: "/veilforge/sprites/fx/bloom/sheet-transparent.png",
  impact: "/veilforge/sprites/fx/impact/sheet-transparent.png",
};

const COLS = 2;
const ROWS = 2;
const FRAMES = COLS * ROWS;

function useReducedMotion() {
  const [reduced, setReduced] = useState(false);
  useEffect(() => {
    const media = window.matchMedia("(prefers-reduced-motion: reduce)");
    const apply = () => setReduced(media.matches);
    apply();
    media.addEventListener("change", apply);
    return () => media.removeEventListener("change", apply);
  }, []);
  return reduced;
}

export function SheetPlayer({
  src,
  pose = "idle",
  className,
}: {
  src: string;
  pose?: SpritePose;
  className?: string;
}) {
  const reduced = useReducedMotion();
  const [frame, setFrame] = useState(0);

  useEffect(() => {
    setFrame(0);
    if (reduced) return;
    const ms = pose === "ult" ? 160 : pose === "attack" ? 90 : 180;
    const timer = window.setInterval(() => {
      setFrame((current) => {
        if (pose === "idle") return (current + 1) % FRAMES;
        return Math.min(FRAMES - 1, current + 1);
      });
    }, ms);
    return () => window.clearInterval(timer);
  }, [pose, reduced, src]);

  const col = frame % COLS;
  const row = Math.floor(frame / COLS);
  return (
    <div
      role="img"
      aria-hidden="true"
      className={cn("h-full w-full", className)}
      style={{
        backgroundImage: `url(${src})`,
        backgroundRepeat: "no-repeat",
        backgroundSize: `${COLS * 100}% ${ROWS * 100}%`,
        backgroundPosition: `${(col / (COLS - 1)) * 100}% ${(row / (ROWS - 1)) * 100}%`,
      }}
    />
  );
}

export function BattleFigure({
  unitId,
  pose,
  dim,
  fx,
  lunge,
}: {
  unitId: string;
  pose: SpritePose;
  dim?: boolean;
  fx?: FxId | null;
  lunge?: "up" | "down" | null;
}) {
  const sheets = UNIT_SHEETS[unitId];
  const attackSrc = sheets?.attack;
  const ultSrc = sheets?.ult;
  const src =
    pose === "ult" ? (ultSrc ?? attackSrc ?? sheets?.idle) : pose === "attack" ? (attackSrc ?? sheets?.idle) : sheets?.idle;
  const playing: SpritePose =
    pose === "ult" && (ultSrc || attackSrc) ? (ultSrc ? "ult" : "attack") : pose === "attack" && attackSrc ? "attack" : "idle";
  const fxSrc = fx ? FX_SHEETS[fx] : undefined;
  const motion =
    lunge === "up" && pose === "ult"
      ? "vf-ult-up"
      : lunge === "down" && pose === "ult"
        ? "vf-ult-down"
        : lunge === "up"
          ? "vf-dash-up"
          : lunge === "down"
            ? "vf-dash-down"
            : "vf-breathe";
  return (
    <div className={cn("relative h-full w-full", motion, dim && "saturate-50 brightness-75", pose === "ult" && "drop-shadow-[0_0_12px_rgba(201,162,75,0.85)]")}>
      {src ? (
        <SheetPlayer src={src} pose={playing} />
      ) : (
        <Portrait id={unitId} className="object-contain object-bottom" />
      )}
      {fxSrc && (
        <div className={cn("pointer-events-none absolute z-10 mix-blend-screen", pose === "ult" ? "-inset-6" : "inset-0")}>
          <SheetPlayer key={`${fxSrc}-${pose}`} src={fxSrc} pose="attack" />
        </div>
      )}
    </div>
  );
}
