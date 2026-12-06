import { campaign as c } from '../../src/engine/content';
import { newGame, reduce } from '../../src/engine/rules';
import { SAVE_KEY, clearSave, loadSave, writeSave } from '../../src/state/persistence';

describe('mentés', () => {
  it('üres tárolónál üres eredmény', () => expect(loadSave(c).kind).toBe('empty'));

  it('mentés és visszatöltés', () => {
    const s = reduce(c, newGame(c, 0), { type: 'TALK', witnessId: 'w-titkar' }, 1);
    expect(writeSave(s)).toBe(true);
    const r = loadSave(c);
    expect(r.kind).toBe('ok');
    if (r.kind === 'ok') expect(r.state.evidenceIds).toContain('E-utodallam');
  });

  it('sérült mentés: biztonságos újrakezdés tájékoztatással', () => {
    localStorage.setItem(SAVE_KEY, '{nem json');
    const r = loadSave(c);
    expect(r.kind).toBe('reset');
    if (r.kind === 'reset') expect(r.reason).toMatch(/sérült/);
  });

  it('hiányos szerkezetű mentés elutasítva', () => {
    const s = newGame(c, 0) as unknown as Record<string, unknown>;
    delete (s.puzzles as Record<string, unknown>)['J01-1'];
    localStorage.setItem(SAVE_KEY, JSON.stringify(s));
    expect(loadSave(c).kind).toBe('reset');
  });

  it('korábbi verziójú mentés: új játék, verzióra utaló üzenettel', () => {
    localStorage.setItem(SAVE_KEY, JSON.stringify({ ...newGame(c, 0), campaignVersion: '0.0.1' }));
    const r = loadSave(c);
    expect(r.kind).toBe('reset');
    if (r.kind === 'reset') expect(r.reason).toMatch(/korábbi verzió/);
  });

  it('törlés', () => {
    writeSave(newGame(c, 0));
    clearSave();
    expect(loadSave(c).kind).toBe('empty');
  });
});
