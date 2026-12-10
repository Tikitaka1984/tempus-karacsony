// Tiszta játékszabályok – a felülettől független, egységtesztelt logika.
import { t } from '../i18n';
import type {
  Campaign, Chapter, FinalCase, Puzzle, PuzzleProgress, PuzzleStatus, SaveState, Scene
} from './types';
import { canon, evSalt, finalSalt, isSealed, seal, sealedValue } from './secure';

export const POINTS = {
  puzzleDecision: 10,
  puzzleEvidence: 5,
  finalDecision: 10,
  finalEvidence: 30
} as const;

export const PUZZLE_MAX = POINTS.puzzleDecision + POINTS.puzzleEvidence;
export const FINAL_MAX = POINTS.finalDecision + POINTS.finalEvidence;
/** Pontlevonás tippenként (a feladvány, illetve a záró ügy pontjából) */
export const HINT_PENALTY = { puzzle: 2, final: 4 } as const;

export const puzzleScore = (pr: PuzzleProgress) => Math.max(0, pr.decisionPoints + pr.evidencePoints - pr.hintsUsed * HINT_PENALTY.puzzle);
export const finalScore = (pr: PuzzleProgress) => Math.max(0, pr.decisionPoints + pr.evidencePoints - pr.hintsUsed * HINT_PENALTY.final);

// ---------------- Szerkezeti segédfüggvények ----------------

export const sceneOf = (c: Campaign, sceneId: string) => c.scenes.find(s => s.id === sceneId);
export const chapterOfScene = (c: Campaign, sceneId: string) => c.chapters.find(ch => ch.id === sceneOf(c, sceneId)?.chapterId);
export const puzzlesOfChapter = (c: Campaign, chapterId: string) =>
  c.puzzles.filter(p => sceneOf(c, p.sceneId)?.chapterId === chapterId);
export const chapterOfFinal = (c: Campaign, finalId: string) => c.chapters.find(ch => ch.finalCase.id === finalId);

export function chapterMax(c: Campaign, chapterId: string): number {
  return puzzlesOfChapter(c, chapterId).length * PUZZLE_MAX + FINAL_MAX;
}
export function maxScore(c: Campaign): number {
  return c.chapters.reduce((sum, ch) => sum + chapterMax(c, ch.id), 0);
}

/** Első próbálkozás: teljes pont; második: fele (felfelé kerekítve); később 0. Tippenként külön levonás (HINT_PENALTY). */
export function pointsForAttempt(max: number, attempt: number): number {
  if (attempt <= 1) return max;
  if (attempt === 2) return Math.ceil(max / 2);
  return 0;
}

export const emptyProgress = (): PuzzleProgress => ({
  stage: 'decision', decisionAttempts: 0, evidenceAttempts: 0, hintsUsed: 0, decisionPoints: 0, evidencePoints: 0
});

export function newGame(c: Campaign, now = Date.now()): SaveState {
  const puzzles: Record<string, PuzzleProgress> = {};
  c.puzzles.forEach(p => { puzzles[p.id] = emptyProgress(); });
  const finals: Record<string, PuzzleProgress> = {};
  c.chapters.forEach(ch => { finals[ch.id] = emptyProgress(); });
  const start = c.chapters[0].startSceneId;
  return {
    schemaVersion: 2,
    campaignId: c.id,
    campaignVersion: c.version,
    startedAt: now,
    briefingSeen: false,
    currentSceneId: start,
    evidenceIds: [],
    talkedWitnessIds: [],
    visitedSceneIds: [],
    puzzles,
    finals,
    finished: false,
    reducedMotion: false,
    journal: []
  };
}

export const isSolved = (s: SaveState, puzzleId: string) => s.puzzles[puzzleId]?.stage === 'done';
export const isChapterDone = (s: SaveState, chapterId: string) => s.finals[chapterId]?.stage === 'done';

export function isSceneOpen(s: SaveState, scene: Scene): boolean {
  return scene.requires.every(id => isSolved(s, id));
}

export function puzzleStatus(s: SaveState, p: Puzzle): PuzzleStatus {
  const pr = s.puzzles[p.id];
  if (pr.stage === 'done') return 'solved';
  const ok = p.requiresEvidence.every(e => s.evidenceIds.includes(e)) && p.requiresPuzzles.every(id => isSolved(s, id));
  if (!ok) return 'locked';
  if (pr.decisionAttempts > 0 || pr.evidenceAttempts > 0 || pr.hintsUsed > 0 || pr.stage === 'evidence') return 'inProgress';
  return 'available';
}

export function missingRequirements(s: SaveState, p: Puzzle, c: Campaign): string[] {
  const ev = p.requiresEvidence.filter(e => !s.evidenceIds.includes(e)).map(e => c.evidence.find(x => x.id === e)?.title ?? e);
  const pz = p.requiresPuzzles.filter(id => !isSolved(s, id)).map(id => c.puzzles.find(x => x.id === id)?.title ?? id);
  return [...ev.map(x => t('bizonyíték: {t}', { t: x })), ...pz.map(x => t('előző feladvány: {t}', { t: x }))];
}

export function finalOpen(s: SaveState, c: Campaign, chapterId: string): boolean {
  return puzzlesOfChapter(c, chapterId).every(p => isSolved(s, p.id));
}

export type DecisionAnswer = string | string[] | Record<string, string>;

export function checkDecision(p: Puzzle, answer: DecisionAnswer): boolean {
  if (isSealed(p.solution)) return seal(p.id, canon(answer)) === sealedValue(p.solution);   // diákváltozat
  if (p.type === 'choice') return answer === p.solution;
  if (p.type === 'order') {
    return Array.isArray(answer) && answer.length === p.solution.length && answer.every((id, i) => id === p.solution[i]);
  }
  if (typeof answer !== 'object' || Array.isArray(answer)) return false;
  return Object.entries(p.solution).every(([l, r]) => answer[l] === r)
    && Object.keys(answer).every(l => l in p.solution);
}

export const evidenceCountOf = (p: Puzzle) => p.evidenceCount ?? 1;

export function checkEvidence(p: Puzzle, ids: string[]): boolean {
  const uniq = Array.from(new Set(ids));
  if (uniq.length !== ids.length || uniq.length !== evidenceCountOf(p)) return false;
  const key = isSealed(p.evidenceAccepted) ? (id: string) => seal(evSalt(p.id), id) : (id: string) => id;
  const mine = uniq.map(key);
  if (!(p.evidenceMustInclude ?? []).every(id => mine.includes(id))) return false;
  return mine.every(id => p.evidenceAccepted.includes(id));
}

export function checkFinalEvidence(f: FinalCase, ids: string[]): boolean {
  const uniq = Array.from(new Set(ids));
  if (uniq.length !== f.evidenceCount || uniq.length !== ids.length) return false;
  const key = isSealed(f.evidenceMustInclude) ? (id: string) => seal(evSalt(f.id), id) : (id: string) => id;
  const mine = uniq.map(key);
  if (!f.evidenceMustInclude.every(id => mine.includes(id))) return false;
  return mine.every(id => f.evidenceMustInclude.includes(id) || f.evidenceAlsoRelevant.includes(id));
}

/** A záró ügy hamis bejegyzése-e (nyílt és lepecsételt tartalommal is). */
export const isFalseStatement = (f: FinalCase, statementId: string) =>
  isSealed(f.falseStatementId) ? seal(finalSalt(f.id), statementId) === f.falseStatementId : statementId === f.falseStatementId;

// ---------------- Állapotátmenetek ----------------

export type Action =
  | { type: 'SEE_BRIEFING' }
  | { type: 'GO_SCENE'; sceneId: string }
  | { type: 'TALK'; witnessId: string }
  | { type: 'COLLECT'; evidenceId: string }
  | { type: 'HINT'; target: string }
  | { type: 'OPEN'; target: string }
  | { type: 'DECIDE'; puzzleId: string; answer: DecisionAnswer }
  | { type: 'ATTACH'; puzzleId: string; evidenceIds: string[] }
  | { type: 'FINAL_DECIDE'; chapterId: string; statementId: string }
  | { type: 'FINAL_ATTACH'; chapterId: string; evidenceIds: string[] }
  | { type: 'SET_REDUCED_MOTION'; value: boolean }
  | { type: 'RESTART' };

const log = (s: SaveState, text: string, now: number): SaveState => ({ ...s, journal: [...s.journal, { at: now, text }] });

function collect(s: SaveState, c: Campaign, evidenceId: string, now: number): SaveState {
  if (s.evidenceIds.includes(evidenceId)) return s;
  const ev = c.evidence.find(e => e.id === evidenceId);
  if (!ev) return s;
  return log({ ...s, evidenceIds: [...s.evidenceIds, evidenceId] }, t('Új bizonyíték: {t}.', { t: ev.title }), now);
}

const setFinal = (s: SaveState, chapterId: string, pr: PuzzleProgress): SaveState => ({ ...s, finals: { ...s.finals, [chapterId]: pr } });

export function reduce(c: Campaign, s: SaveState, a: Action, now = Date.now()): SaveState {
  switch (a.type) {
    case 'SEE_BRIEFING':
      return s.briefingSeen ? s : log({ ...s, briefingSeen: true }, t('Éva eligazítása: a holnap nyíló kiállítás feliratai összekeveredtek, és a katalógusban egy hamis bejegyzés van.'), now);

    case 'GO_SCENE': {
      const scene = sceneOf(c, a.sceneId);
      if (!scene || !isSceneOpen(s, scene)) return s;
      const first = !s.visitedSceneIds.includes(scene.id);
      const next = { ...s, currentSceneId: scene.id, visitedSceneIds: first ? [...s.visitedSceneIds, scene.id] : s.visitedSceneIds };
      return first ? log(next, t('Megérkeztél: {t} ({e}).', { t: scene.title, e: scene.eraLabel }), now) : next;
    }

    case 'TALK': {
      const w = c.witnesses.find(x => x.id === a.witnessId);
      if (!w) return s;
      let next = s;
      if (!s.talkedWitnessIds.includes(w.id)) {
        next = log({ ...s, talkedWitnessIds: [...s.talkedWitnessIds, w.id] }, t('Meghallgattad: {n} ({r}).', { n: w.name, r: w.role }), now);
      }
      if (w.givesEvidence) next = collect(next, c, w.givesEvidence, now);
      for (const scene of c.scenes) {
        if (!scene.allWitnessesEvidence) continue;
        const ids = scene.hotspots.flatMap(h => (h.action.type === 'witness' ? [h.action.witnessId] : []));
        if (ids.length && ids.every(id => next.talkedWitnessIds.includes(id))) next = collect(next, c, scene.allWitnessesEvidence, now);
      }
      return next;
    }

    case 'COLLECT':
      return collect(s, c, a.evidenceId, now);

    case 'OPEN': {
      const ch = chapterOfFinal(c, a.target);
      if (ch) {
        const f = s.finals[ch.id];
        if (f.openedAt || !finalOpen(s, c, ch.id)) return s;
        return setFinal(s, ch.id, { ...f, openedAt: now });
      }
      const p = c.puzzles.find(x => x.id === a.target);
      if (!p) return s;
      const pr = s.puzzles[p.id];
      if (pr.openedAt || puzzleStatus(s, p) === 'locked') return s;
      return { ...s, puzzles: { ...s.puzzles, [p.id]: { ...pr, openedAt: now } } };
    }

    case 'HINT': {
      const ch = chapterOfFinal(c, a.target);
      if (ch) {
        const f = s.finals[ch.id];
        if (f.hintsUsed >= 2 || f.stage === 'done') return s;
        return setFinal(s, ch.id, { ...f, hintsUsed: f.hintsUsed + 1 });
      }
      const pr = s.puzzles[a.target];
      if (!pr || pr.hintsUsed >= 2 || pr.stage === 'done') return s;
      return { ...s, puzzles: { ...s.puzzles, [a.target]: { ...pr, hintsUsed: pr.hintsUsed + 1 } } };
    }

    case 'DECIDE': {
      const p = c.puzzles.find(x => x.id === a.puzzleId);
      if (!p) return s;
      const pr = s.puzzles[p.id];
      if (pr.stage !== 'decision' || puzzleStatus(s, p) === 'locked') return s;
      const attempt = pr.decisionAttempts + 1;
      if (checkDecision(p, a.answer)) {
        return log({ ...s, puzzles: { ...s.puzzles, [p.id]: { ...pr, stage: 'evidence', decisionAttempts: attempt, decisionPoints: pointsForAttempt(POINTS.puzzleDecision, attempt), lastFeedback: undefined } } },
          t('{t}: helyes döntés. Most támaszd alá bizonyítékkal!', { t: p.title }), now);
      }
      return { ...s, puzzles: { ...s.puzzles, [p.id]: { ...pr, decisionAttempts: attempt, lastFeedback: p.wrongFeedback } } };
    }

    case 'ATTACH': {
      const p = c.puzzles.find(x => x.id === a.puzzleId);
      if (!p) return s;
      const pr = s.puzzles[p.id];
      if (pr.stage !== 'evidence' || !a.evidenceIds.length || !a.evidenceIds.every(id => s.evidenceIds.includes(id))) return s;
      const attempt = pr.evidenceAttempts + 1;
      if (checkEvidence(p, a.evidenceIds)) {
        return log({ ...s, puzzles: { ...s.puzzles, [p.id]: { ...pr, stage: 'done', evidenceAttempts: attempt, evidencePoints: pointsForAttempt(POINTS.puzzleEvidence, attempt), solvedAt: now, lastFeedback: undefined } } },
          t('Megoldva: {t}.', { t: p.title }), now);
      }
      return { ...s, puzzles: { ...s.puzzles, [p.id]: { ...pr, evidenceAttempts: attempt, lastFeedback: p.evidenceWrongFeedback } } };
    }

    case 'FINAL_DECIDE': {
      const ch = c.chapters.find(x => x.id === a.chapterId);
      if (!ch) return s;
      const f = s.finals[ch.id];
      if (!finalOpen(s, c, ch.id) || f.stage !== 'decision') return s;
      const attempt = f.decisionAttempts + 1;
      if (isFalseStatement(ch.finalCase, a.statementId)) {
        return log(setFinal(s, ch.id, { ...f, stage: 'evidence', decisionAttempts: attempt, decisionPoints: pointsForAttempt(POINTS.finalDecision, attempt), lastFeedback: undefined }),
          t('{t}: a hamis bejegyzést azonosítottad.', { t: ch.title }), now);
      }
      return setFinal(s, ch.id, { ...f, decisionAttempts: attempt, lastFeedback: ch.finalCase.wrongFeedback });
    }

    case 'FINAL_ATTACH': {
      const ch = c.chapters.find(x => x.id === a.chapterId);
      if (!ch) return s;
      const f = s.finals[ch.id];
      if (f.stage !== 'evidence') return s;
      if (!a.evidenceIds.every(id => s.evidenceIds.includes(id))) return s;
      const attempt = f.evidenceAttempts + 1;
      if (checkFinalEvidence(ch.finalCase, a.evidenceIds)) {
        let next = log(setFinal(s, ch.id, { ...f, stage: 'done', evidenceAttempts: attempt, evidencePoints: pointsForAttempt(POINTS.finalEvidence, attempt), solvedAt: now, lastFeedback: undefined }),
          t('{t}: az ügy lezárva, a hiteles bejegyzés visszaállítva.', { t: ch.title }), now);
        if (c.chapters.every(x => next.finals[x.id].stage === 'done')) next = { ...next, finished: true, finishedAt: now };
        return next;
      }
      return setFinal(s, ch.id, { ...f, evidenceAttempts: attempt, lastFeedback: ch.finalCase.evidenceWrongFeedback });
    }

    case 'SET_REDUCED_MOTION':
      return { ...s, reducedMotion: a.value };

    case 'RESTART': {
      const fresh = newGame(c, now);
      return { ...fresh, reducedMotion: s.reducedMotion };
    }
  }
}

// ---------------- Értékelés ----------------

export interface ChapterAssessment {
  chapter: Chapter;
  score: number;
  max: number;
  solvedCount: number;
  total: number;
  independentCount: number;
  done: boolean;
  byTopic: { topic: string; score: number; max: number }[];
}

export interface Assessment {
  score: number;
  max: number;
  solvedCount: number;
  total: number;
  independentCount: number;
  totalHints: number;
  wrongAttempts: number;
  chapters: ChapterAssessment[];
}

export function wrongOf(pr: PuzzleProgress): number {
  return Math.max(0, pr.decisionAttempts - (pr.stage !== 'decision' ? 1 : 0)) + Math.max(0, pr.evidenceAttempts - (pr.stage === 'done' ? 1 : 0));
}

export function assess(c: Campaign, s: SaveState): Assessment {
  let hints = 0, wrong = 0;
  const chapters = c.chapters.map(ch => {
    const topics = new Map<string, { score: number; max: number }>();
    let score = 0, solved = 0, independent = 0;
    const ps = puzzlesOfChapter(c, ch.id);
    for (const p of ps) {
      const pr = s.puzzles[p.id];
      const pts = puzzleScore(pr);
      score += pts; hints += pr.hintsUsed; wrong += wrongOf(pr);
      if (pr.stage === 'done') { solved++; if (pr.hintsUsed === 0) independent++; }
      const tp = topics.get(p.topic) ?? { score: 0, max: 0 };
      tp.score += pts; tp.max += PUZZLE_MAX;
      topics.set(p.topic, tp);
    }
    const f = s.finals[ch.id];
    score += finalScore(f); hints += f.hintsUsed; wrong += wrongOf(f);
    if (f.stage === 'done') { solved++; if (f.hintsUsed === 0) independent++; }
    const ft = topics.get('Összegző következtetés') ?? { score: 0, max: 0 };
    ft.score += finalScore(f); ft.max += FINAL_MAX;
    topics.set('Összegző következtetés', ft);
    return {
      chapter: ch, score, max: chapterMax(c, ch.id), solvedCount: solved, total: ps.length + 1, independentCount: independent,
      done: f.stage === 'done', byTopic: Array.from(topics.entries()).map(([topic, v]) => ({ topic, ...v }))
    };
  });
  return {
    score: chapters.reduce((a, x) => a + x.score, 0),
    max: maxScore(c),
    solvedCount: chapters.reduce((a, x) => a + x.solvedCount, 0),
    total: chapters.reduce((a, x) => a + x.total, 0),
    independentCount: chapters.reduce((a, x) => a + x.independentCount, 0),
    totalHints: hints,
    wrongAttempts: wrong,
    chapters
  };
}

/** Haladás: megoldott feladványok + lezárt fejezetek aránya */
export function progress(c: Campaign, s: SaveState): { done: number; total: number } {
  const done = c.puzzles.filter(p => isSolved(s, p.id)).length + c.chapters.filter(ch => isChapterDone(s, ch.id)).length;
  return { done, total: c.puzzles.length + c.chapters.length };
}

/** Ügyenkénti játékidő percben (megnyitástól megoldásig), egy tizedesre kerekítve */
export function durations(c: Campaign, s: SaveState): { id: string; title: string; minutes: number | null }[] {
  const m = (pr: PuzzleProgress) => (pr.openedAt && pr.solvedAt ? Math.round((pr.solvedAt - pr.openedAt) / 6000) / 10 : null);
  return [
    ...c.puzzles.map(p => ({ id: p.id, title: p.title, minutes: m(s.puzzles[p.id]) })),
    ...c.chapters.map(ch => ({ id: ch.finalCase.id, title: ch.finalCase.title, minutes: m(s.finals[ch.id]) }))
  ];
}

export function totalMinutes(s: SaveState, now = Date.now()): number {
  return Math.round(((s.finishedAt ?? now) - s.startedAt) / 6000) / 10;
}
