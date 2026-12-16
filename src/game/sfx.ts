let ctx: AudioContext | null = null;

function audio(): AudioContext | null {
  if (typeof window === "undefined") return null;
  if (!ctx) ctx = new AudioContext();
  if (ctx.state === "suspended") void ctx.resume();
  return ctx;
}

export function unlockAudio() {
  audio();
}

function tone(freq: number, dur: number, type: OscillatorType, gain: number, delay = 0) {
  const context = audio();
  if (!context) return;
  const osc = context.createOscillator();
  const amp = context.createGain();
  osc.type = type;
  osc.frequency.value = freq;
  amp.gain.value = 0.0001;
  osc.connect(amp);
  amp.connect(context.destination);
  const start = context.currentTime + delay;
  amp.gain.exponentialRampToValueAtTime(Math.max(gain, 0.0002), start + 0.02);
  amp.gain.exponentialRampToValueAtTime(0.0001, start + dur);
  osc.start(start);
  osc.stop(start + dur + 0.03);
}

export const sfx = {
  tick(on: boolean) {
    if (on) tone(540, 0.07, "triangle", 0.04);
  },
  nova(on: boolean) {
    if (!on) return;
    tone(523, 0.16, "triangle", 0.05);
    tone(659, 0.2, "sine", 0.045, 0.06);
    tone(784, 0.26, "sine", 0.04, 0.12);
  },
  eclipse(on: boolean) {
    if (!on) return;
    tone(196, 0.38, "sawtooth", 0.03);
    tone(392, 0.42, "triangle", 0.05, 0.05);
    tone(784, 0.48, "sine", 0.045, 0.12);
    tone(1175, 0.5, "sine", 0.035, 0.2);
  },
  hit(on: boolean) {
    if (on) tone(160, 0.06, "square", 0.025);
  },
  win(on: boolean) {
    if (!on) return;
    [523, 659, 784, 1046].forEach((freq, index) => tone(freq, 0.18, "triangle", 0.045, index * 0.08));
  },
  fail(on: boolean) {
    if (!on) return;
    tone(220, 0.18, "sine", 0.04);
    tone(140, 0.28, "sine", 0.035, 0.1);
  },
};
