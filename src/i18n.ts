/**
 * Kétnyelvű felület (magyar / angol). A kulcs maga a magyar szöveg: ha nincs fordítás, a magyar jelenik meg.
 * A tartalom (szereplők, bizonyítékok, feladványok) angol fordítása a content/*.en.json rétegekben van.
 */
import { EN } from './i18n.en';

export type Lang = 'hu' | 'en';
const KEY = 'tempus.lang';

function initial(): Lang {
  try {
    const v = localStorage.getItem(KEY);
    if (v === 'en' || v === 'hu') return v;
  } catch { /* privát mód */ }
  return 'hu';
}
let current: Lang = typeof localStorage !== 'undefined' ? initial() : 'hu';
if (typeof document !== 'undefined') document.documentElement.lang = current;

export const getLang = () => current;
export function setLang(l: Lang) {
  current = l;
  try { localStorage.setItem(KEY, l); } catch { /* nem menthető */ }
  if (typeof document !== 'undefined') document.documentElement.lang = l;
}

/** Fordítás a megadott változókkal ({név} helyőrzők). */
export function t(hu: string, vars?: Record<string, string | number>): string {
  let s = current === 'en' && EN[hu] !== undefined ? EN[hu] : hu;
  if (vars) for (const [k, v] of Object.entries(vars)) s = s.split(`{${k}}`).join(String(v));
  return s;
}
