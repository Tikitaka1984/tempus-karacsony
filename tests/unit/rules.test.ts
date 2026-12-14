import { campaign as c } from '../../src/engine/content';
import {
  assess, chapterMax, checkDecision, checkEvidence, checkFinalEvidence, durations, finalOpen, isSceneOpen, maxScore, newGame,
  pointsForAttempt, puzzleScore, puzzleStatus, reduce, totalMinutes, type Action
} from '../../src/engine/rules';
import type { SaveState } from '../../src/engine/types';

const run = (actions: Action[], start: SaveState = newGame(c, 0)) => actions.reduce((s, a) => reduce(c, s, a, 1), start);
const P = (id: string) => c.puzzles.find(p => p.id === id)!;
const F = () => c.chapters[0].finalCase;

export const K1 = ['aurelianus', 'roma336', 'greccio', 'csendes', 'koszoru', 'kepeslap'];
export const K2 = { f1: 'r-naptar', f2: 'r-greccio', f3: 'r-kepeslap', f4: 'r-windsor', f5: 'r-nast', f6: 'r-oberndorf' };
export const K3 = { betlehem: 'p7', roma: 'p5', myra: 'p1', oberndorf: 'p3', hamburg: 'p9', london: 'p4' };
export const K4 = { hu: 'r-jezuska', it: 'r-befana', es: 'r-kiralyok', nl: 'r-sinterklaas', ru: 'r-moroz', us: 'r-santa' };
export const K5 = { parlament: 'teny', cromwell: 'legenda', truce: 'teny', saturnalia: 'legenda', miklos: 'teny', luther: 'legenda', wichern: 'teny', brunszvik: 'legenda' };

export const collectAll: Action[] = [
  { type: 'SEE_BRIEFING' },
  ...['w-marton', 'w-lili', 'w-gyula'].map(witnessId => ({ type: 'TALK', witnessId }) as Action),
  ...['E-roma', 'E-terkep', 'E-kozepkor', 'E-fa', 'E-xix', 'E-naptar', 'E-ajandek', 'E-ujsag'].map(evidenceId => ({ type: 'COLLECT', evidenceId }) as Action)
];
export const K7 = { drezda: 'v3', strasbourg: 'v4', budapest: 'v9', napoly: 'v7', barcelona: 'v5', stockholm: 'v1' };
export const K8 = ['munchen', 'drezda', 'strasbourg', 'nurnberg', 'naptar', 'bazilika'];
export const K9 = { borbala: 'r-ag', luca: 'r-szek', betlehem: 'r-pasztor', regoles: 'r-regos', aprosz: 'r-vesszo' };
export const K10 = { stollen: 'r-1474', pulsnitz: 'r-1558', pozsonyi: 'r-hungarikum', bejgli: 'r-1932', szalon: 'r-szalon' };
export const K11 = { lucia: 'se', lussekatt: 'se', tio: 'cat', torro: 'cat', presepe: 'it', dec8: 'it', naptar: 'de', striezel: 'de' };
export const K12 = { drezda: 'teny', becs: 'legenda', nurnberg: 'legenda', strasbourg: 'teny', butter: 'legenda', stollen: 'teny', lucia: 'teny', tio: 'legenda' };
export const solveHall: Action[] = [
  ...collectAll,
  { type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-xix'] },
  { type: 'DECIDE', puzzleId: 'K2', answer: K2 }, { type: 'ATTACH', puzzleId: 'K2', evidenceIds: ['E-leltar'] },
  { type: 'DECIDE', puzzleId: 'K3', answer: K3 }, { type: 'ATTACH', puzzleId: 'K3', evidenceIds: ['E-terkep'] },
  { type: 'DECIDE', puzzleId: 'K4', answer: K4 }, { type: 'ATTACH', puzzleId: 'K4', evidenceIds: ['E-ajandek'] },
  { type: 'DECIDE', puzzleId: 'K5', answer: K5 }, { type: 'ATTACH', puzzleId: 'K5', evidenceIds: ['E-tevhit'] },
  { type: 'DECIDE', puzzleId: 'K6', answer: 'julian' }, { type: 'ATTACH', puzzleId: 'K6', evidenceIds: ['E-naptar'] }
];
export const collectMarket: Action[] = [
  { type: 'GO_SCENE', sceneId: 'vasar' },
  ...['w-klara', 'w-anna', 'w-bence'].map(witnessId => ({ type: 'TALK', witnessId }) as Action),
  ...['E-vterkep', 'E-kronika', 'E-nepszokas', 'E-sutode', 'E-testver'].map(evidenceId => ({ type: 'COLLECT', evidenceId }) as Action)
];
export const solveAll: Action[] = [
  ...solveHall, ...collectMarket,
  { type: 'DECIDE', puzzleId: 'K7', answer: K7 }, { type: 'ATTACH', puzzleId: 'K7', evidenceIds: ['E-vterkep'] },
  { type: 'DECIDE', puzzleId: 'K8', answer: K8 }, { type: 'ATTACH', puzzleId: 'K8', evidenceIds: ['E-kronika'] },
  { type: 'DECIDE', puzzleId: 'K9', answer: K9 }, { type: 'ATTACH', puzzleId: 'K9', evidenceIds: ['E-regos'] },
  { type: 'DECIDE', puzzleId: 'K10', answer: K10 }, { type: 'ATTACH', puzzleId: 'K10', evidenceIds: ['E-sutode'] },
  { type: 'DECIDE', puzzleId: 'K11', answer: K11 }, { type: 'ATTACH', puzzleId: 'K11', evidenceIds: ['E-testver'] },
  { type: 'DECIDE', puzzleId: 'K12', answer: K12 }, { type: 'ATTACH', puzzleId: 'K12', evidenceIds: ['E-kutatas'] }
];
export const finish: Action[] = [
  { type: 'GO_SCENE', sceneId: 'katalogus' },
  { type: 'FINAL_DECIDE', chapterId: 'karacsony', statementId: 'd' },
  { type: 'FINAL_ATTACH', chapterId: 'karacsony', evidenceIds: ['E-ujsag', 'E-nast'] }
];

describe('pontozás', () => {
  it('maximum: 12 × 15 + 40 = 220 pont', () => {
    expect(chapterMax(c, 'karacsony')).toBe(12 * 15 + 40);
    expect(maxScore(c)).toBe(220);
  });
  it('első próbálkozás teljes, második fele, utána 0', () => {
    expect(pointsForAttempt(10, 1)).toBe(10);
    expect(pointsForAttempt(10, 2)).toBe(5);
    expect(pointsForAttempt(5, 2)).toBe(3);
    expect(pointsForAttempt(30, 3)).toBe(0);
  });
  it('hibátlan végigjátszás: 220 pont, a játék befejezve', () => {
    const s = run([...solveAll, ...finish]);
    const a = assess(c, s);
    expect(a.score).toBe(220);
    expect(a.chapters[0].independentCount).toBe(13);
    expect(s.finished).toBe(true);
    expect(s.finishedAt).toBe(1);
  });
  it('tippenként 2 pont levonás (legfeljebb 2 tipp), és csökken az önállóság', () => {
    const s = run([...collectAll, { type: 'HINT', target: 'K1' }, { type: 'HINT', target: 'K1' }, { type: 'HINT', target: 'K1' },
      { type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-roma'] }]);
    expect(s.puzzles.K1.hintsUsed).toBe(2);
    expect(puzzleScore(s.puzzles.K1)).toBe(11);
    expect(assess(c, s).independentCount).toBe(0);
  });
  it('hibás döntés után célzott visszajelzés, csökkentett pont', () => {
    let s = run([...collectAll, { type: 'DECIDE', puzzleId: 'K6', answer: 'vizkereszt' }]);
    expect(s.puzzles.K6.decisionAttempts).toBe(0);   // K4 előtt zárolt
    s = run([{ type: 'DECIDE', puzzleId: 'K4', answer: K4 }, { type: 'ATTACH', puzzleId: 'K4', evidenceIds: ['E-ajandek'] },
      { type: 'DECIDE', puzzleId: 'K6', answer: 'vizkereszt' }], s);
    expect(s.puzzles.K6.lastFeedback).toBe(P('K6').wrongFeedback);
    s = run([{ type: 'DECIDE', puzzleId: 'K6', answer: 'julian' }], s);
    expect(s.puzzles.K6.decisionPoints).toBe(5);
    expect(s.puzzles.K6.lastFeedback).toBeUndefined();
  });
  it('megoldott feladvány ismétlése nem növeli a pontot (nem farmolható)', () => {
    const s1 = run(solveAll);
    const s2 = run([{ type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-roma'] }], s1);
    expect(s2).toEqual(s1);
  });
  it('nem birtokolt bizonyíték nem csatolható', () => {
    const t = run([{ type: 'SEE_BRIEFING' }, { type: 'COLLECT', evidenceId: 'E-roma' }, { type: 'DECIDE', puzzleId: 'K1', answer: K1 },
      { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-xix'] }]);
    expect(t.puzzles.K1.evidenceAttempts).toBe(0);
  });
});

describe('zárolás és állapotátmenetek', () => {
  it('feladvány bizonyíték nélkül zárolt, és zárolt feladványra nem lehet dönteni', () => {
    const s0 = newGame(c, 0);
    expect(puzzleStatus(s0, P('K1'))).toBe('locked');
    expect(run([{ type: 'DECIDE', puzzleId: 'K1', answer: K1 }], s0).puzzles.K1.decisionAttempts).toBe(0);
  });
  it('zárolt → elérhető → folyamatban → megoldva', () => {
    let s = newGame(c, 0);
    s = run([{ type: 'COLLECT', evidenceId: 'E-ajandek' }], s);
    expect(puzzleStatus(s, P('K4'))).toBe('available');
    s = run([{ type: 'DECIDE', puzzleId: 'K4', answer: K4 }], s);
    expect(puzzleStatus(s, P('K4'))).toBe('inProgress');
    s = run([{ type: 'ATTACH', puzzleId: 'K4', evidenceIds: ['E-ajandek'] }], s);
    expect(puzzleStatus(s, P('K4'))).toBe('solved');
  });
  it('a K5 az idővonal (K1) után, a K6 az ajándékhozók (K4) után nyílik meg', () => {
    const s = run(collectAll);
    expect(puzzleStatus(s, P('K5'))).toBe('locked');
    expect(puzzleStatus(s, P('K6'))).toBe('locked');
    const t = run([{ type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-roma'] }], s);
    expect(puzzleStatus(t, P('K5'))).toBe('available');
  });
  it('az adventi vásár csak a kiállítóterem hat feladványa után nyílik meg', () => {
    const v = c.scenes.find(x => x.id === 'vasar')!;
    expect(isSceneOpen(run(solveHall.slice(0, -2)), v)).toBe(false);
    expect(isSceneOpen(run(solveHall), v)).toBe(true);
  });
  it('a kurátori iroda és az ügy lezárása csak mind a tizenkét feladvány után nyílik meg', () => {
    const korr = c.scenes.find(x => x.id === 'katalogus')!;
    const partial = run(solveAll.slice(0, -2));
    expect(isSceneOpen(partial, korr)).toBe(false);
    expect(finalOpen(partial, c, 'karacsony')).toBe(false);
    expect(run([{ type: 'GO_SCENE', sceneId: 'katalogus' }], partial).currentSceneId).toBe('vasar');
    const all = run(solveAll);
    expect(isSceneOpen(all, korr)).toBe(true);
    expect(finalOpen(all, c, 'karacsony')).toBe(true);
  });
  it('újrakezdés: tiszta állapot, a mozgásbeállítás megmarad', () => {
    const s = run([...solveAll, { type: 'SET_REDUCED_MOTION', value: true }, { type: 'RESTART' }]);
    expect(s.evidenceIds).toEqual([]);
    expect(s.puzzles.K1.stage).toBe('decision');
    expect(s.reducedMotion).toBe(true);
    expect(s.briefingSeen).toBe(false);
  });
});

describe('döntésellenőrzés', () => {
  it('képfelismerés (párosítás): hiányos, felcserélt vagy elterelő válasz nem jó', () => {
    const p = P('K2');
    expect(checkDecision(p, K2)).toBe(true);
    expect(checkDecision(p, { f1: 'r-naptar', f2: 'r-greccio' })).toBe(false);
    expect(checkDecision(p, { ...K2, f6: 'r-koszoru' })).toBe(false);
    expect(checkDecision(p, { ...K2, f3: 'r-windsor', f4: 'r-kepeslap' })).toBe(false);
  });
  it('térkép: minden helyhez a helyes pont; az elterelő pontok nem jók', () => {
    const p = P('K3');
    expect(checkDecision(p, K3)).toBe(true);
    expect(checkDecision(p, { ...K3, myra: 'p8' })).toBe(false);
    expect(checkDecision(p, { ...K3, betlehem: 'p1', myra: 'p7' })).toBe(false);
  });
  it('idővonal: csak a pontos sorrend fogadható el', () => {
    expect(checkDecision(P('K1'), K1)).toBe(true);
    expect(checkDecision(P('K1'), ['roma336', 'aurelianus', 'greccio', 'csendes', 'koszoru', 'kepeslap'])).toBe(false);
  });
  it('tény vagy legenda: minden állítás a helyes csoportban', () => {
    expect(checkDecision(P('K5'), K5)).toBe(true);
    expect(checkDecision(P('K5'), { ...K5, brunszvik: 'teny' })).toBe(false);
  });
  it('egy bizonyítékos feladvány: az elfogadott iratok bármelyike jó, más nem', () => {
    expect(checkEvidence(P('K1'), ['E-kozepkor'])).toBe(true);
    expect(checkEvidence(P('K1'), ['E-ajandek'])).toBe(false);
    expect(checkEvidence(P('K5'), ['E-fa'])).toBe(true);
  });
  it('záró ügy: Lili jegyzete kötelező, mellé az újságkivágás vagy a leltár', () => {
    const f = F();
    expect(checkFinalEvidence(f, ['E-nast', 'E-ujsag'])).toBe(true);
    expect(checkFinalEvidence(f, ['E-nast', 'E-leltar'])).toBe(true);
    expect(checkFinalEvidence(f, ['E-nast'])).toBe(false);
    expect(checkFinalEvidence(f, ['E-ujsag', 'E-leltar'])).toBe(false);
    expect(checkFinalEvidence(f, ['E-nast', 'E-naptar'])).toBe(false);
  });
});

describe('játékidő-mérés', () => {
  it('feladványonkénti idő a megnyitástól a megoldásig', () => {
    let s = run(collectAll);
    s = reduce(c, s, { type: 'OPEN', target: 'K1' }, 60_000);
    s = reduce(c, s, { type: 'OPEN', target: 'K1' }, 90_000);
    s = reduce(c, s, { type: 'DECIDE', puzzleId: 'K1', answer: K1 }, 120_000);
    s = reduce(c, s, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-roma'] }, 210_000);
    expect(durations(c, s).find(d => d.id === 'K1')!.minutes).toBe(2.5);
    expect(durations(c, s).find(d => d.id === 'K2')!.minutes).toBeNull();
    expect(totalMinutes(s, 300_000)).toBe(5);
  });
  it('zárolt feladvány megnyitása nem indítja az órát', () => {
    expect(reduce(c, newGame(c, 0), { type: 'OPEN', target: 'K5' }, 5).puzzles.K5.openedAt).toBeUndefined();
  });
});
