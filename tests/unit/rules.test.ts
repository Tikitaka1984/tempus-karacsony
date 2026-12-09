import { campaign as c } from '../../src/engine/content';
import {
  assess, chapterMax, checkDecision, checkEvidence, checkFinalEvidence, durations, finalOpen, isSceneOpen, maxScore, newGame,
  pointsForAttempt, puzzleScore, puzzleStatus, reduce, totalMinutes, type Action
} from '../../src/engine/rules';
import type { SaveState } from '../../src/engine/types';

const run = (actions: Action[], start: SaveState = newGame(c, 0)) => actions.reduce((s, a) => reduce(c, s, a, 1), start);
const P = (id: string) => c.puzzles.find(p => p.id === id)!;
const F = () => c.chapters[0].finalCase;

export const K1 = { fehervar: 'p3', veszprem: 'p1', tatabanya: 'p8', papa: 'p7', komarom: 'p5', zirc: 'p9' };
export const K2 = { f1: 'r-bory', f2: 'r-gorsium', f3: 'r-sumeg', f4: 'r-zirc', f5: 'r-tata', f6: 'r-turul' };
export const K3 = { gorsium: 'fejer', marton: 'fejer', csokako: 'fejer', herend: 'veszprem', somlo: 'veszprem', bakonybel: 'veszprem', monostor: 'komarom', majk: 'komarom' };
export const K4 = { mor: 'r-ezerjo', somlo: 'r-juhfark', herend: 'r-porcelan', papa: 'r-kekfesto', polany: 'r-passio', bakonybel: 'r-csillag' };
export const K5 = ['floralia', 'patara', 'kiralyi', 'bornap', 'vadlud'];

export const collectAll: Action[] = [
  { type: 'SEE_BRIEFING' },
  ...['w-reka', 'w-bence', 'w-clara'].map(witnessId => ({ type: 'TALK', witnessId }) as Action),
  ...['E-terkep', 'E-rendezvenyek', 'E-tortenet', 'E-fejer', 'E-veszprem', 'E-komarom', 'E-termekek'].map(evidenceId => ({ type: 'COLLECT', evidenceId }) as Action)
];
export const solveAll: Action[] = [
  ...collectAll,
  { type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-terkep'] },
  { type: 'DECIDE', puzzleId: 'K2', answer: K2 }, { type: 'ATTACH', puzzleId: 'K2', evidenceIds: ['E-fotoarchivum'] },
  { type: 'DECIDE', puzzleId: 'K3', answer: K3 }, { type: 'ATTACH', puzzleId: 'K3', evidenceIds: ['E-komarom'] },
  { type: 'DECIDE', puzzleId: 'K4', answer: K4 }, { type: 'ATTACH', puzzleId: 'K4', evidenceIds: ['E-termekek'] },
  { type: 'DECIDE', puzzleId: 'K5', answer: K5 }, { type: 'ATTACH', puzzleId: 'K5', evidenceIds: ['E-rendezvenyek'] },
  { type: 'DECIDE', puzzleId: 'K6', answer: 'veszprem' }, { type: 'ATTACH', puzzleId: 'K6', evidenceIds: ['E-tortenet'] }
];
export const finish: Action[] = [
  { type: 'GO_SCENE', sceneId: 'korrektura' },
  { type: 'FINAL_DECIDE', chapterId: 'regio', statementId: 'b' },
  { type: 'FINAL_ATTACH', chapterId: 'regio', evidenceIds: ['E-parbeszed', 'E-herend'] }
];

describe('pontozás', () => {
  it('maximum: 6 × 15 + 40 = 130 pont', () => {
    expect(chapterMax(c, 'regio')).toBe(6 * 15 + 40);
    expect(maxScore(c)).toBe(130);
  });
  it('első próbálkozás teljes, második fele, utána 0', () => {
    expect(pointsForAttempt(10, 1)).toBe(10);
    expect(pointsForAttempt(10, 2)).toBe(5);
    expect(pointsForAttempt(5, 2)).toBe(3);
    expect(pointsForAttempt(30, 3)).toBe(0);
  });
  it('hibátlan végigjátszás: 130 pont, a játék befejezve', () => {
    const s = run([...solveAll, ...finish]);
    const a = assess(c, s);
    expect(a.score).toBe(130);
    expect(a.chapters[0].independentCount).toBe(7);
    expect(s.finished).toBe(true);
    expect(s.finishedAt).toBe(1);
  });
  it('tippenként 2 pont levonás (legfeljebb 2 tipp), és csökken az önállóság', () => {
    const s = run([...collectAll, { type: 'HINT', target: 'K1' }, { type: 'HINT', target: 'K1' }, { type: 'HINT', target: 'K1' },
      { type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-terkep'] }]);
    expect(s.puzzles.K1.hintsUsed).toBe(2);
    expect(puzzleScore(s.puzzles.K1)).toBe(11);
    expect(assess(c, s).independentCount).toBe(0);
  });
  it('hibás döntés után célzott visszajelzés, csökkentett pont', () => {
    let s = run([...collectAll, { type: 'DECIDE', puzzleId: 'K6', answer: 'emlekhely' }]);
    expect(s.puzzles.K6.decisionAttempts).toBe(0);   // K2 előtt zárolt
    s = run([{ type: 'DECIDE', puzzleId: 'K2', answer: K2 }, { type: 'ATTACH', puzzleId: 'K2', evidenceIds: ['E-fotoarchivum'] },
      { type: 'DECIDE', puzzleId: 'K6', answer: 'emlekhely' }], s);
    expect(s.puzzles.K6.lastFeedback).toBe(P('K6').wrongFeedback);
    s = run([{ type: 'DECIDE', puzzleId: 'K6', answer: 'veszprem' }], s);
    expect(s.puzzles.K6.decisionPoints).toBe(5);
    expect(s.puzzles.K6.lastFeedback).toBeUndefined();
  });
  it('megoldott feladvány ismétlése nem növeli a pontot (nem farmolható)', () => {
    const s1 = run(solveAll);
    const s2 = run([{ type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-terkep'] }], s1);
    expect(s2).toEqual(s1);
  });
  it('nem birtokolt bizonyíték nem csatolható', () => {
    const t = run([{ type: 'SEE_BRIEFING' }, { type: 'COLLECT', evidenceId: 'E-terkep' }, { type: 'DECIDE', puzzleId: 'K1', answer: K1 },
      { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-fejer'] }]);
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
    s = run([{ type: 'COLLECT', evidenceId: 'E-rendezvenyek' }], s);
    expect(puzzleStatus(s, P('K5'))).toBe('available');
    s = run([{ type: 'DECIDE', puzzleId: 'K5', answer: K5 }], s);
    expect(puzzleStatus(s, P('K5'))).toBe('inProgress');
    s = run([{ type: 'ATTACH', puzzleId: 'K5', evidenceIds: ['E-rendezvenyek'] }], s);
    expect(puzzleStatus(s, P('K5'))).toBe('solved');
  });
  it('a K3 a térképes feladvány (K1) után, a K6 a képfelismerés (K2) után nyílik meg', () => {
    const s = run(collectAll);
    expect(puzzleStatus(s, P('K3'))).toBe('locked');
    expect(puzzleStatus(s, P('K6'))).toBe('locked');
    const t = run([{ type: 'DECIDE', puzzleId: 'K1', answer: K1 }, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-terkep'] }], s);
    expect(puzzleStatus(t, P('K3'))).toBe('available');
  });
  it('a korrektúraterem és az ügy lezárása csak mind a hat feladvány után nyílik meg', () => {
    const korr = c.scenes.find(x => x.id === 'korrektura')!;
    const partial = run(solveAll.slice(0, -2));
    expect(isSceneOpen(partial, korr)).toBe(false);
    expect(finalOpen(partial, c, 'regio')).toBe(false);
    expect(run([{ type: 'GO_SCENE', sceneId: 'korrektura' }], partial).currentSceneId).toBe('iroda');
    const all = run(solveAll);
    expect(isSceneOpen(all, korr)).toBe(true);
    expect(finalOpen(all, c, 'regio')).toBe(true);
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
    expect(checkDecision(p, { f1: 'r-bory', f2: 'r-gorsium' })).toBe(false);
    expect(checkDecision(p, { ...K2, f5: 'r-monostor' })).toBe(false);
    expect(checkDecision(p, { ...K2, f3: 'r-zirc', f4: 'r-sumeg' })).toBe(false);
    expect(checkDecision(p, 'r-bory')).toBe(false);
  });
  it('térkép: minden helynévhez a helyes pont; az elterelő pontok nem jók', () => {
    const p = P('K1');
    expect(checkDecision(p, K1)).toBe(true);
    expect(checkDecision(p, { ...K1, zirc: 'p1', veszprem: 'p9' })).toBe(false);
    expect(checkDecision(p, { ...K1, fehervar: 'p2' })).toBe(false);
  });
  it('besorolás: minden látnivalónak a helyes megyében kell lennie', () => {
    const p = P('K3');
    expect(checkDecision(p, K3)).toBe(true);
    expect(checkDecision(p, { ...K3, csokako: 'komarom' })).toBe(false);
  });
  it('rendezvénynaptár: csak a pontos sorrend fogadható el', () => {
    const p = P('K5');
    expect(checkDecision(p, K5)).toBe(true);
    expect(checkDecision(p, ['patara', 'floralia', 'kiralyi', 'bornap', 'vadlud'])).toBe(false);
  });
  it('egy bizonyítékos feladvány: az elfogadott iratok bármelyike jó, más nem', () => {
    expect(checkEvidence(P('K3'), ['E-fejer'])).toBe(true);
    expect(checkEvidence(P('K3'), ['E-veszprem'])).toBe(true);
    expect(checkEvidence(P('K3'), ['E-rendezvenyek'])).toBe(false);
    expect(checkEvidence(P('K2'), ['E-komarom'])).toBe(true);
  });
  it('záró ügy: a herendi szórólap kötelező, mellé a jegyzet vagy a Veszprém megyei táblázat', () => {
    const f = F();
    expect(checkFinalEvidence(f, ['E-herend', 'E-parbeszed'])).toBe(true);
    expect(checkFinalEvidence(f, ['E-herend', 'E-veszprem'])).toBe(true);
    expect(checkFinalEvidence(f, ['E-herend'])).toBe(false);
    expect(checkFinalEvidence(f, ['E-parbeszed', 'E-veszprem'])).toBe(false);
    expect(checkFinalEvidence(f, ['E-herend', 'E-komarom'])).toBe(false);
  });
});

describe('játékidő-mérés', () => {
  it('feladványonkénti idő a megnyitástól a megoldásig', () => {
    let s = run(collectAll);
    s = reduce(c, s, { type: 'OPEN', target: 'K1' }, 60_000);
    s = reduce(c, s, { type: 'OPEN', target: 'K1' }, 90_000);
    s = reduce(c, s, { type: 'DECIDE', puzzleId: 'K1', answer: K1 }, 120_000);
    s = reduce(c, s, { type: 'ATTACH', puzzleId: 'K1', evidenceIds: ['E-terkep'] }, 210_000);
    expect(durations(c, s).find(d => d.id === 'K1')!.minutes).toBe(2.5);
    expect(durations(c, s).find(d => d.id === 'K2')!.minutes).toBeNull();
    expect(totalMinutes(s, 300_000)).toBe(5);
  });
  it('zárolt feladvány megnyitása nem indítja az órát', () => {
    expect(reduce(c, newGame(c, 0), { type: 'OPEN', target: 'K3' }, 5).puzzles.K3.openedAt).toBeUndefined();
  });
});
