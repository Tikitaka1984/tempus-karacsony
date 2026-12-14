/**
 * Teljesítési igazolás ellenőrző kóddal.
 *
 * A kód 12 karakteres (Crockford base32, pl. K7QM-3XRD-9F2A), és szerver nélkül működik:
 * - 44 bitben hordozza az összesített eredményt (állapot, pont, megoldott feladatok,
 *   segítségek, hibás próbák, dátum), a névből származó kulccsal elrejtve;
 * - 16 bites ellenőrző összeg köti a névhez és az adatokhoz.
 * A tanár a tanári nézetben a név + kód alapján visszafejti az eredményt; ha a diák
 * a lapon átírt valamit, az eltér a visszafejtett adatoktól, a kitalált kód pedig
 * (1 : 65 536 eséllyel) érvénytelen.
 * Korlát: a kulcs a programkódban van, így egy programozásban jártas diák elvben
 * hamisíthatna. Elrettentésre és egyszerű ellenőrzésre szolgál, nem kriptográfiai védelem.
 */
const SALT = 'TEMPUS-KaracsonyPlusz|igazolas|v1';
const ALPHA = '0123456789ABCDEFGHJKMNPQRSTVWXYZ';
const EPOCH = Date.UTC(2026, 0, 1);
const DAY = 86_400_000;

export interface CertData {
  finished: boolean;
  score: number;
  solved: number;
  hints: number;
  wrong: number;
  /** a kiállítás napja (UTC éjfél, ms) */
  date: number;
}

/** 53 bites hash (cyrb53). */
function cyrb53(str: string, seed = 0): number {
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

/** Kis- és nagybetű, ékezet, szóköz nem számít: „Kovács  Ádám” = „kovacs adam”. */
export function normName(name: string): string {
  return name.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
}

const FIELDS: [keyof CertData | 'ver', number][] = [['ver', 2], ['finished', 1], ['score', 10], ['solved', 5], ['hints', 6], ['wrong', 7], ['date', 13]];
const PAYLOAD_BITS = 44n, CHECK_BITS = 16n;

function pack(d: CertData): bigint {
  const vals: Record<string, number> = {
    ver: 1, finished: d.finished ? 1 : 0, score: d.score, solved: d.solved,
    hints: d.hints, wrong: d.wrong, date: Math.round((d.date - EPOCH) / DAY)
  };
  let x = 0n;
  for (const [k, bits] of FIELDS) {
    const max = (1 << bits) - 1;
    x = (x << BigInt(bits)) | BigInt(Math.max(0, Math.min(max, vals[k])));
  }
  return x;
}

function unpack(x: bigint): CertData & { ver: number } {
  const out: Record<string, number> = {};
  for (const [k, bits] of [...FIELDS].reverse()) {
    out[k] = Number(x & ((1n << BigInt(bits)) - 1n));
    x >>= BigInt(bits);
  }
  return {
    ver: out.ver, finished: out.finished === 1, score: out.score, solved: out.solved,
    hints: out.hints, wrong: out.wrong, date: EPOCH + out.date * DAY
  };
}

const mask = (name: string) => BigInt(cyrb53(`${SALT}|mask|${normName(name)}`)) & ((1n << PAYLOAD_BITS) - 1n);
const check = (name: string, payload: bigint) => BigInt(cyrb53(`${SALT}|check|${normName(name)}|${payload.toString(36)}`)) & ((1n << CHECK_BITS) - 1n);

/** A mai nap UTC éjfélre kerekítve. */
export const today = (now = Date.now()) => Math.floor(now / DAY) * DAY;

export function makeCode(name: string, d: CertData): string {
  const payload = pack(d);
  let x = ((payload ^ mask(name)) << CHECK_BITS) | check(name, payload);
  let s = '';
  for (let i = 0; i < 12; i++) { s = ALPHA[Number(x & 31n)] + s; x >>= 5n; }
  return `${s.slice(0, 4)}-${s.slice(4, 8)}-${s.slice(8)}`;
}

/** Visszafejtés; null, ha a kód hibás vagy nem ehhez a névhez tartozik. */
export function verifyCode(name: string, code: string): CertData | null {
  const clean = code.toUpperCase().replace(/[\s-]/g, '').replace(/O/g, '0').replace(/[IL]/g, '1').replace(/U/g, 'V');
  if (!normName(name) || clean.length !== 12) return null;
  let x = 0n;
  for (const ch of clean) {
    const v = ALPHA.indexOf(ch);
    if (v < 0) return null;
    x = (x << 5n) | BigInt(v);
  }
  const payload = (x >> CHECK_BITS) ^ mask(name);
  if ((x & ((1n << CHECK_BITS) - 1n)) !== check(name, payload)) return null;
  const d = unpack(payload);
  if (d.ver !== 1) return null;
  const { ver: _v, ...rest } = d;
  return rest;
}
