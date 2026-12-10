/**
 * Olvasássegítő (diszlexiabarát) beállítások.
 * A beállítások a <html> elem data-attribútumaiként érvényesülnek (lásd styles.css „Olvasássegítő”),
 * és a böngészőben tárolódnak (a TEMPUS-játékok közös kulcsán), így egyszer kell beállítani.
 * A betűtípusok a játékba vannak építve (src/fonts.css), internet nélkül is működnek.
 */
export type ReadFont = 'alap' | 'opendyslexic' | 'atkinson' | 'lexend';
export type ReadBg = 'alap' | 'krem' | 'sarga' | 'kek';
export interface ReadPrefs {
  font: ReadFont;
  /** 1 = alap, 2 = nagyobb, 3 = legnagyobb */
  size: 1 | 2 | 3;
  /** tágabb sor-, betű- és szóköz, balra zárt szöveg */
  spacing: boolean;
  bg: ReadBg;
  /** sorvezető csík */
  ruler: boolean;
  /** felolvasó gombok a szövegek mellett */
  tts: boolean;
}

export const DEFAULT_PREFS: ReadPrefs = { font: 'alap', size: 1, spacing: false, bg: 'alap', ruler: false, tts: false };
const KEY = 'tempus.olvasas';

export const FONT_LABEL: Record<ReadFont, string> = {
  alap: 'Alapértelmezett',
  opendyslexic: 'OpenDyslexic',
  atkinson: 'Atkinson Hyperlegible',
  lexend: 'Lexend'
};
export const BG_LABEL: Record<ReadBg, string> = { alap: 'Sötét (alap)', krem: 'Krém', sarga: 'Halványsárga', kek: 'Halványkék' };

export function loadPrefs(): ReadPrefs {
  try {
    const v = JSON.parse(localStorage.getItem(KEY) ?? 'null');
    if (!v || typeof v !== 'object') return { ...DEFAULT_PREFS };
    const p = { ...DEFAULT_PREFS, ...v } as ReadPrefs;
    if (!(p.font in FONT_LABEL)) p.font = 'alap';
    if (!(p.bg in BG_LABEL)) p.bg = 'alap';
    if (![1, 2, 3].includes(p.size)) p.size = 1;
    p.spacing = !!p.spacing; p.ruler = !!p.ruler; p.tts = !!p.tts;
    return p;
  } catch { return { ...DEFAULT_PREFS }; }
}

export function savePrefs(p: ReadPrefs) {
  try { localStorage.setItem(KEY, JSON.stringify(p)); } catch { /* nem menthető */ }
}

export function applyPrefs(p: ReadPrefs) {
  const el = document.documentElement;
  el.dataset.font = p.font;
  el.dataset.size = String(p.size);
  el.dataset.spacing = p.spacing ? 'on' : 'off';
  el.dataset.bg = p.bg;
}

// ---------------------------------------------------------------- felolvasás (Web Speech API)

export const ttsSupported = () => typeof window !== 'undefined' && 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined';

/** Van-e magyar hang a készüléken? (Néhány böngésző csak késve tölti be a hangokat.) */
import { getLang } from './i18n';
/** A felolvasás hangja a választott nyelvhez (a függvény neve a korábbi, csak magyar változatból maradt). */
export function hungarianVoice(): SpeechSynthesisVoice | null {
  if (!ttsSupported()) return null;
  const pre = getLang() === 'en' ? 'en' : 'hu';
  return speechSynthesis.getVoices().find(v => v.lang?.toLowerCase().startsWith(pre)) ?? null;
}

let current: SpeechSynthesisUtterance | null = null;

export function speak(text: string, onEnd?: () => void) {
  if (!ttsSupported()) return;
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = getLang() === 'en' ? 'en-GB' : 'hu-HU';
  const v = hungarianVoice();
  if (v) u.voice = v;
  u.rate = 0.92;
  u.onend = () => { if (current === u) current = null; onEnd?.(); };
  u.onerror = () => { if (current === u) current = null; onEnd?.(); };
  current = u;
  speechSynthesis.speak(u);
}

export function stopSpeaking() {
  if (ttsSupported()) speechSynthesis.cancel();
  current = null;
}
