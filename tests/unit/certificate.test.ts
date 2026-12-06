import { makeCode, normName, today, verifyCode, type CertData } from '../../src/engine/certificate';

const d: CertData = { finished: true, score: 287, solved: 19, hints: 3, wrong: 5, date: today(Date.UTC(2026, 11, 3, 15)) };

describe('teljesítési igazolás ellenőrző kódja', () => {
  it('formátum: 12 karakter, három csoportban', () => {
    expect(makeCode('Kovács Ádám', d)).toMatch(/^[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}$/);
  });
  it('visszafejthető: a kód pontosan az eredeti adatokat adja vissza', () => {
    expect(verifyCode('Kovács Ádám', makeCode('Kovács Ádám', d))).toEqual(d);
    const partial = { ...d, finished: false, score: 0, solved: 0, hints: 0, wrong: 0 };
    expect(verifyCode('Li Wei', makeCode('Li Wei', partial))).toEqual(partial);
  });
  it('a név írásmódja (ékezet, kis-nagybetű, szóközök) nem számít, a kód kötőjelei sem', () => {
    const code = makeCode('Kovács Ádám', d);
    expect(verifyCode('  kovacs   adam ', code.toLowerCase().replace(/-/g, ''))).toEqual(d);
    expect(normName('ÉVA  Szűcs')).toBe('eva szucs');
  });
  it('kínai név is működik', () => {
    expect(verifyCode('王小明', makeCode('王小明', d))).toEqual(d);
  });
  it('más névvel érvénytelen', () => {
    expect(verifyCode('Kovács Ádám', makeCode('Nagy Péter', d))).toBeNull();
  });
  it('egyetlen karakter átírása is érvénytelenné teszi (gyakorlatilag mindig)', () => {
    const code = makeCode('Kovács Ádám', d).replace(/-/g, '');
    const alpha = '0123456789ABCDEFGHJKMNPQRSTVWXYZ';
    let accepted = 0, tried = 0;
    for (let i = 0; i < code.length; i++) for (const ch of alpha) {
      if (ch === code[i]) continue;
      tried++;
      if (verifyCode('Kovács Ádám', code.slice(0, i) + ch + code.slice(i + 1))) accepted++;
    }
    expect(tried).toBe(12 * 31);
    expect(accepted).toBeLessThanOrEqual(1);
  });
  it('a magasabb pontszám más kódot ad (a pont nem írható át a lapon észrevétlenül)', () => {
    expect(makeCode('Kovács Ádám', { ...d, score: 305 })).not.toBe(makeCode('Kovács Ádám', d));
  });
  it('hibás bemenet: null', () => {
    expect(verifyCode('Kovács Ádám', 'ABC')).toBeNull();
    expect(verifyCode('', makeCode('x', d))).toBeNull();
    expect(verifyCode('Kovács Ádám', '!!!!-!!!!-!!!!')).toBeNull();
  });
});
