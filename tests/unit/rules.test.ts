import { campaign as c } from '../../src/engine/content';
import {
  assess, chapterMax, checkDecision, checkEvidence, checkFinalEvidence, durations, finalOpen, isSceneOpen, maxScore, newGame,
  pointsForAttempt, puzzleScore, puzzleStatus, reduce, totalMinutes, type Action
} from '../../src/engine/rules';
import type { SaveState } from '../../src/engine/types';

const run = (actions: Action[], start: SaveState = newGame(c, 0)) => actions.reduce((s, a) => reduce(c, s, a, 1), start);
const P = (id: string) => c.puzzles.find(p => p.id === id)!;
const CH = (id: string) => c.chapters.find(x => x.id === id)!;

export const collectTrianon: Action[] = [
  { type: 'SEE_BRIEFING' },
  { type: 'TALK', witnessId: 'w-titkar' },
  { type: 'TALK', witnessId: 'w-tudosito' },
  { type: 'TALK', witnessId: 'w-terkepesz' },
  { type: 'COLLECT', evidenceId: 'E-beke' },
  { type: 'COLLECT', evidenceId: 'E-adatok' }
];
const T01_2 = { felvidek: 'cs', karpatalja: 'cs', erdely: 'ro', partium: 'ro', bacska: 'szhsz', murakoz: 'szhsz', burgenland: 'at' };
const T01_3 = { pozsony: 'm2', kassa: 'm4', kolozsvar: 'm1', temesvar: 'm6', szabadka: 'm9', sopron: 'm8', budapest: 'm5' };
const T02_2 = { visszakuld: 'igen', miniszterelnok: 'igen', berekeszt: 'igen', nemesi: 'nem', veto: 'nem', koronaz: 'nem' };
const T02_3 = ['valasztas', 'horthy', 'trianon', 'bethlen', 'karoly', 'tronfosztas', 'paktum'];
const solveTrianon: Action[] = [
  ...collectTrianon,
  { type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' },
  { type: 'ATTACH', puzzleId: 'T01-1', evidenceIds: ['E-adatok'] },
  { type: 'DECIDE', puzzleId: 'T01-2', answer: T01_2 },
  { type: 'ATTACH', puzzleId: 'T01-2', evidenceIds: ['E-utodallam'] },
  { type: 'DECIDE', puzzleId: 'T01-3', answer: T01_3 },
  { type: 'ATTACH', puzzleId: 'T01-3', evidenceIds: ['E-vazlat'] }
];
const solveTalpraRest: Action[] = [
  { type: 'GO_SCENE', sceneId: 'nemzetgyules' },
  { type: 'TALK', witnessId: 'w-gyorsiro' },
  { type: 'TALK', witnessId: 'w-kisgazda' },
  { type: 'TALK', witnessId: 'w-tiszt' },
  { type: 'COLLECT', evidenceId: 'E-kormanyzo' },
  { type: 'COLLECT', evidenceId: 'E-naptar' },
  { type: 'DECIDE', puzzleId: 'T02-1', answer: 'kompromisszum' },
  { type: 'ATTACH', puzzleId: 'T02-1', evidenceIds: ['E-kormanyzo', 'E-naptar'] },
  { type: 'DECIDE', puzzleId: 'T02-2', answer: T02_2 },
  { type: 'ATTACH', puzzleId: 'T02-2', evidenceIds: ['E-kormanyzo'] },
  { type: 'DECIDE', puzzleId: 'T02-3', answer: T02_3 },
  { type: 'ATTACH', puzzleId: 'T02-3', evidenceIds: ['E-naptar'] },
  { type: 'GO_SCENE', sceneId: 'szabadsagter' },
  { type: 'TALK', witnessId: 'w-banktiszt' },
  { type: 'TALK', witnessId: 'w-tanito' },
  { type: 'TALK', witnessId: 'w-jegyzo' },
  { type: 'COLLECT', evidenceId: 'E-pengo' },
  { type: 'COLLECT', evidenceId: 'E-kulpol' },
  { type: 'DECIDE', puzzleId: 'T03-1', answer: { konszolidacio: 'r-konszolidacio', numerus: 'r-numerus', kulturfoleny: 'r-kulturfoleny', revizio: 'r-revizio', kolcson: 'r-kolcson' } },
  { type: 'ATTACH', puzzleId: 'T03-1', evidenceIds: ['E-pengo'] },
  { type: 'DECIDE', puzzleId: 'T03-2', answer: { egyseges: 'pol', nyilt: 'pol', mnb: 'gazd', pengo: 'gazd', tanyasi: 'kult', collegium: 'kult', olasz: 'kul', nepszov: 'kul' } },
  { type: 'ATTACH', puzzleId: 'T03-2', evidenceIds: ['E-pengo', 'E-valasztas'] },
  { type: 'DECIDE', puzzleId: 'T03-3', answer: 'kormanypart' },
  { type: 'ATTACH', puzzleId: 'T03-3', evidenceIds: ['E-valasztas'] }
];
const finishTalpra: Action[] = [
  { type: 'GO_SCENE', sceneId: 'archive-talpra' },
  { type: 'FINAL_DECIDE', chapterId: 'talpra', statementId: 'b' },
  { type: 'FINAL_ATTACH', chapterId: 'talpra', evidenceIds: ['E-tudosito', 'E-beke'] }
];
const J03_2 = { vallas: 'elso', husz: 'elso', imredy: 'elso', szarmazas: 'masodik', kikereszt: 'masodik', teleki: 'masodik' };
const solveJobbra: Action[] = [
  { type: 'GO_SCENE', sceneId: 'piac' },
  { type: 'TALK', witnessId: 'w-gazda' },
  { type: 'TALK', witnessId: 'w-munkanelk' },
  { type: 'TALK', witnessId: 'w-penztaros' },
  { type: 'COLLECT', evidenceId: 'E-arak' },
  { type: 'COLLECT', evidenceId: 'E-bankzarlat' },
  { type: 'DECIDE', puzzleId: 'J01-1', answer: 'ollo' },
  { type: 'ATTACH', puzzleId: 'J01-1', evidenceIds: ['E-arak'] },
  { type: 'DECIDE', puzzleId: 'J01-2', answer: ['arak', 'adossag', 'kereslet', 'munkanelk', 'bankzar', 'lemond'] },
  { type: 'ATTACH', puzzleId: 'J01-2', evidenceIds: ['E-lanc'] },
  { type: 'DECIDE', puzzleId: 'J01-3', answer: 'deviza' },
  { type: 'ATTACH', puzzleId: 'J01-3', evidenceIds: ['E-bankzarlat'] },
  { type: 'GO_SCENE', sceneId: 'kavehaz' },
  { type: 'TALK', witnessId: 'w-ujsagiro' },
  { type: 'TALK', witnessId: 'w-szaksz' },
  { type: 'TALK', witnessId: 'w-mernok' },
  { type: 'COLLECT', evidenceId: 'E-munkaterv' },
  { type: 'COLLECT', evidenceId: 'E-kormanyok' },
  { type: 'DECIDE', puzzleId: 'J02-1', answer: { egyseges: 'b', paktum: 'b', olasz27: 'b', munkaterv: 'g', nep: 'g', oncelu: 'g' } },
  { type: 'ATTACH', puzzleId: 'J02-1', evidenceIds: ['E-munkaterv', 'E-kormanyok'] },
  { type: 'DECIDE', puzzleId: 'J02-2', answer: { gombos: 'r-gombos', daranyi: 'r-daranyi', imredy: 'r-imredy', szalasi: 'r-szalasi', szentgyorgyi: 'r-szentgyorgyi' } },
  { type: 'ATTACH', puzzleId: 'J02-2', evidenceIds: ['E-portrek'] },
  { type: 'DECIDE', puzzleId: 'J02-3', answer: 'fegyver' },
  { type: 'ATTACH', puzzleId: 'J02-3', evidenceIds: ['E-gyor'] },
  { type: 'GO_SCENE', sceneId: 'kassa' },
  { type: 'TALK', witnessId: 'w-polgar' },
  { type: 'TALK', witnessId: 'w-honved' },
  { type: 'TALK', witnessId: 'w-ugyved' },
  { type: 'COLLECT', evidenceId: 'E-becsi' },
  { type: 'COLLECT', evidenceId: 'E-zsidotorvenyek' },
  { type: 'DECIDE', puzzleId: 'J03-1', answer: { kassa: 'k1', komarom: 'k4', ungvar: 'k3', losonc: 'k5', pozsony: 'k6', huszt: 'k7' } },
  { type: 'ATTACH', puzzleId: 'J03-1', evidenceIds: ['E-vazlat38'] },
  { type: 'DECIDE', puzzleId: 'J03-2', answer: J03_2 },
  { type: 'ATTACH', puzzleId: 'J03-2', evidenceIds: ['E-zsidotorvenyek', 'E-portrek'] },
  { type: 'DECIDE', puzzleId: 'J03-3', answer: ['bankzar', 'gombos', 'gyor', 'becsi', 'karpat', 'masodik'] },
  { type: 'ATTACH', puzzleId: 'J03-3', evidenceIds: ['E-becsi'] },
  { type: 'GO_SCENE', sceneId: 'archive-jobbra' },
  { type: 'FINAL_DECIDE', chapterId: 'jobbra', statementId: 'c' },
  { type: 'FINAL_ATTACH', chapterId: 'jobbra', evidenceIds: ['E-kassa', 'E-becsi'] }
];

describe('pontozás', () => {
  it('fejezetenkénti és teljes maximum', () => {
    expect(chapterMax(c, 'talpra')).toBe(9 * 15 + 40);
    expect(chapterMax(c, 'jobbra')).toBe(9 * 15 + 40);
    expect(maxScore(c)).toBe(350);
  });
  it('első próbálkozás teljes, második fele, utána 0', () => {
    expect(pointsForAttempt(10, 1)).toBe(10);
    expect(pointsForAttempt(10, 2)).toBe(5);
    expect(pointsForAttempt(5, 2)).toBe(3);
    expect(pointsForAttempt(30, 3)).toBe(0);
  });
  it('hibátlan 1920–1931-es végigjátszás: 175 pont, a fejezet lezárva, a játék még nem', () => {
    const s = run([...solveTrianon, ...solveTalpraRest, ...finishTalpra]);
    const a = assess(c, s).chapters.find(x => x.chapter.id === 'talpra')!;
    expect(a.score).toBe(175);
    expect(a.done).toBe(true);
    expect(a.independentCount).toBe(10);
    expect(s.finished).toBe(false);
  });
  it('hibátlan 1931–1939-es végigjátszás: 175 pont', () => {
    const s = run([{ type: 'SEE_BRIEFING' }, ...solveJobbra]);
    const r = assess(c, s).chapters.find(x => x.chapter.id === 'jobbra')!;
    expect(r.score).toBe(175);
    expect(r.done).toBe(true);
    expect(r.independentCount).toBe(10);
  });
  it('mindkét fejezet: 350 pont, a játék befejezve', () => {
    const s = run([...solveTrianon, ...solveTalpraRest, ...finishTalpra, ...solveJobbra]);
    expect(assess(c, s).score).toBe(350);
    expect(s.finished).toBe(true);
    expect(s.finishedAt).toBe(1);
  });
  it('tippenként 2 pont levonás (legfeljebb 2 tipp), és csökken az önállóság', () => {
    const s = run([...collectTrianon, { type: 'HINT', target: 'T01-1' }, { type: 'HINT', target: 'T01-1' }, { type: 'HINT', target: 'T01-1' },
      { type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' }, { type: 'ATTACH', puzzleId: 'T01-1', evidenceIds: ['E-adatok'] }]);
    expect(s.puzzles['T01-1'].hintsUsed).toBe(2);
    expect(puzzleScore(s.puzzles['T01-1'])).toBe(11);
    expect(assess(c, s).independentCount).toBe(0);
  });
  it('hibás döntés után célzott visszajelzés, csökkentett pont', () => {
    let s = run([...collectTrianon, { type: 'DECIDE', puzzleId: 'T01-1', answer: 'fele' }]);
    expect(s.puzzles['T01-1'].lastFeedback).toBe(P('T01-1').wrongFeedback);
    s = run([{ type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' }], s);
    expect(s.puzzles['T01-1'].decisionPoints).toBe(5);
    expect(s.puzzles['T01-1'].lastFeedback).toBeUndefined();
  });
  it('két kötelező bizonyítéknál egy is kevés', () => {
    const base = run([...solveTrianon, { type: 'GO_SCENE', sceneId: 'nemzetgyules' }, { type: 'COLLECT', evidenceId: 'E-kormanyzo' }, { type: 'COLLECT', evidenceId: 'E-naptar' }]);
    const s = run([{ type: 'DECIDE', puzzleId: 'T02-1', answer: 'kompromisszum' }, { type: 'ATTACH', puzzleId: 'T02-1', evidenceIds: ['E-kormanyzo'] }], base);
    expect(s.puzzles['T02-1'].stage).toBe('evidence');
    expect(s.puzzles['T02-1'].lastFeedback).toBe(P('T02-1').evidenceWrongFeedback);
  });
  it('megoldott ügy ismétlése nem növeli a pontot (nem farmolható)', () => {
    const s1 = run(solveTrianon);
    const s2 = run([{ type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' }, { type: 'ATTACH', puzzleId: 'T01-1', evidenceIds: ['E-adatok'] }], s1);
    expect(s2).toEqual(s1);
  });
  it('nem birtokolt bizonyíték nem csatolható', () => {
    const s = run([...collectTrianon, { type: 'DECIDE', puzzleId: 'T01-2', answer: T01_2 }]);
    expect(s.puzzles['T01-2'].decisionAttempts).toBe(0);   // T01-1 előtt zárolt
    const t = run([...collectTrianon, { type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' }, { type: 'ATTACH', puzzleId: 'T01-1', evidenceIds: ['E-pengo'] }]);
    expect(t.puzzles['T01-1'].evidenceAttempts).toBe(0);
  });
});

describe('zárolás és állapotátmenetek', () => {
  it('feladvány bizonyíték nélkül zárolt, és zárolt feladványra nem lehet dönteni', () => {
    const s0 = newGame(c, 0);
    expect(puzzleStatus(s0, P('T01-1'))).toBe('locked');
    expect(run([{ type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' }], s0).puzzles['T01-1'].decisionAttempts).toBe(0);
  });
  it('zárolt → elérhető → folyamatban → megoldva', () => {
    let s = newGame(c, 0);
    expect(puzzleStatus(s, P('T01-1'))).toBe('locked');
    s = run(collectTrianon, s);
    expect(puzzleStatus(s, P('T01-1'))).toBe('available');
    s = run([{ type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' }], s);
    expect(puzzleStatus(s, P('T01-1'))).toBe('inProgress');
    s = run([{ type: 'ATTACH', puzzleId: 'T01-1', evidenceIds: ['E-adatok'] }], s);
    expect(puzzleStatus(s, P('T01-1'))).toBe('solved');
  });
  it('mindkét időkapu nyitva az elején, a további helyszínek feltételhez kötöttek', () => {
    const s0 = newGame(c, 0);
    expect(isSceneOpen(s0, c.scenes.find(x => x.id === 'trianon')!)).toBe(true);
    expect(isSceneOpen(s0, c.scenes.find(x => x.id === 'piac')!)).toBe(true);
    expect(isSceneOpen(s0, c.scenes.find(x => x.id === 'nemzetgyules')!)).toBe(false);
    expect(isSceneOpen(s0, c.scenes.find(x => x.id === 'kassa')!)).toBe(false);
    expect(run([{ type: 'GO_SCENE', sceneId: 'nemzetgyules' }]).currentSceneId).toBe('trianon');
    expect(run([{ type: 'GO_SCENE', sceneId: 'piac' }]).currentSceneId).toBe('piac');
  });
  it('a fejezet lezárása csak a fejezet összes feladványa után nyílik meg', () => {
    const s = run(solveTrianon);
    expect(finalOpen(s, c, 'talpra')).toBe(false);
    expect(finalOpen(run(solveTalpraRest, s), c, 'talpra')).toBe(true);
    expect(finalOpen(run(solveTalpraRest, s), c, 'jobbra')).toBe(false);
    expect(run([{ type: 'FINAL_DECIDE', chapterId: 'talpra', statementId: 'b' }]).finals.talpra.decisionAttempts).toBe(0);
  });
  it('újrakezdés: tiszta állapot, a mozgásbeállítás megmarad', () => {
    const s = run([...solveTrianon, { type: 'SET_REDUCED_MOTION', value: true }, { type: 'RESTART' }]);
    expect(s.evidenceIds).toEqual([]);
    expect(s.puzzles['T01-1'].stage).toBe('decision');
    expect(s.reducedMotion).toBe(true);
    expect(s.briefingSeen).toBe(false);
  });
});

describe('döntésellenőrzés', () => {
  it('párosítás: hiányos vagy elterelő válasz nem fogadható el', () => {
    const p = P('J02-2');
    expect(checkDecision(p, { gombos: 'r-gombos', daranyi: 'r-daranyi' })).toBe(false);
    expect(checkDecision(p, { gombos: 'r-gombos', daranyi: 'r-daranyi', imredy: 'r-bethlen', szalasi: 'r-szalasi', szentgyorgyi: 'r-szentgyorgyi' })).toBe(false);
    expect(checkDecision(p, 'r-gombos')).toBe(false);
  });
  it('időrend: csak a pontos sorrend fogadható el', () => {
    const p = P('T02-3');
    expect(checkDecision(p, T02_3)).toBe(true);
    expect(checkDecision(p, ['valasztas', 'trianon', 'horthy', 'bethlen', 'karoly', 'tronfosztas', 'paktum'])).toBe(false);
    expect(checkDecision(p, ['valasztas', 'paktum'])).toBe(false);
  });
  it('két bizonyítékos feladvány: pontosan a kettő kötelező, félrevezető nem jó', () => {
    const p = P('T02-1');
    expect(checkEvidence(p, ['E-naptar', 'E-kormanyzo'])).toBe(true);
    expect(checkEvidence(p, ['E-kormanyzo'])).toBe(false);
    expect(checkEvidence(p, ['E-kormanyzo', 'E-beke'])).toBe(false);
    expect(checkEvidence(p, ['E-kormanyzo', 'E-kormanyzo'])).toBe(false);
    expect(checkEvidence(P('T03-1'), ['E-foldreform'])).toBe(true);
  });
  it('térkép: minden helynévhez a helyes pont, egy pont csak egyszer', () => {
    const p = P('T01-3');
    expect(checkDecision(p, T01_3)).toBe(true);
    expect(checkDecision(p, { ...T01_3, temesvar: 'm1', kolozsvar: 'm6' })).toBe(false);
    expect(checkDecision(p, { budapest: 'm5' })).toBe(false);
  });
  it('besorolás: minden elemnek a helyes kategóriában kell lennie', () => {
    const p = P('T02-2');
    expect(checkDecision(p, T02_2)).toBe(true);
    expect(checkDecision(p, { ...T02_2, veto: 'igen' })).toBe(false);
    expect(checkDecision(p, ['igen'])).toBe(false);
    expect(checkDecision(P('J03-2'), J03_2)).toBe(true);
  });
  it('1920-as záró bizonyítékok: a békeszerződés és a tudósító jegyzete', () => {
    const f = CH('talpra').finalCase;
    expect(checkFinalEvidence(f, ['E-beke', 'E-tudosito'])).toBe(true);
    expect(checkFinalEvidence(f, ['E-beke'])).toBe(false);
    expect(checkFinalEvidence(f, ['E-beke', 'E-pengo'])).toBe(false);
    expect(checkFinalEvidence(f, ['E-tudosito', 'E-adatok'])).toBe(false);
  });
  it('1930-as záró bizonyítékok: a bécsi határozat és a kassai feljegyzés', () => {
    const f = CH('jobbra').finalCase;
    expect(checkFinalEvidence(f, ['E-becsi', 'E-kassa'])).toBe(true);
    expect(checkFinalEvidence(f, ['E-becsi', 'E-gyor'])).toBe(false);
    expect(checkFinalEvidence(f, ['E-kassa', 'E-vazlat38'])).toBe(false);
  });
});

describe('játékidő-mérés', () => {
  it('ügyenkénti idő a megnyitástól a megoldásig', () => {
    let s = run(collectTrianon);
    s = reduce(c, s, { type: 'OPEN', target: 'T01-1' }, 60_000);
    s = reduce(c, s, { type: 'OPEN', target: 'T01-1' }, 90_000);
    s = reduce(c, s, { type: 'DECIDE', puzzleId: 'T01-1', answer: 'ketharmad' }, 120_000);
    s = reduce(c, s, { type: 'ATTACH', puzzleId: 'T01-1', evidenceIds: ['E-adatok'] }, 210_000);
    expect(durations(c, s).find(d => d.id === 'T01-1')!.minutes).toBe(2.5);
    expect(durations(c, s).find(d => d.id === 'T01-2')!.minutes).toBeNull();
    expect(totalMinutes(s, 300_000)).toBe(5);
  });
  it('zárolt feladvány megnyitása nem indítja az órát', () => {
    expect(reduce(c, newGame(c, 0), { type: 'OPEN', target: 'T01-2' }, 5).puzzles['T01-2'].openedAt).toBeUndefined();
  });
});
