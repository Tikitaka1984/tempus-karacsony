/**
 * Diákváltozat („lepecsételt” tartalom): a helyes válaszok, az elfogadott bizonyítékok és a hamis bejegyzés
 * azonosítója helyén csak ujjlenyomat (hash) marad; a magyarázatok kódolva kerülnek a fájlba, és csak a
 * megoldás után jelennek meg. Ez nem kriptográfiai védelem – a cél, hogy a megoldókulcs ne legyen
 * kiolvasható a forrásból vagy kereséssel (Ctrl+F). A tanári változat változatlan, nyílt tartalommal fut.
 */
const PREFIX = 'h:';
const XPREFIX = 'x:';

/** 53 bites, gyors, determinisztikus ujjlenyomat (cyrb53). */
function cyrb53(str: string, seed = 1223): number {
  let h1 = 0xdeadbeef ^ seed, h2 = 0x41c6ce57 ^ seed;
  for (let i = 0; i < str.length; i++) {
    const ch = str.charCodeAt(i);
    h1 = Math.imul(h1 ^ ch, 2654435761);
    h2 = Math.imul(h2 ^ ch, 1597334677);
  }
  h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
  h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
  return 4294967296 * (2097151 & h2) + (h1 >>> 0);
}
export const seal = (salt: string, value: string) => PREFIX + cyrb53(`${salt}|${value}`).toString(36);
export const isSealed = (v: unknown): boolean =>
  (typeof v === 'string' && v.startsWith(PREFIX)) ||
  (Array.isArray(v) && v.length > 0 && typeof v[0] === 'string' && v[0].startsWith(PREFIX)) ||
  (!!v && typeof v === 'object' && !Array.isArray(v) && typeof (v as Record<string, unknown>)[PREFIX] === 'string');

/** Egy válasz egyértelmű szöveges alakja (választás, sorrend, párosítás/besorolás/térkép). */
export function canon(answer: unknown): string {
  if (typeof answer === 'string') return `s:${answer}`;
  if (Array.isArray(answer)) return `a:${answer.join('␟')}`;
  if (answer && typeof answer === 'object')
    return 'r:' + Object.keys(answer as object).sort().map(k => `${k}=${(answer as Record<string, string>)[k]}`).join('␟');
  return 'x:';
}
export const sealedValue = (v: unknown): string =>
  typeof v === 'string' ? v : Array.isArray(v) ? (v[0] as string) : ((v as Record<string, string>)[PREFIX]);
export const sealSolution = (puzzleId: string, solution: unknown): unknown => {
  const h = seal(puzzleId, canon(solution));
  return typeof solution === 'string' ? h : Array.isArray(solution) ? [h] : { [PREFIX]: h };
};
export const evSalt = (id: string) => `${id}#ev`;
export const finalSalt = (id: string) => `${id}#final`;

// ---- magyarázatok kódolása (UTF-8 → XOR → base64) ----
const KEY = 'TEMPUS-KaracsonyPlusz';
const toB64 = (bytes: Uint8Array) => { let s = ''; bytes.forEach(b => (s += String.fromCharCode(b))); return btoa(s); };
const fromB64 = (b64: string) => Uint8Array.from(atob(b64), c => c.charCodeAt(0));
const xor = (bytes: Uint8Array) => bytes.map((b, i) => b ^ KEY.charCodeAt(i % KEY.length));
export const hide = (text: string) => XPREFIX + toB64(xor(new TextEncoder().encode(text)));
export const reveal = (text: string) => (text.startsWith(XPREFIX) ? new TextDecoder().decode(xor(fromB64(text.slice(XPREFIX.length)))) : text);

type AnyObj = Record<string, any>; // eslint-disable-line @typescript-eslint/no-explicit-any
/** Egy fejezetcsomag lepecsételése (a diákváltozat buildjében fut). */
export function sealPack(pack: AnyObj): AnyObj {
  const out = JSON.parse(JSON.stringify(pack));
  for (const p of out.puzzles) {
    p.solution = sealSolution(p.id, p.solution);
    p.evidenceAccepted = p.evidenceAccepted.map((id: string) => seal(evSalt(p.id), id));
    if (p.evidenceMustInclude) p.evidenceMustInclude = p.evidenceMustInclude.map((id: string) => seal(evSalt(p.id), id));
    p.explanation = hide(p.explanation);
  }
  const f = out.chapter.finalCase;
  f.falseStatementId = seal(finalSalt(f.id), f.falseStatementId);
  f.evidenceMustInclude = f.evidenceMustInclude.map((id: string) => seal(evSalt(f.id), id));
  f.evidenceAlsoRelevant = f.evidenceAlsoRelevant.map((id: string) => seal(evSalt(f.id), id));
  f.explanation = hide(f.explanation);
  if (f.correctedRecord) f.correctedRecord = hide(f.correctedRecord);
  return out;
}

/** Fordítási réteg a diákváltozatban: a magyarázatok és a visszaállított bejegyzés kódolva. */
export function sealOverlay(pack: AnyObj): AnyObj {
  const out = JSON.parse(JSON.stringify(pack));
  for (const p of Object.values(out.puzzles ?? {}) as AnyObj[]) if (typeof p.explanation === 'string') p.explanation = hide(p.explanation);
  const f = out.chapter?.finalCase;
  if (f) for (const k of ['explanation', 'correctedRecord']) if (typeof f[k] === 'string') f[k] = hide(f[k]);
  return out;
}
