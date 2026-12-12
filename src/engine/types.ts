// TEMPUS – tartalmi és állapottípusok (GDD 1.1, 08. fejezet)

export type BookId = 'TK';

export interface TextbookRef {
  book: BookId;
  /** Nyomtatott oldalszám vagy oldaltartomány, pl. "39–41" */
  page: string;
}

export interface Source {
  id: string;
  title: string;
  url?: string;
  rights: string;
  note?: string;
}

export interface Evidence {
  id: string;
  title: string;
  short: string;
  text: string;
  sourceId: string;
  /** true = játékbeli rekonstrukció (fiktív), false = tankönyvi tartalom összefoglalója */
  fictional: boolean;
  textbookRefs?: TextbookRef[];
}

export interface Witness {
  id: string;
  name: string;
  role: string;
  portrait: string;
  lines: string[];
  fictional: true;
  /** Bizonyíték, amelyet a beszélgetés átad */
  givesEvidence?: string;
}

export type HotspotAction =
  | { type: 'witness'; witnessId: string }
  | { type: 'evidence'; evidenceId: string; description: string }
  | { type: 'look'; description: string }
  | { type: 'puzzle'; puzzleId: string };

export interface Hotspot {
  id: string;
  /** Normalizált koordináták (0–100, a jelenetkép szélességéhez/magasságához képest) */
  x: number;
  y: number;
  label: string;
  action: HotspotAction;
}

export interface Scene {
  id: string;
  chapterId: string;
  title: string;
  eraLabel: string;
  /** Színvilág: 'talpra' | 'jobbra' | 'archive' – a CSS era-<érték> osztályt adja (a TEMPUS-motor közös témái) */
  era: string;
  image: string;
  /** Generált háttérkép (webp); ilyenkor az image csak az átlátszó fény- és felirat-réteg */
  background?: string;
  imageAlt: string;
  intro: string;
  hotspots: Hotspot[];
  /** A jelenet megnyitásához szükséges megoldott feladványok */
  requires: string[];
  /** Bizonyíték, amely akkor jár, ha a jelenet összes tanújával beszélt a játékos */
  allWitnessesEvidence?: string;
  /** Ha meg van adva, ebben a jelenetben zárható le a fejezet */
  closesChapter?: boolean;
}

export interface Choice {
  id: string;
  text: string;
  /** Fénykép a válaszhoz (képfelismerő feladatok); „assets/photos/…” alakú útvonal */
  image?: string;
}

interface PuzzleBase {
  id: string;
  sceneId: string;
  title: string;
  prompt: string;
  topic: string;
  /** A feladvány megnyitásához szükséges bizonyítékok */
  requiresEvidence: string[];
  /** A feladvány megnyitásához szükséges korábbi feladványok */
  requiresPuzzles: string[];
  evidencePrompt: string;
  /** Elfogadott alátámasztó bizonyítékok: a kiválasztottaknak mind ezek közül kell lenniük */
  evidenceAccepted: string[];
  /** Hány bizonyítékot kell kiválasztani (alapértelmezés: 1) */
  evidenceCount?: number;
  /** Ezeknek feltétlenül szerepelniük kell a kiválasztottak között */
  evidenceMustInclude?: string[];
  wrongFeedback: string;
  evidenceWrongFeedback: string;
  hints: [string, string];
  explanation: string;
  textbookRefs: TextbookRef[];
}

/** Egy helyes válasz kiválasztása */
export interface ChoicePuzzle extends PuzzleBase {
  type: 'choice';
  choices: Choice[];
  solution: string;
}

/** Párosítás: minden bal oldali elemhez más jobb oldali elem tartozik (a jobb oldalon lehet felesleges) */
export interface MatchPuzzle extends PuzzleBase {
  type: 'match';
  left: Choice[];
  right: Choice[];
  /** bal oldali azonosító → jobb oldali azonosító */
  solution: Record<string, string>;
}

/** Besorolás: minden elemet egy kategóriába kell sorolni (egy kategóriába több elem is kerülhet) */
export interface ClassifyPuzzle extends PuzzleBase {
  type: 'classify';
  items: Choice[];
  categories: Choice[];
  /** elem azonosító → kategória azonosító */
  solution: Record<string, string>;
}

/** Időrend vagy ok-okozati sor: az elemeket sorba kell állítani */
export interface OrderPuzzle extends PuzzleBase {
  type: 'order';
  items: Choice[];
  /** a helyes sorrend az elemazonosítókkal */
  solution: string[];
  /** a sorrend jellege a felületen, pl. „időrend” vagy „ok-okozati lánc” */
  orderLabel: string;
}

export interface MapMarker {
  id: string;
  label: string;
  lon: number;
  lat: number;
  /** A térképkép szélességéhez/magasságához viszonyított helyzet (0–100), a scripts/make_maps.mjs számolja */
  x: number;
  y: number;
}

/** Térképes topográfia: minden helynévhez egy számozott pontot kell rendelni (felesleges pontok is vannak) */
export interface MapPuzzle extends PuzzleBase {
  type: 'map';
  map: string;
  mapId: string;
  markers: MapMarker[];
  items: Choice[];
  /** helynév azonosító → pont azonosító */
  solution: Record<string, string>;
}

export type Puzzle = ChoicePuzzle | MatchPuzzle | ClassifyPuzzle | OrderPuzzle | MapPuzzle;

export interface FinalCase {
  id: string;
  title: string;
  prompt: string;
  statements: Choice[];
  falseStatementId: string;
  evidencePrompt: string;
  /** Pontosan ennyi bizonyítékot kell kiválasztani */
  evidenceCount: number;
  /** Minden itt felsorolt bizonyítéknak szerepelnie kell */
  evidenceMustInclude: string[];
  /** A többi kiválasztott bizonyítéknak ezek közül kell lennie */
  evidenceAlsoRelevant: string[];
  wrongFeedback: string;
  evidenceWrongFeedback: string;
  hints: [string, string];
  explanation: string;
  correctedRecord: string;
  textbookRefs: TextbookRef[];
}

export interface Chapter {
  id: string;
  title: string;
  eraLabel: string;
  gateText: string;
  /** a fejezet első jelenete (ide visz az időkapu) */
  startSceneId: string;
  /** Fejezetpecsét felirata (pl. KDT) */
  seal: string;
  finalCase: FinalCase;
}

export interface Campaign {
  id: string;
  version: string;
  title: string;
  subtitle: string;
  briefing: { speaker: string; portrait: string; lines: string[] };
  chapters: Chapter[];
  scenes: Scene[];
  witnesses: Witness[];
  puzzles: Puzzle[];
  evidence: Evidence[];
  sources: Source[];
}

// ---------------- Állapot ----------------

export type PuzzleStatus = 'locked' | 'available' | 'inProgress' | 'solved';
export type Stage = 'decision' | 'evidence' | 'done';

export interface PuzzleProgress {
  stage: Stage;
  decisionAttempts: number;
  evidenceAttempts: number;
  hintsUsed: number;
  decisionPoints: number;
  evidencePoints: number;
  /** Első megnyitás és megoldás ideje (ms) – a pilot játékidő-méréséhez */
  openedAt?: number;
  solvedAt?: number;
  /** Az utolsó hibás válasz után megjelenő célzott visszajelzés */
  lastFeedback?: string;
}

export interface JournalEntry {
  at: number;
  text: string;
}

export interface SaveState {
  schemaVersion: 2;
  campaignId: string;
  campaignVersion: string;
  startedAt: number;
  briefingSeen: boolean;
  currentSceneId: string;
  evidenceIds: string[];
  talkedWitnessIds: string[];
  visitedSceneIds: string[];
  puzzles: Record<string, PuzzleProgress>;
  /** fejezetenkénti záró ügy állapota */
  finals: Record<string, PuzzleProgress>;
  /** minden fejezet lezárva */
  finished: boolean;
  finishedAt?: number;
  reducedMotion: boolean;
  journal: JournalEntry[];
}
