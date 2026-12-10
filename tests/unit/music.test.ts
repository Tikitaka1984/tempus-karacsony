import { freq, TUNES } from '../../src/music';

describe('karácsonyi zene', () => {
  it('a hangmagasság helyes (A4 = 440 Hz, C5 ≈ 523,25 Hz)', () => {
    expect(freq('A4')).toBeCloseTo(440, 5);
    expect(freq('C5')).toBeCloseTo(523.25, 1);
    expect(freq('A4', 12)).toBeCloseTo(880, 5);
  });
  it('a dallamok csak érvényes hangokat tartalmaznak, és ütemesek', () => {
    expect(TUNES.map(t => t.name)).toEqual(['Csendes éj', 'Jingle Bells']);
    for (const t of TUNES) {
      t.notes.forEach(([n]) => { if (n) expect(() => freq(n)).not.toThrow(); });
      const eighths = t.notes.reduce((a, [, l]) => a + l, 0);
      expect(eighths % (t.name === 'Csendes éj' ? 6 : 8)).toBe(0);
    }
  });
});
