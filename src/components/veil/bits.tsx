import type { ReactNode } from "react";
import { clsx, type ClassValue } from "clsx";
import { Award, Droplets, Flame, Gem, Leaf, Moon, Star, Zap } from "lucide-react";
import { twMerge } from "tailwind-merge";
import { ELEMENT_LABEL, RARITY_LABEL, getUnit } from "@/game/data";
import type { Element, Rarity } from "@/game/types";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function fmt(n: number): string {
  return n.toLocaleString("en-US");
}

export function frameClass(rarity: Rarity): string {
  if (rarity === "eclipse") return "frame-eclipse";
  if (rarity === "nova") return "frame-nova";
  if (rarity === "blaze") return "frame-blaze";
  return "frame-spark";
}

export function rarityText(rarity: Rarity): string {
  if (rarity === "eclipse") return "text-gold";
  if (rarity === "nova") return "text-nova";
  if (rarity === "blaze") return "text-blaze";
  return "text-spark";
}

const ELEMENT_ICON = {
  flame: Flame,
  tide: Droplets,
  storm: Zap,
  void: Moon,
  bloom: Leaf,
} as const;

const ELEMENT_TEXT: Record<Element, string> = {
  flame: "text-flame",
  tide: "text-tide",
  storm: "text-storm",
  void: "text-void",
  bloom: "text-bloom",
};

export function ElementMark({ element, className }: { element: Element; className?: string }) {
  const Icon = ELEMENT_ICON[element];
  return <Icon className={cn("size-4", ELEMENT_TEXT[element], className)} aria-hidden="true" />;
}

export function Stars({ count, max = 5 }: { count: number; max?: number }) {
  return (
    <span className="inline-flex gap-0.5" aria-label={`${count} of ${max} stars`}>
      {Array.from({ length: max }, (_, index) => (
        <Star
          key={index}
          className={cn("size-3", index < count ? "fill-gold text-gold" : "text-line")}
          aria-hidden="true"
        />
      ))}
    </span>
  );
}

export function Portrait({
  id,
  className,
  dim,
}: {
  id: string;
  className?: string;
  dim?: boolean;
}) {
  const unit = getUnit(id);
  return (
    <img
      src={unit.art}
      alt=""
      draggable={false}
      className={cn("h-full w-full object-cover object-top", dim && "saturate-50 brightness-75", className)}
    />
  );
}

export function ShardPill({ shards, medals }: { shards: number; medals: number }) {
  return (
    <div className="flex items-center gap-2">
      <span className="inline-flex min-h-8 items-center gap-1 rounded-full border border-line bg-panel px-2.5 text-sm text-gold">
        <Gem className="size-3.5" aria-hidden="true" />
        {fmt(shards)}
      </span>
      <span className="inline-flex min-h-8 items-center gap-1 rounded-full border border-line bg-panel px-2.5 text-sm text-bone">
        <Award className="size-3.5 text-gold" aria-hidden="true" />
        {fmt(medals)}
      </span>
    </div>
  );
}

export function GoldButton({
  children,
  onClick,
  disabled,
  type = "button",
}: {
  children: ReactNode;
  onClick?: () => void;
  disabled?: boolean;
  type?: "button" | "submit";
}) {
  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled}
      className="flex min-h-12 w-full items-center justify-center gap-2 rounded-xl bg-gold px-4 text-center font-display text-ink transition-transform duration-150 ease-out active:scale-[0.96] disabled:opacity-40"
    >
      {children}
    </button>
  );
}

export function GhostButton({
  children,
  onClick,
  disabled,
}: {
  children: ReactNode;
  onClick?: () => void;
  disabled?: boolean;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      className="flex min-h-12 w-full items-center justify-center gap-2 rounded-xl border border-line bg-panel px-4 text-center font-display text-bone transition-transform duration-150 ease-out active:scale-[0.96] disabled:opacity-40"
    >
      {children}
    </button>
  );
}

export function RarityTag({ rarity }: { rarity: Rarity }) {
  return (
    <span className={cn("font-display text-xs tracking-widest uppercase", rarityText(rarity))}>
      {RARITY_LABEL[rarity]}
    </span>
  );
}

export function ElementTag({ element }: { element: Element }) {
  return (
    <span className="inline-flex items-center gap-1 text-xs text-mist">
      <ElementMark element={element} />
      {ELEMENT_LABEL[element]}
    </span>
  );
}
