/**
 * Egynyelvű (magyar) szövegréteg. A közös komponensek (eredménylap, igazolás) a TEMPUS ókori
 * változatából származnak, amely kétnyelvű; itt a t() csak a helyőrzőket tölti ki.
 */
export function t(hu: string, vars?: Record<string, string | number>): string {
  return vars ? hu.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k]) : m)) : hu;
}
