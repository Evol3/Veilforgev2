import { useState } from "react";
import { STORY, type StoryChapter } from "@/game/story";

export function ChronicleScreen({ onBack }: { onBack: () => void }) {
  const [open, setOpen] = useState<StoryChapter | null>(null);
  if (open) return <ChapterView chapter={open} onBack={() => setOpen(null)} />;
  return (
    <div className="h-full min-h-0 overflow-y-auto bg-ink text-bone">
      <div className="space-y-3 p-4">
        <button
          type="button"
          onClick={onBack}
          className="min-h-11 rounded-xl border border-line bg-panel px-4 font-display text-sm text-bone"
        >
          Altar
        </button>
        <div>
          <p className="text-xs tracking-widest text-gold uppercase">Vesper</p>
          <h1 className="font-display text-2xl tracking-wide">One side of the war</h1>
          <p className="mt-1 text-sm leading-relaxed text-mist">
            Soren Hale tells it. Caldera is the other continent. Nyxara walks the first three chapters, then the company gets bigger.
          </p>
        </div>
        {STORY.map((chapter) => (
          <button
            key={chapter.id}
            type="button"
            onClick={() => setOpen(chapter)}
            className="w-full rounded-xl border border-line bg-panel p-4 text-left"
          >
            <p className="text-xs tracking-widest text-gold uppercase">
              Chapter {chapter.number} · {chapter.region}
            </p>
            <h2 className="font-display text-xl text-bone">{chapter.title}</h2>
            <p className="mt-1 text-sm text-mist">{chapter.summary}</p>
            {chapter.joins.length > 0 && (
              <p className="mt-2 text-xs text-bone">Joins: {chapter.joins.join(", ")}</p>
            )}
            <p className="mt-1 text-xs text-mist">{chapter.levels.length} levels</p>
          </button>
        ))}
      </div>
    </div>
  );
}

function ChapterView({ chapter, onBack }: { chapter: StoryChapter; onBack: () => void }) {
  return (
    <div className="h-full min-h-0 overflow-y-auto bg-ink text-bone">
      <div className="space-y-3 p-4">
        <button
          type="button"
          onClick={onBack}
          className="min-h-11 rounded-xl border border-line bg-panel px-4 font-display text-sm text-bone"
        >
          All chapters
        </button>
        <div>
          <p className="text-xs tracking-widest text-gold uppercase">
            Chapter {chapter.number} · {chapter.region}
          </p>
          <h1 className="font-display text-2xl tracking-wide">{chapter.title}</h1>
          <p className="mt-1 text-sm text-mist">{chapter.summary}</p>
        </div>
        {chapter.levels.map((level, index) => (
          <article key={level.id} className="space-y-2 rounded-xl border border-line bg-panel p-4">
            <p className="text-xs tracking-widest text-gold uppercase">
              {chapter.number}-{index + 1}
            </p>
            <h2 className="font-display text-lg text-bone">{level.title}</h2>
            <p className="text-sm leading-relaxed text-mist">{level.body}</p>
          </article>
        ))}
      </div>
    </div>
  );
}
