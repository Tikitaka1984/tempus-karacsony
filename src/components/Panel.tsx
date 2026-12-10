import { Speak } from './Reading';
import { t } from '../i18n';
import type { Campaign, SaveState, Scene } from '../engine/types';
import { finalOpen, isSceneOpen, puzzleStatus, type Action } from '../engine/rules';
import { PuzzleView } from './PuzzleView';
import { FinalView } from './FinalView';
import { FictionTag, Refs } from './ui';
import { IconArrow, IconGate, IconLock } from './Icons';
import { asset } from '../engine/assets';

export type Selection =
  | null
  | { kind: 'witness'; id: string }
  | { kind: 'evidence'; id: string; description: string }
  | { kind: 'look'; label: string; text: string }
  | { kind: 'puzzle'; id: string }
  | { kind: 'final'; chapterId: string };

const STATUS_LABEL = { locked: 'zárolt', available: 'elérhető', inProgress: 'folyamatban', solved: 'megoldva' } as const; // t() a megjelenítéskor

interface Props {
  c: Campaign; s: SaveState; scene: Scene; sel: Selection;
  setSel: (s: Selection) => void; dispatch: (a: Action) => void; onResults: () => void;
}

/** „Következő lépés” – hogy a diák ne akadjon el egy tanú vagy tárgy megvizsgálása után. */
function NextStep({ c, s, scene, setSel, dispatch }: Pick<Props, 'c' | 's' | 'scene' | 'setSel' | 'dispatch'>) {
  const puzzles = c.puzzles.filter(p => p.sceneId === scene.id);
  const open = puzzles.filter(p => ['available', 'inProgress'].includes(puzzleStatus(s, p)));
  const allSolved = puzzles.every(p => puzzleStatus(s, p) === 'solved');
  const nextScenes = c.scenes.filter(x => x.id !== scene.id && x.chapterId === scene.chapterId && isSceneOpen(s, x) && !s.visitedSceneIds.includes(x.id));
  let body;
  if (open.length > 0) {
    body = (<>
      <p>{open.length === 1 ? t('Megnyílt egy feladvány:') : t('{n} feladvány vár rád:', { n: open.length })}</p>
      <div className="next-btns">{open.map(p => (
        <button key={p.id} className="btn-primary" onClick={() => setSel({ kind: 'puzzle', id: p.id })} data-testid={`next-${p.id}`}>{p.title} →</button>
      ))}</div>
    </>);
  } else if (allSolved && scene.closesChapter && finalOpen(s, c, scene.chapterId) && s.finals[scene.chapterId].stage !== 'done') {
    body = <button className="btn-primary" onClick={() => setSel({ kind: 'final', chapterId: scene.chapterId })}>{t('Az ügy lezárása →')}</button>;
  } else if (allSolved && nextScenes.length > 0) {
    body = (<>
      <p>{t('A helyszín minden feladványát megoldottad. Új helyszín nyílt meg:')}</p>
      <div className="next-btns">{nextScenes.map(x => (
        <button key={x.id} className="btn-primary" onClick={() => { dispatch({ type: 'GO_SCENE', sceneId: x.id }); setSel(null); }} data-testid={`next-go-${x.id}`}><IconGate /> {t('Ugrás: {t}', { t: x.title })}</button>
      ))}</div>
    </>);
  } else if (allSolved) {
    body = <p>{t('A helyszín minden feladványát megoldottad. A helyszín panelján átléphetsz a kurátor irodájába.')}</p>;
  } else {
    body = <p>{t('Vizsgáld meg a helyszín többi elemét (a kép alatti gombsor), hogy megszerezd a feladványokhoz szükséges bizonyítékokat.')}</p>;
  }
  return (
    <section className="next-step" aria-label={t('Következő lépés')}>
      <h4>{t('Következő lépés')}</h4>
      {body}
      <button className="btn-ghost link-btn" onClick={() => setSel(null)}>{t('A helyszín áttekintése')}</button>
    </section>
  );
}

export function Panel({ c, s, scene, sel, setSel, dispatch, onResults }: Props) {
  const back = <button className="btn-ghost back" onClick={() => setSel(null)}><IconArrow /> {t('Vissza a helyszínhez')}</button>;
  const next = <NextStep c={c} s={s} scene={scene} setSel={setSel} dispatch={dispatch} />;

  if (sel?.kind === 'witness') {
    const w = c.witnesses.find(x => x.id === sel.id)!;
    return (
      <aside className="panel" aria-label={t('Vizsgálati panel')}>
        {back}
        <div className="speaker">
          <img src={asset(w.portrait)} alt={t('{name} portréja', { name: w.name })} width={112} height={112} />
          <div><h3>{w.name}</h3><p className="muted small">{w.role}</p><FictionTag fictional /></div>
        </div>
        <Speak text={[`${w.name}, ${w.role}.`, ...w.lines]} label={t('A tanú szavainak felolvasása')} />
        <div className="bubbles">{w.lines.map((l, i) => <p key={i} className="bubble">{l}</p>)}</div>
        {w.givesEvidence && <p className="small muted">{t('A tanú átadott egy tárgyat: megtalálod a Bizonyítéktárban.')}</p>}
        {next}
      </aside>
    );
  }

  if (sel?.kind === 'evidence') {
    const e = c.evidence.find(x => x.id === sel.id)!;
    return (
      <aside className="panel" aria-label={t('Vizsgálati panel')}>
        {back}
        <p>{sel.description} <Speak text={sel.description} /></p>
        <article className="evidence-card">
          <h3>{e.title}</h3>
          <FictionTag fictional={e.fictional} />
          <p>{e.text}</p>
          <Speak text={[e.title, e.text]} label={t('A bizonyíték felolvasása')} />
          <Refs refs={e.textbookRefs} />
        </article>
        <p className="small muted">{t('A bizonyíték bekerült a Bizonyítéktárba.')}</p>
        {next}
      </aside>
    );
  }

  if (sel?.kind === 'look') {
    return (
      <aside className="panel" aria-label={t('Vizsgálati panel')}>
        {back}
        <h3>{sel.label}</h3>
        <p>{sel.text} <Speak text={sel.text} /></p>
        {next}
      </aside>
    );
  }

  if (sel?.kind === 'puzzle') {
    const p = c.puzzles.find(x => x.id === sel.id)!;
    return <aside className="panel" aria-label={t('Vizsgálati panel')}>{back}<PuzzleView key={p.id} c={c} s={s} p={p} dispatch={dispatch} />{s.puzzles[p.id].stage === 'done' && next}</aside>;
  }

  if (sel?.kind === 'final') {
    const ch = c.chapters.find(x => x.id === sel.chapterId)!;
    return <aside className="panel" aria-label={t('Vizsgálati panel')}>{back}<FinalView key={ch.id} c={c} ch={ch} s={s} dispatch={dispatch} onResults={onResults} /></aside>;
  }

  const puzzles = c.puzzles.filter(p => p.sceneId === scene.id);
  const nextScenes = c.scenes.filter(x => x.id !== scene.id && x.chapterId === scene.chapterId && isSceneOpen(s, x));
  const otherGates = c.chapters.filter(ch => ch.id !== scene.chapterId);
  return (
    <aside className="panel" aria-label={t('Vizsgálati panel')}>
      <p className="eyebrow">{scene.eraLabel}</p>
      <h2 className="scene-title">{scene.title}</h2>
      <p>{scene.intro}</p>
      <Speak text={[scene.title, scene.intro]} label={t('A helyszín leírásának felolvasása')} />
      {puzzles.length > 0 && (
        <>
          <h3>{t('Nyomozási feladatok')}</h3>
          <ul className="task-list">
            {puzzles.map(p => {
              const st = puzzleStatus(s, p);
              return (
                <li key={p.id}>
                  <button className={`task task-${st}`} onClick={() => setSel({ kind: 'puzzle', id: p.id })} data-testid={`task-${p.id}`}>
                    <span className="task-title">{st === 'locked' && <IconLock />}{p.title}</span><span className="task-status">{t(STATUS_LABEL[st])}</span>
                  </button>
                </li>
              );
            })}
          </ul>
          <p className="small muted">{t('A feladványok a szükséges bizonyítékok megszerzése után nyílnak meg.')}</p>
        </>
      )}
      {scene.closesChapter && (
        <button className="btn-primary" onClick={() => setSel({ kind: 'final', chapterId: scene.chapterId })} disabled={!finalOpen(s, c, scene.chapterId)} data-testid="open-final">
          {s.finals[scene.chapterId].stage === 'done' ? t('A lezárt ügy megtekintése') : t('Az ügy lezárása')}
        </button>
      )}
      {nextScenes.length > 0 && (
        <>
          <h3>{t('Továbblépés')}</h3>
          <div className="gate">
            {nextScenes.map(x => (
              <button key={x.id} className="btn-secondary" onClick={() => { dispatch({ type: 'GO_SCENE', sceneId: x.id }); setSel(null); }} data-testid={`go-${x.id}`}>
                <IconGate /> {t('Ugrás: {t}', { t: x.title })}
              </button>
            ))}
          </div>
        </>
      )}
      {otherGates.length > 0 && (
        <p className="small muted gate-note">
          {otherGates.map(ch => (
            <button key={ch.id} className="btn-ghost link-btn" onClick={() => { dispatch({ type: 'GO_SCENE', sceneId: ch.startSceneId }); setSel(null); }} data-testid={`gate-${ch.id}`}>
              {t('Átlépés: {t}', { t: ch.title })}
            </button>
          ))}
        </p>
      )}
    </aside>
  );
}
