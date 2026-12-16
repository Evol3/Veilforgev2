import { useEffect, useState } from "react";
import { Gem, House, Settings, Sparkles, Swords, Users, Volume2, VolumeX } from "lucide-react";
import { UNITS } from "@/game/data";
import { rankOf } from "@/game/engine";
import { sfx, unlockAudio } from "@/game/sfx";
import { useGame } from "@/game/store";
import type { PullCard, Tab } from "@/game/types";
import { BattleScreen } from "@/components/veil/battle";
import { CastingScreen } from "@/components/veil/casting";
import { ChronicleScreen } from "@/components/veil/chronicle";
import { GhostButton, GoldButton, Portrait, ShardPill, cn } from "@/components/veil/bits";
import { HomeScreen } from "@/components/veil/home";
import { Reveal } from "@/components/veil/reveal";
import { RosterScreen } from "@/components/veil/roster";
import { ShopScreen } from "@/components/veil/shop";
import { SummonScreen } from "@/components/veil/summon";

const NAV: { id: Tab; label: string; icon: typeof House }[] = [
  { id: "home", label: "Altar", icon: House },
  { id: "summon", label: "Summon", icon: Sparkles },
  { id: "roster", label: "Pact", icon: Users },
  { id: "battle", label: "Rifts", icon: Swords },
  { id: "shop", label: "Supply", icon: Gem },
];

export function VeilApp() {
  const [ready, setReady] = useState(false);
  const [holdEntrance, setHoldEntrance] = useState(true);
  const [skipEntrance, setSkipEntrance] = useState(false);
  const [tab, setTab] = useState<Tab>("home");
  const [bannerId, setBannerId] = useState("nyxara");
  const [reveal, setReveal] = useState<PullCard[] | null>(null);
  const [settings, setSettings] = useState(false);
  const [chronicle, setChronicle] = useState(false);
  const [casting, setCasting] = useState(false);

  useEffect(() => {
    void useGame.persist.rehydrate().finally(() => setReady(true));
  }, []);

  useEffect(() => {
    if (!ready) return;
    const timer = window.setTimeout(() => setHoldEntrance(false), 4800);
    return () => window.clearTimeout(timer);
  }, [ready]);

  const seenIntro = useGame((state) => state.seenIntro);
  const pull = useGame((state) => state.pull);
  const sound = useGame((state) => state.sound);
  const setSound = useGame((state) => state.setSound);
  const reset = useGame((state) => state.reset);
  const shards = useGame((state) => state.shards);
  const medals = useGame((state) => state.medals);
  const owned = useGame((state) => state.owned);
  const pity = useGame((state) => state.featuredPity);
  const accountExp = useGame((state) => state.accountExp);
  const party = useGame((state) => state.party);
  const rank = rankOf(accountExp);
  const leader = party[0];

  function tear() {
    unlockAudio();
    const cards = pull("nyxara", 10, { free: true, tutorial: true });
    if (cards) {
      sfx.eclipse(sound);
      setReveal(cards);
    }
  }

  if ((!ready || holdEntrance) && !(skipEntrance && ready)) {
    return <Entrance onEnter={() => setSkipEntrance(true)} waiting={!ready} />;
  }

  return (
    <div className="min-h-dvh bg-ink text-bone lg:grid lg:h-dvh lg:grid-cols-[minmax(0,1fr)_28rem_minmax(0,1fr)] lg:overflow-hidden">
      <aside className="relative hidden overflow-hidden lg:block">
        <img src="/veilforge/altar.jpg" alt="" className="absolute inset-0 h-full w-full object-cover opacity-40" />
        <div className="absolute inset-0 bg-gradient-to-t from-ink via-ink/70 to-ink/30" />
        <div className="relative flex h-dvh flex-col justify-end p-10">
          <p className="font-display text-sm tracking-widest text-gold">THE BINDING RITE</p>
          <h2 className="mt-2 max-w-sm font-display text-4xl leading-tight tracking-wide">Tear a veil. Keep what answers.</h2>
          <p className="mt-3 max-w-sm text-sm leading-relaxed text-mist">
            Festivals, a promised Eclipse, and fighters who do not belong to anyone else's story.
          </p>
        </div>
      </aside>

      <div className="relative mx-auto flex h-dvh w-full max-w-md flex-col overflow-hidden bg-deep lg:mx-0 lg:max-w-none lg:border-x lg:border-line">
        {reveal && <Reveal cards={reveal} onClose={() => setReveal(null)} />}
        {!seenIntro && !reveal && <Intro onTear={tear} />}
        {seenIntro && !reveal && chronicle && (
          <div className="min-h-0 flex-1">
            <ChronicleScreen onBack={() => setChronicle(false)} />
          </div>
        )}
        {seenIntro && !reveal && !chronicle && casting && (
          <div className="min-h-0 flex-1">
            <CastingScreen onBack={() => setCasting(false)} />
          </div>
        )}
        {seenIntro && !reveal && !chronicle && !casting && (
          <>
            <header className="flex items-center justify-between gap-2 border-b border-line bg-deep/95 px-3 py-2">
              <div className="min-w-0">
                <p className="font-display text-sm tracking-widest text-gold">VEILFORGE</p>
                <p className="truncate text-xs text-mist">
                  {rank.title} · Lv {rank.level}
                </p>
              </div>
              <div className="flex items-center gap-2">
                <ShardPill shards={shards} medals={medals} />
                <button
                  type="button"
                  aria-label="Settings"
                  onClick={() => setSettings(true)}
                  className="flex size-11 items-center justify-center rounded-full border border-line bg-panel"
                >
                  <Settings className="size-4" aria-hidden="true" />
                </button>
              </div>
            </header>
            <div className="min-h-0 flex-1 overflow-y-auto">
              {tab === "home" && (
                <HomeScreen onGo={setTab} onChronicle={() => setChronicle(true)} onCasting={() => setCasting(true)} />
              )}
              {tab === "summon" && (
                <SummonScreen
                  bannerId={bannerId}
                  onBanner={setBannerId}
                  onReveal={setReveal}
                  onShop={() => setTab("shop")}
                />
              )}
              {tab === "roster" && (
                <RosterScreen
                  onSeek={(id) => {
                    setBannerId(id);
                    setTab("summon");
                  }}
                />
              )}
              {tab === "battle" && <BattleScreen />}
              {tab === "shop" && <ShopScreen />}
            </div>
            <nav className="nav-safe grid grid-cols-5 border-t border-line bg-deep">
              {NAV.map((item) => {
                const Icon = item.icon;
                const on = tab === item.id;
                return (
                  <button
                    key={item.id}
                    type="button"
                    onClick={() => setTab(item.id)}
                    className={cn("flex min-h-16 flex-col items-center justify-center gap-1 text-xs", on ? "text-gold" : "text-mist")}
                  >
                    <Icon className="size-5" aria-hidden="true" />
                    {item.label}
                  </button>
                );
              })}
            </nav>
          </>
        )}
        {settings && (
          <div className="absolute inset-0 z-50 flex items-end bg-ink/70 p-4">
            <div className="w-full space-y-3 rounded-2xl border border-line bg-panel p-4" role="dialog" aria-modal="true">
              <h2 className="font-display text-xl">Rite settings</h2>
              <button
                type="button"
                onClick={() => setSound(!sound)}
                className="flex min-h-12 w-full items-center justify-between rounded-xl border border-line px-3"
              >
                <span>Sound</span>
                {sound ? <Volume2 className="size-4 text-gold" /> : <VolumeX className="size-4 text-mist" />}
              </button>
              <GhostButton
                onClick={() => {
                  reset();
                  setReveal(null);
                  setSettings(false);
                  setTab("home");
                }}
              >
                Abandon the pact
              </GhostButton>
              <GoldButton onClick={() => setSettings(false)}>Close</GoldButton>
            </div>
          </div>
        )}
      </div>

      <aside className="relative hidden overflow-hidden lg:block">
        <div className="flex h-dvh flex-col justify-between p-10">
          <div>
            <p className="text-xs tracking-widest text-gold uppercase">Collection</p>
            <p className="mt-2 font-display text-5xl">{Object.keys(owned).length}</p>
            <p className="text-sm text-mist">of {UNITS.length} names</p>
            <p className="mt-6 text-sm text-mist">Festival pity {pity}/40</p>
          </div>
          {leader && (
            <div className="overflow-hidden rounded-2xl border border-line">
              <div className="h-64">
                <Portrait id={leader} />
              </div>
              <p className="px-3 py-2 text-sm text-mist">Your lead pact</p>
            </div>
          )}
        </div>
      </aside>
    </div>
  );
}

function Intro({ onTear }: { onTear: () => void }) {
  return (
    <div className="relative flex h-full flex-col">
      <img src="/veilforge/entrance.jpg" alt="" className="absolute inset-0 h-full w-full object-cover" />
      <div className="absolute inset-0 bg-gradient-to-t from-ink via-ink/75 to-ink/25" />
      <div className="relative mt-auto space-y-4 p-6 pb-8">
        <p className="vf-rise font-display text-sm tracking-widest text-gold">A BINDING RITE</p>
        <h1 className="vf-rise font-display text-4xl tracking-wide" style={{ animationDelay: "80ms" }}>
          VEILFORGE
        </h1>
        <p className="vf-rise max-w-sm text-sm leading-relaxed text-bone" style={{ animationDelay: "160ms" }}>
          The veils tore. The worlds on the other side did not die quietly. You are a Binder. The rift answers, if you pay it.
        </p>
        <div className="vf-rise" style={{ animationDelay: "240ms" }}>
          <GoldButton onClick={onTear}>Tear the first veil</GoldButton>
          <p className="mt-2 text-center text-xs text-mist">Free 10-rift. An Eclipse is promised.</p>
        </div>
      </div>
    </div>
  );
}

function Entrance({ onEnter, waiting }: { onEnter: () => void; waiting: boolean }) {
  return (
    <button
      type="button"
      onClick={onEnter}
      className="relative block h-dvh w-full overflow-hidden bg-ink text-left text-bone"
    >
      <img
        src="/veilforge/entrance.jpg"
        alt=""
        className="vf-entrance absolute inset-0 h-full w-full object-cover object-center"
      />
      <div className="absolute inset-0 bg-gradient-to-t from-ink via-ink/35 to-ink/50" />
      <div className="relative flex h-full flex-col justify-end p-6 pb-10">
        <p className="vf-rise font-display text-sm tracking-widest text-gold">THE BINDING RITE</p>
        <h1 className="vf-rise mt-2 font-display text-5xl tracking-wide" style={{ animationDelay: "180ms" }}>
          VEILFORGE
        </h1>
        <p className="vf-rise mt-3 max-w-xs text-sm leading-relaxed text-bone" style={{ animationDelay: "360ms" }}>
          {waiting ? "The rift is opening." : "A moon tore. A throne burned. Tap to enter."}
        </p>
      </div>
    </button>
  );
}
