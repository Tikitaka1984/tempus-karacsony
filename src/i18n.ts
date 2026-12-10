/**
 * Többnyelvű felület (magyar, angol, német, olasz). A kulcs maga a magyar szöveg: ha nincs fordítás, a magyar jelenik meg.
 * A tartalom (szereplők, bizonyítékok, feladványok) fordítása a content/*.<nyelv>.json rétegekben van.
 */
import { EN } from './i18n.en';
import { DE } from './i18n.de';
import { IT } from './i18n.it';

export type Lang = 'hu' | 'en' | 'de' | 'it';
export const LANGS: { code: Lang; name: string; flag: string; locale: string }[] = [
  { code: 'hu', name: 'Magyar', flag: '🇭🇺', locale: 'hu-HU' },
  { code: 'en', name: 'English', flag: '🇬🇧', locale: 'en-GB' },
  { code: 'de', name: 'Deutsch', flag: '🇩🇪', locale: 'de-DE' },
  { code: 'it', name: 'Italiano', flag: '🇮🇹', locale: 'it-IT' },
];
const DICTS: Record<Lang, Record<string, string>> = { hu: {}, en: EN, de: DE, it: IT };
const KEY = 'tempus.lang';
const isLang = (v: unknown): v is Lang => LANGS.some(l => l.code === v);

function initial(): Lang {
  try {
    const v = localStorage.getItem(KEY);
    if (isLang(v)) return v;
  } catch { /* privát mód */ }
  return 'hu';
}
let current: Lang = typeof localStorage !== 'undefined' ? initial() : 'hu';
if (typeof document !== 'undefined') document.documentElement.lang = current;

export const getLang = () => current;
/** A választott nyelv területi kódja (dátum, idő, felolvasás). */
export const locale = () => LANGS.find(l => l.code === current)!.locale;
export function setLang(l: Lang) {
  current = l;
  try { localStorage.setItem(KEY, l); } catch { /* nem menthető */ }
  if (typeof document !== 'undefined') document.documentElement.lang = l;
}

/** Fordítás a megadott változókkal ({név} helyőrzők). */
export function t(hu: string, vars?: Record<string, string | number>): string {
  const d = DICTS[current];
  let s = d[hu] !== undefined ? d[hu] : hu;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.split(`{${k}}`).join(String(v));
  return s;
}
