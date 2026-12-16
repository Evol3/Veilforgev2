import { useMemo, useState } from "react";
import { CASTING, type CastingFighter, type CastingSide } from "@/game/casting";
import { CHAPTER_USE, foeById } from "@/game/casting/foes";

const KEY = "veilforge-shortlist";

function load(): string[] {
  try {
    const raw = localStorage.getItem(KEY);
    const parsed = raw ? (JSON.parse(raw) as string[]) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function CastingScreen({ onBack }: { onBack: () => void }) {
  const [side, setSide] = useState<CastingSide | "all">("all");
  const [view, setView] = useState<"names" | "chapters">("names");
  const [picked, setPicked] = useState<string[]>(() => load());
  const [open, setOpen] = useState<CastingFighter | null>(null);
  const list = useMemo(
    () => CASTING.filter((fighter) => side === "all" || fighter.side === side),
    [side],
  );

  function toggle(id: string) {
    setPicked((current) => {
      const next = current.includes(id) ? current.filter((item) => item !== id) : [...current, id];
      localStorage.setItem(KEY, JSON.stringify(next));
      return next;
    });
  }

  if (open) {
    return (
      <div className="h-full min-h-0 overflow-y-auto bg-ink text-bone">
        <div className="space-y-3 p-4">
          <button type="button" onClick={() => setOpen(null)} className="min-h-11 text-sm text-gold">
            All names
          </button>
          <p className="text-xs tracking-widest text-gold uppercase">
            {open.side} · {open.element} · {open.sex}
          </p>
          <h1 className="font-display text-3xl">{open.name}</h1>
          <p className="text-sm text-mist">{open.title}</p>
          <p className="text-sm text-bone">{open.weapon}</p>
          <Kit k="Stance" v={open.stance} />
          <Kit k="Combo" v={open.combo} />
          <Kit k="Hurt" v={open.hurt} />
          <Kit k="Status" v={open.status} />
          <Kit k="Slice" v={open.slice} />
          <Kit k="Ult" v={open.ult} />
          <p className="text-sm leading-relaxed text-mist">{open.note}</p>
          <button
            type="button"
            onClick={() => toggle(open.id)}
            className="min-h-12 w-full rounded-xl bg-gold font-display text-ink"
          >
            {picked.includes(open.id) ? "Chosen" : "Choose"}
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="h-full min-h-0 overflow-y-auto bg-ink text-bone">
      <div className="space-y-3 p-4">
        <button type="button" onClick={onBack} className="min-h-11 text-sm text-gold">
          Altar
        </button>
        <div>
          <p className="text-xs tracking-widest text-gold uppercase">{picked.length} chosen</p>
          <h1 className="font-display text-3xl">The hundred</h1>
          <p className="text-sm text-mist">
            {CASTING.length} names to keep. Grunts, elites, and bosses sit under Chapters.
          </p>
        </div>
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => setView("names")}
            className={`min-h-11 rounded-full border px-3 text-sm ${view === "names" ? "border-gold text-gold" : "border-line text-mist"}`}
          >
            Names
          </button>
          <button
            type="button"
            onClick={() => setView("chapters")}
            className={`min-h-11 rounded-full border px-3 text-sm ${view === "chapters" ? "border-gold text-gold" : "border-line text-mist"}`}
          >
            Chapters
          </button>
        </div>
        {view === "chapters" ? (
          <ChapterList />
        ) : (
          <>
        <div className="flex gap-2">
          {(["all", "vesper", "caldera", "stray"] as const).map((item) => (
            <button
              key={item}
              type="button"
              onClick={() => setSide(item)}
              className={`min-h-11 rounded-full border px-3 text-sm ${side === item ? "border-gold text-gold" : "border-line text-mist"}`}
            >
              {item}
            </button>
          ))}
        </div>
        {list.map((fighter) => (
          <button
            key={fighter.id}
            type="button"
            onClick={() => setOpen(fighter)}
            className="flex w-full items-center justify-between border-t border-line py-3 text-left"
          >
            <span>
              <span className="block font-display text-lg">{fighter.name}</span>
              <span className="block text-xs text-mist">
                {fighter.title} · {fighter.side}
              </span>
            </span>
            <span className="text-xs text-gold">{picked.includes(fighter.id) ? "Chosen" : fighter.element}</span>
          </button>
        ))}
          </>
        )}
      </div>
    </div>
  );
}

function ChapterList() {
  const [open, setOpen] = useState<number | null>(1);
  return (
    <div className="space-y-3">
      {CHAPTER_USE.map((chapter) => {
        const boss = CASTING.find((fighter) => fighter.id === chapter.bossId);
        const bossFoe = foeById(chapter.bossId);
        const shown = open === chapter.chapter;
        return (
          <div key={chapter.chapter} className="border-t border-line pt-3">
            <button type="button" onClick={() => setOpen(shown ? null : chapter.chapter)} className="w-full text-left">
              <p className="text-xs tracking-widest text-gold uppercase">Chapter {chapter.chapter}</p>
              <h2 className="font-display text-lg">{chapter.title}</h2>
              <p className="text-xs text-mist">Boss · {boss?.name ?? bossFoe?.name}</p>
            </button>
            {shown && (
              <div className="mt-2 space-y-2">
                <FoeLine label="Grunts" ids={chapter.gruntIds} />
                <FoeLine label="Elites" ids={chapter.eliteIds} />
                <p className="text-sm leading-relaxed text-bone">
                  <span className="text-gold">Boss. </span>
                  {boss ? boss.ult : bossFoe?.kit}
                </p>
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}

function FoeLine({ label, ids }: { label: string; ids: string[] }) {
  return (
    <p className="text-sm leading-relaxed">
      <span className="text-gold">{label}. </span>
      <span className="text-mist">
        {ids
          .map((id) => foeById(id))
          .filter((foe) => foe)
          .map((foe) => `${foe!.name}: ${foe!.kit}`)
          .join(" ")}
      </span>
    </p>
  );
}

function Kit({ k, v }: { k: string; v: string }) {
  return (
    <p className="text-sm leading-relaxed">
      <span className="text-gold">{k}. </span>
      <span className="text-bone">{v}</span>
    </p>
  );
}
