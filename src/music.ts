// Karácsonyi háttérzene zenedoboz-hangzással, Web Audio API-val: nincs hangfájl, nincs külső forrás, offline is szól.
// Dallamok (közkincs): „Carol of the Bells” – Mikola Leontovics „Scsedrik” c. művének dallama (1914; a szerző 1921-ben hunyt el),
// csak a dallam, John Williams filmzenei feldolgozása NEM szerepel; „O Tannenbaum” (német népdal, Ernst Anschütz szövegével, 1824),
// „Deck the Halls” (walesi népdal, „Nos Galan”) és „We Wish You a Merry Christmas” (angol népdal).
// A böngészők csak felhasználói kattintás után engedik a hangot, ezért a zene mindig gombnyomásra indul.

type Note = [string | null, number]; // [hangnév vagy szünet, hossz nyolcadban]

const OST = (a: string, b: string, c: string): Note[] => [[a, 2], [b, 1], [a, 1], [c, 2]];
const RUN: Note[] = [
  ['G5', 1], ['G5', 1], ['G5', 1], ['F5', 1], ['D#5', 1], ['D5', 1],
  ['D5', 1], ['D5', 1], ['D5', 1], ['C5', 1], ['A#4', 1], ['A4', 1],
  ['C5', 1], ['C5', 1], ['C5', 1], ['D5', 1], ['C5', 1], ['A#4', 1],
  ['A4', 3], ['D4', 3]
];
const CAROL: Note[] = [
  ...[0, 1, 2, 3].flatMap(() => OST('A#4', 'A4', 'G4')),
  ...[0, 1, 2, 3].flatMap(() => OST('D5', 'C5', 'A#4')),
  ...RUN, ...RUN,
  ...[0, 1, 2, 3].flatMap(() => OST('A#4', 'A4', 'G4')),
  ['G4', 6], [null, 6]
];
const TANNENBAUM: Note[] = [
  [null, 4], ['G3', 2],
  ['C4', 1.5], ['C4', 0.5], ['C4', 2], ['D4', 2], ['E4', 1.5], ['E4', 0.5], ['E4', 3], ['E4', 1],
  ['D4', 1], ['E4', 1], ['F4', 2], ['B3', 2], ['D4', 2], ['C4', 2], ['G4', 1], ['G4', 1],
  ['E4', 2], ['A4', 1.5], ['G4', 0.5], ['G4', 1], ['F4', 1], ['F4', 4], ['F4', 1], ['F4', 1],
  ['D4', 2], ['G4', 1.5], ['F4', 0.5], ['F4', 1], ['E4', 1], ['E4', 4], ['G3', 2],
  ['C4', 1.5], ['C4', 0.5], ['C4', 2], ['D4', 2], ['E4', 1.5], ['E4', 0.5], ['E4', 3], ['E4', 1],
  ['D4', 1], ['E4', 1], ['F4', 2], ['B3', 2], ['C4', 4], [null, 2]
];
const DECK_LINE: Note[] = [
  ['G4', 3], ['F4', 1], ['E4', 2], ['D4', 2], ['C4', 2], ['D4', 2], ['E4', 2], ['C4', 2],
  ['D4', 1], ['E4', 1], ['F4', 1], ['D4', 1], ['E4', 3], ['D4', 1], ['C4', 2], ['B3', 2], ['C4', 4]
];
const DECK: Note[] = [
  ...DECK_LINE, ...DECK_LINE,
  ['D4', 3], ['E4', 1], ['F4', 2], ['D4', 2], ['E4', 3], ['F4', 1], ['G4', 2], ['D4', 2],
  ['E4', 1], ['F#4', 1], ['G4', 2], ['A4', 1], ['B4', 1], ['C5', 2], ['B4', 2], ['A4', 2], ['G4', 4],
  ['G4', 3], ['F4', 1], ['E4', 2], ['D4', 2], ['C4', 2], ['D4', 2], ['E4', 2], ['C4', 2],
  ['A4', 1], ['A4', 1], ['A4', 1], ['A4', 1], ['G4', 3], ['F4', 1], ['E4', 2], ['D4', 2], ['C4', 4], [null, 8]
];
const WE_WISH: Note[] = [
  ['D4', 2],
  ['G4', 2], ['G4', 1], ['A4', 1], ['G4', 1], ['F#4', 1], ['E4', 2], ['E4', 2], ['E4', 2],
  ['A4', 2], ['A4', 1], ['B4', 1], ['A4', 1], ['G4', 1], ['F#4', 2], ['D4', 2], ['D4', 2],
  ['B4', 2], ['B4', 1], ['C5', 1], ['B4', 1], ['A4', 1], ['G4', 2], ['E4', 2], ['D4', 1], ['D4', 1],
  ['E4', 2], ['A4', 2], ['F#4', 2], ['G4', 4], [null, 6]
];
export const TUNES = [
  { name: 'Carol of the Bells', notes: CAROL, eighth: 0.17, transpose: 12, bar: 6 },
  { name: 'O Tannenbaum', notes: TANNENBAUM, eighth: 0.3, transpose: 12, bar: 6 },
  { name: 'Deck the Halls', notes: DECK, eighth: 0.19, transpose: 12, bar: 8 },
  { name: 'We Wish You a Merry Christmas', notes: WE_WISH, eighth: 0.21, transpose: 12, bar: 6 }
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
