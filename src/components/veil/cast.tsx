import type { Combatant } from "@/game/engine";
import { cn } from "@/components/veil/bits";

type Cut = "long" | "short" | "tie" | "horn" | "hood" | "bun";
type Weapon = "crescent" | "dragon" | "needle" | "chain" | "rapier" | "spear" | "bow" | "hook" | "staff" | "blade" | "rifle";

type Look = {
  skin: string;
  hair: string;
  hair2: string;
  coat: string;
  coat2: string;
  trim: string;
  cloth: string;
  boot: string;
  metal: string;
  cut: Cut;
  weapon: Weapon;
  broad?: boolean;
  small?: boolean;
};

const LOOK: Record<string, Look> = {
  nyxara: {
    skin: "#f3d2c2",
    hair: "#e7ebf2",
    hair2: "#9aa3b8",
    coat: "#1a1224",
    coat2: "#0d0a14",
    trim: "#c4b2f0",
    cloth: "#241833",
    boot: "#100c16",
    metal: "#d7d2ea",
    cut: "long",
    weapon: "crescent",
  },
  kael: {
    skin: "#e7b89a",
    hair: "#2a160f",
    hair2: "#5c2a18",
    coat: "#7a2a16",
    coat2: "#3d120c",
    trim: "#f0a15a",
    cloth: "#2a140e",
    boot: "#1a0c0a",
    metal: "#ffb15a",
    cut: "short",
    weapon: "dragon",
    broad: true,
  },
  seraphine: {
    skin: "#f0d0c4",
    hair: "#1c1418",
    hair2: "#4a3038",
    coat: "#243028",
    coat2: "#121a16",
    trim: "#8fd0a0",
    cloth: "#1a2420",
    boot: "#101614",
    metal: "#dfe8e2",
    cut: "bun",
    weapon: "needle",
  },
  vorr: {
    skin: "#c4b39a",
    hair: "#6a624f",
    hair2: "#3a3428",
    coat: "#3a4048",
    coat2: "#1c2228",
    trim: "#e2c56a",
    cloth: "#2a241c",
    boot: "#14120e",
    metal: "#c8ccd2",
    cut: "horn",
    weapon: "chain",
    broad: true,
  },
  mira: {
    skin: "#f0cbb8",
    hair: "#14283a",
    hair2: "#3a6a88",
    coat: "#163044",
    coat2: "#0c1c2a",
    trim: "#7ec8e8",
    cloth: "#10202c",
    boot: "#0c141c",
    metal: "#d5eef8",
    cut: "tie",
    weapon: "rapier",
  },
  pell: { skin: "#efcbb6", hair: "#6a3a22", hair2: "#3a2014", coat: "#4a4034", coat2: "#2a241c", trim: "#e0c48a", cloth: "#3a3024", boot: "#1c1610", metal: "#d8d0c4", cut: "hood", weapon: "spear" },
  aoi: { skin: "#f2d0c0", hair: "#c43a48", hair2: "#7a2030", coat: "#f2efe6", coat2: "#c8c0b4", trim: "#e23d4a", cloth: "#2a2428", boot: "#1a1418", metal: "#ece8e0", cut: "tie", weapon: "blade", small: true },
  lunette: { skin: "#f3d4c4", hair: "#f0d8a8", hair2: "#c4a06a", coat: "#f4efe4", coat2: "#d8c8b0", trim: "#e7b4c8", cloth: "#3a3034", boot: "#2a2224", metal: "#f0e6dc", cut: "hood", weapon: "blade" },
  rook: { skin: "#e0b89a", hair: "#2a241c", hair2: "#12100c", coat: "#3a4044", coat2: "#1c2226", trim: "#d6b15a", cloth: "#242018", boot: "#141210", metal: "#b8c0c4", cut: "short", weapon: "rifle" },
  jin: { skin: "#e8c0a4", hair: "#1a120e", hair2: "#4a2a1c", coat: "#5a2418", coat2: "#2a100c", trim: "#e07a3d", cloth: "#1c1210", boot: "#140c0a", metal: "#e8e0d4", cut: "short", weapon: "blade" },
  halden: { skin: "#d8b090", hair: "#6a6458", hair2: "#3a342c", coat: "#5a5848", coat2: "#2e2c24", trim: "#6dbf7a", cloth: "#2a2820", boot: "#161410", metal: "#c8c4b4", cut: "short", weapon: "staff", broad: true },
  brine: { skin: "#e4c0a8", hair: "#1a3040", hair2: "#0c1c28", coat: "#1a3c48", coat2: "#0c2028", trim: "#3aa0d8", cloth: "#102028", boot: "#0c1418", metal: "#c8d4d8", cut: "short", weapon: "hook", broad: true },
  ylva: { skin: "#f0d8cc", hair: "#e8eef4", hair2: "#a8b8c8", coat: "#d8e4ee", coat2: "#8aa0b4", trim: "#e8f4ff", cloth: "#24303a", boot: "#1c242c", metal: "#eef4f8", cut: "horn", weapon: "spear" },
  ivyne: { skin: "#efd0be", hair: "#2a4a30", hair2: "#143020", coat: "#2a4030", coat2: "#142018", trim: "#6dbf7a", cloth: "#1c281c", boot: "#101810", metal: "#d8e4d0", cut: "tie", weapon: "bow" },
  puck: { skin: "#f0c8b0", hair: "#c47a3a", hair2: "#7a4018", coat: "#c45a28", coat2: "#6a2e14", trim: "#f0c56a", cloth: "#3a2418", boot: "#24140e", metal: "#d8d0c4", cut: "short", weapon: "hook", small: true },
  sable: { skin: "#e8d0c4", hair: "#1a1420", hair2: "#3a3048", coat: "#16121c", coat2: "#0c0a10", trim: "#b9a6e8", cloth: "#201828", boot: "#0c0a10", metal: "#d0c8e0", cut: "long", weapon: "needle" },
  dren: { skin: "#d8c8bc", hair: "#2a2824", hair2: "#141210", coat: "#3a3438", coat2: "#1c181c", trim: "#c8b8c0", cloth: "#2a2428", boot: "#141214", metal: "#b8b0b4", cut: "short", weapon: "needle", broad: true },
  toma: { skin: "#efcbb4", hair: "#4a3020", hair2: "#2a1c12", coat: "#4a3828", coat2: "#2a2018", trim: "#e0c48a", cloth: "#2a221c", boot: "#1a1410", metal: "#e8dcc4", cut: "bun", weapon: "staff" },
  wynn: { skin: "#f2d4c4", hair: "#6a4830", hair2: "#3a2818", coat: "#5a4030", coat2: "#2e2018", trim: "#f0c56a", cloth: "#2a2018", boot: "#1c1410", metal: "#f0d090", cut: "hood", weapon: "staff" },
};

const FALLBACK: Look = {
  skin: "#efcbb6",
  hair: "#2a241c",
  hair2: "#14110e",
  coat: "#2c3344",
  coat2: "#171b26",
  trim: "#e8c56b",
  cloth: "#1a1e28",
  boot: "#101218",
  metal: "#d8d4cc",
  cut: "short",
  weapon: "blade",
};

export function FighterModel({
  id,
  action,
  flip,
}: {
  id: string;
  action: "idle" | "strike" | "skill" | "ult";
  flip?: boolean;
}) {
  const look = LOOK[id] ?? FALLBACK;
  const scale = look.small ? 0.86 : look.broad ? 1.06 : 1;
  return (
    <svg
      viewBox="0 0 160 200"
      className={cn("h-full w-full overflow-visible", flip && "-scale-x-100", `cast-${action}`)}
      aria-hidden="true"
    >
      <g transform={`translate(80 188) scale(${scale} ${look.broad ? 1.02 : 1}) translate(-80 -188)`}>
        <HairBack look={look} />
        <g className="cast-body" stroke="#140e12" strokeWidth="2" strokeLinejoin="round">
          <path d="M62 138 L56 172 L78 172 L80 138 Z" fill={look.cloth} />
          <path d="M86 140 L92 174 L112 174 L102 140 Z" fill={look.coat2} />
          <path d="M52 168 L82 168 L84 186 L50 186 Z" fill={look.boot} />
          <path d="M88 170 L116 170 L118 188 L86 188 Z" fill="#0e0c10" />
          <path d="M58 92 L108 96 L102 146 L56 142 Z" fill={look.coat} />
          <path d="M86 98 L106 100 L102 142 L88 140 Z" fill={look.coat2} />
          <path d="M60 128 H100" stroke={look.trim} strokeWidth="3" />
          <path d="M74 92 L78 78 H96 L98 94 Z" fill={look.skin} />
          <ellipse cx="88" cy="58" rx="20" ry="22" fill={look.skin} />
          <HairFront look={look} />
          <path d="M98 54 h7" stroke="#1a120e" strokeWidth="2.4" />
          <circle cx="106" cy="56" r="2.2" fill="#1a120e" />
          <g className="cast-arm">
            <path d="M98 100 L122 128" stroke={look.coat2} strokeWidth="11" strokeLinecap="round" />
            <path d="M98 100 L122 128" stroke={look.coat} strokeWidth="7" strokeLinecap="round" />
            <circle cx="122" cy="128" r="5" fill={look.skin} stroke="#140e12" />
            <Weapon look={look} />
          </g>
        </g>
      </g>
    </svg>
  );
}

function HairBack({ look }: { look: Look }) {
  if (look.cut === "long") {
    return <path d="M70 48 C48 70 46 120 62 150 C78 140 72 90 84 70 Z" fill={look.hair} stroke="#140e12" strokeWidth="2" />;
  }
  if (look.cut === "tie") {
    return <path d="M96 40 C120 48 124 90 112 140 C100 132 108 80 96 64 Z" fill={look.hair} stroke="#140e12" strokeWidth="2" />;
  }
  if (look.cut === "hood") {
    return <path d="M64 70 C70 28 120 24 122 68 C110 60 78 62 64 70 Z" fill={look.coat2} stroke="#140e12" strokeWidth="2" />;
  }
  return null;
}

function HairFront({ look }: { look: Look }) {
  if (look.cut === "horn") {
    return (
      <g strokeLinecap="round">
        <path d="M74 40 C78 16 90 18 88 40" stroke={look.trim} strokeWidth="5" fill="none" />
        <path d="M90 36 C98 12 112 16 106 40" stroke={look.hair} strokeWidth="5" fill="none" />
        <path d="M70 44 H108 L102 56 H76 Z" fill={look.hair} />
      </g>
    );
  }
  if (look.cut === "bun") {
    return (
      <g>
        <circle cx="74" cy="36" r="9" fill={look.hair} />
        <path d="M68 42 H110 L104 56 H78 Z" fill={look.hair} />
      </g>
    );
  }
  if (look.cut === "short") {
    return <path d="M68 42 H112 L106 54 H74 Z" fill={look.hair} />;
  }
  if (look.cut === "tie") {
    return <path d="M70 42 H106 L100 54 H76 Z" fill={look.hair2} />;
  }
  if (look.cut === "hood") {
    return <path d="M70 46 H108 L102 58 H76 Z" fill={look.hair} />;
  }
  return <path d="M66 38 H112 L104 54 H74 Z" fill={look.hair} />;
}

function Weapon({ look }: { look: Look }) {
  const ink = "#140e12";
  if (look.weapon === "crescent") {
    return (
      <g>
        <path d="M122 128 L138 78" stroke={look.metal} strokeWidth="3" />
        <path d="M138 78 C168 84 166 124 140 128 C150 112 150 96 138 86 Z" fill={look.trim} stroke={ink} strokeWidth="2" />
      </g>
    );
  }
  if (look.weapon === "dragon") {
    return (
      <g>
        <path d="M100 96 C126 88 146 108 140 132 C124 126 116 112 108 108 Z" fill={look.metal} stroke={ink} strokeWidth="2" />
        <path d="M136 118 L152 126 L140 132 Z" fill={look.trim} stroke={ink} />
      </g>
    );
  }
  if (look.weapon === "needle") {
    return <path d="M122 128 L158 70" stroke={look.metal} strokeWidth="2.5" />;
  }
  if (look.weapon === "chain") {
    return (
      <g fill="none" stroke={look.metal} strokeWidth="3">
        <ellipse cx="128" cy="142" rx="7" ry="5" />
        <ellipse cx="122" cy="156" rx="7" ry="5" />
        <ellipse cx="130" cy="170" rx="7" ry="5" />
      </g>
    );
  }
  if (look.weapon === "rapier") {
    return (
      <g>
        <path d="M122 128 L164 86" stroke={look.metal} strokeWidth="2.5" />
        <path d="M124 124 L136 132 L128 136 Z" fill={look.trim} stroke={ink} />
      </g>
    );
  }
  if (look.weapon === "spear") {
    return (
      <g>
        <path d="M122 132 L154 64" stroke="#6a5438" strokeWidth="3.5" />
        <path d="M154 64 L166 78 L150 76 Z" fill={look.metal} stroke={ink} />
      </g>
    );
  }
  if (look.weapon === "bow") {
    return (
      <g fill="none" stroke={look.trim} strokeWidth="3">
        <path d="M112 96 C146 112 146 148 116 160" />
        <path d="M114 100 L118 156" stroke={look.metal} strokeWidth="1.5" />
      </g>
    );
  }
  if (look.weapon === "hook") {
    return <path d="M122 128 C146 120 150 150 132 154" fill="none" stroke={look.metal} strokeWidth="4" strokeLinecap="round" />;
  }
  if (look.weapon === "staff") {
    return (
      <g>
        <path d="M126 136 L146 62" stroke="#6a5438" strokeWidth="4" />
        <circle cx="148" cy="56" r="7" fill={look.trim} stroke={ink} />
      </g>
    );
  }
  if (look.weapon === "rifle") {
    return <path d="M116 126 H158 V132 H140 V138 H122 Z" fill={look.metal} stroke={ink} />;
  }
  return <path d="M122 128 L156 108" stroke={look.metal} strokeWidth="4" strokeLinecap="round" />;
}

export function PlatformActor({
  unit,
  action,
  active,
  pinned,
  floats,
  home,
  onClick,
}: {
  unit: Combatant;
  action: "idle" | "strike" | "skill" | "ult";
  active: boolean;
  pinned?: boolean;
  floats: { id: number; key: string; text: string; crit: boolean }[];
  home: string;
  onClick?: () => void;
}) {
  const dead = unit.hp <= 0;
  const pct = Math.max(0, Math.round((unit.hp / unit.maxHp) * 100));
  const moving = action !== "idle";
  const rush =
    unit.side === "ally"
      ? action === "skill"
        ? "30vw"
        : action === "ult"
          ? "24vw"
          : action === "strike"
            ? "16vw"
            : "0px"
      : action === "skill"
        ? "-30vw"
        : action === "ult"
          ? "-24vw"
          : action === "strike"
            ? "-16vw"
            : "0px";
  const hop = action === "ult" ? "-28px" : action === "skill" ? "-10px" : "0px";
  const Tag = onClick ? "button" : "div";
  return (
    <Tag
      type={onClick ? "button" : undefined}
      onClick={onClick}
      className={cn("absolute bottom-[22%] z-10 flex w-[18%] flex-col items-center", dead && "opacity-30", moving && "z-30")}
      style={{ left: home, ["--rush" as string]: rush, ["--hop" as string]: hop }}
    >
      <div className={cn("w-full", moving && "cast-rush")}>
        <div className="mb-0.5 h-1.5 w-full overflow-hidden rounded-full bg-ink/80">
          <div className={cn("h-full", unit.side === "ally" ? "bg-gold" : "bg-rift")} style={{ width: `${pct}%` }} />
        </div>
        {active && <p className="text-center text-[10px] tracking-widest text-gold uppercase">Turn</p>}
        <div className={cn("relative h-36 w-full", pinned && "drop-shadow-[0_0_8px_rgba(62,198,194,0.8)]")}>
          <FighterModel id={unit.unitId} action={action} flip={unit.side === "enemy"} />
          {floats
            .filter((item) => item.key === unit.key)
            .map((item) => (
              <span
                key={item.id}
                className={cn(
                  "dmg-pop pointer-events-none absolute top-0 left-1/2 z-10 font-display text-sm",
                  item.crit ? "text-gold" : "text-bone",
                )}
              >
                {item.crit ? "CRIT " : ""}
                {item.text}
              </span>
            ))}
        </div>
        <span className={cn("mt-0.5 h-2 w-8 rounded-full", active ? "bg-gold" : "bg-black/50")} />
        <p className="max-w-full truncate text-[10px] text-bone">{unit.name.split(" ")[0]}</p>
        {(unit.heat > 0 || unit.brace > 0 || unit.marked) && (
          <p className="text-[10px] text-mist">
            {unit.heat > 0 ? `Heat ${unit.heat}` : ""}
            {unit.brace > 0 ? ` Brace ${unit.brace}` : ""}
            {unit.marked ? " Marked" : ""}
          </p>
        )}
      </div>
    </Tag>
  );
}
