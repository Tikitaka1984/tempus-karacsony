// Karácsonyi háttérzene zenedoboz-hangzással, Web Audio API-val: nincs hangfájl, nincs külső forrás, offline is szól.
// Dallamok (közkincs): „Csendes éj” (Franz Xaver Gruber, 1818) és a „Jingle Bells” refrénje (James Lord Pierpont, 1857).
// A böngészők csak felhasználói kattintás után engedik a hangot, ezért a zene mindig gombnyomásra indul.

type Note = [string | null, number]; // [hangnév vagy szünet, hossz nyolcadban]

const SILENT_NIGHT: Note[] = [
  ['G4', 3], ['A4', 1], ['G4', 2], ['E4', 6], ['G4', 3], ['A4', 1], ['G4', 2], ['E4', 6],
  ['D5', 4], ['D5', 2], ['B4', 6], ['C5', 4], ['C5', 2], ['G4', 6],
  ['A4', 4], ['A4', 2], ['C5', 3], ['B4', 1], ['A4', 2], ['G4', 3], ['A4', 1], ['G4', 2], ['E4', 6],
  ['A4', 4], ['A4', 2], ['C5', 3], ['B4', 1], ['A4', 2], ['G4', 3], ['A4', 1], ['G4', 2], ['E4', 6],
  ['D5', 4], ['D5', 2], ['F5', 3], ['D5', 1], ['B4', 2], ['C5', 6], ['E5', 6],
  ['C5', 3], ['G4', 1], ['E4', 2], ['G4', 3], ['F4', 1], ['D4', 2], ['C4', 12], [null, 6]
];
const JINGLE: Note[] = [
  ['E4', 2], ['E4', 2], ['E4', 4], ['E4', 2], ['E4', 2], ['E4', 4], ['E4', 2], ['G4', 2], ['C4', 3], ['D4', 1], ['E4', 8],
  ['F4', 2], ['F4', 2], ['F4', 3], ['F4', 1], ['F4', 2], ['E4', 2], ['E4', 2], ['E4', 1], ['E4', 1],
  ['E4', 2], ['D4', 2], ['D4', 2], ['E4', 2], ['D4', 4], ['G4', 4],
  ['E4', 2], ['E4', 2], ['E4', 4], ['E4', 2], ['E4', 2], ['E4', 4], ['E4', 2], ['G4', 2], ['C4', 3], ['D4', 1], ['E4', 8],
  ['F4', 2], ['F4', 2], ['F4', 3], ['F4', 1], ['F4', 2], ['E4', 2], ['E4', 2], ['E4', 1], ['E4', 1],
  ['G4', 2], ['G4', 2], ['F4', 2], ['D4', 2], ['C4', 8], [null, 8]
];
export const TUNES = [
  { name: 'Csendes éj', notes: SILENT_NIGHT, eighth: 0.27, transpose: 12 },
  { name: 'Jingle Bells', notes: JINGLE, eighth: 0.16, transpose: 12 }
];

const SEMI: Record<string, number> = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
export function freq(note: string, transpose = 0): number {
  const m = /^([A-G])(#?)(\d)$/.exec(note);
  if (!m) throw new Error(`Ismeretlen hang: ${note}`);
  const midi = 12 * (Number(m[3]) + 1) + SEMI[m[1]] + (m[2] ? 1 : 0) + transpose;
  return 440 * Math.pow(2, (midi - 69) / 12);
}

const PREF_KEY = 'tempus.zene';
export const musicPref = {
  get(): boolean { try { return localStorage.getItem(PREF_KEY) === '1'; } catch { return false; } },
  set(on: boolean) { try { localStorage.setItem(PREF_KEY, on ? '1' : '0'); } catch { /* nincs tárhely: csak ebben a munkamenetben */ } }
};

let ctx: AudioContext | null = null;
let master: GainNode | null = null;
let timer: ReturnType<typeof setTimeout> | null = null;
let playing = false;
let tuneIndex = 0;

function bell(t: number, f: number, dur: number, vol = 0.22) {
  if (!ctx || !master) return;
  // zenedoboz: alaphang + két felhang, gyors lecsengéssel
  [[1, 1], [2.01, 0.35], [3.98, 0.12]].forEach(([mul, amp]) => {
    const o = ctx!.createOscillator();
    const g = ctx!.createGain();
    o.type = 'sine';
    o.frequency.value = f * mul;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(vol * amp, t + 0.012);
    g.gain.exponentialRampToValueAtTime(0.0001, t + Math.max(0.6, dur * 2.2));
    o.connect(g).connect(master!);
    o.start(t);
    o.stop(t + Math.max(0.7, dur * 2.4));
  });
}

function scheduleTune() {
  if (!ctx || !playing) return;
  const tune = TUNES[tuneIndex % TUNES.length];
  let t = ctx.currentTime + 0.08;
  for (const [n, len] of tune.notes) {
    const d = len * tune.eighth;
    if (n) bell(t, freq(n, tune.transpose), d);
    t += d;
  }
  const total = tune.notes.reduce((a, [, l]) => a + l * tune.eighth, 0);
  tuneIndex++;
  timer = setTimeout(scheduleTune, Math.max(500, total * 1000 - 120));
}

export function isPlaying() { return playing; }

export async function startMusic(volume = 0.5): Promise<boolean> {
  const AC = (globalThis as unknown as { AudioContext?: typeof AudioContext; webkitAudioContext?: typeof AudioContext }).AudioContext
    ?? (globalThis as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
  if (!AC) return false;
  if (!ctx) {
    ctx = new AC();
    master = ctx.createGain();
    master.connect(ctx.destination);
  }
  master!.gain.value = volume * 0.5;
  try { await ctx.resume(); } catch { return false; }
  if (!playing) { playing = true; scheduleTune(); }
  return true;
}

export function stopMusic() {
  playing = false;
  if (timer) clearTimeout(timer);
  timer = null;
  if (ctx && master) {
    const g = master.gain;
    g.setTargetAtTime(0, ctx.currentTime, 0.15);
    const c = ctx;
    setTimeout(() => { if (!playing) { c.suspend().catch(() => undefined); if (master) master.gain.value = 0.25; } }, 600);
  }
}

/** Rövid csilingelés (pl. megoldott feladványnál), csak ha a zene be van kapcsolva. */
export function chime() {
  if (!ctx || !playing) return;
  const t = ctx.currentTime + 0.02;
  ['E6', 'G6', 'C7'].forEach((n, i) => bell(t + i * 0.09, freq(n), 0.25, 0.12));
}
