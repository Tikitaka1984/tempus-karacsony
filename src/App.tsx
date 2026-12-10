import { STUDENT } from './engine/mode';
import { useEffect, useRef, useState } from 'react';
import { campaign as c, contentErrors } from './engine/content';
import { isChapterDone, progress } from './engine/rules';
import type { Hotspot } from './engine/types';
import { useGame } from './state/useGame';
import { useMediaQuery } from './state/useMediaQuery';
import { asset } from './engine/assets';
import { SceneView } from './components/SceneView';
import { Panel, type Selection } from './components/Panel';
import { Drawer, type DrawerKind } from './components/Drawers';
import { Results } from './components/Results';
import { TeacherView } from './components/TeacherView';
import { IconBook, IconGear, IconLamp, IconMap, IconScroll, Meander } from './components/Icons';
import { Modal } from './components/ui';
import { ReadingPanel, Speak } from './components/Reading';
import { MusicButton, Snow, chime } from './components/Festive';

type View = 'game' | 'results' | 'teacher';

export default function App() {
  const { state: s, dispatch, notice, dismissNotice, saveFailed } = useGame(c);
  const [view, setView] = useState<View>(() => (typeof location !== 'undefined' && location.hash === '#tanar' && !STUDENT ? 'teacher' : 'game'));
  const [sel, setSel] = useState<Selection>(null);
  const [drawer, setDrawer] = useState<DrawerKind>(null);
  const [toast, setToast] = useState<string | null>(null);
  const panelRef = useRef<HTMLDivElement>(null);
  const evCount = useRef(s.evidenceIds.length);
  const compact = useMediaQuery('(max-width: 900px), (max-height: 520px)');
  const reduced = s.reducedMotion || (typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches);

  useEffect(() => {
    if (s.evidenceIds.length > evCount.current) {
      const last = c.evidence.find(e => e.id === s.evidenceIds[s.evidenceIds.length - 1]);
      if (last) setToast(`Új bizonyíték: ${last.title}`);
    }
    evCount.current = s.evidenceIds.length;
  }, [s.evidenceIds]);

  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(null), 4000);
    return () => clearTimeout(t);
  }, [toast]);

  useEffect(() => { setSel(null); }, [s.currentSceneId]);

  // megoldott feladványnál rövid csilingelés (csak ha a zene szól)
  const solvedCount = Object.values(s.puzzles).filter(p => p.stage === 'done').length + Object.values(s.finals).filter(f => f.stage === 'done').length;
  const solvedRef = useRef(solvedCount);
  useEffect(() => { if (solvedCount > solvedRef.current) chime(); solvedRef.current = solvedCount; }, [solvedCount]);

  const sheetOpen = compact && !!sel && view === 'game' && s.briefingSeen;

  useEffect(() => {
    if (!sel || !panelRef.current) return;
    panelRef.current.focus({ preventScroll: true });
    if (sheetOpen) panelRef.current.scrollTop = 0;
  }, [sel, sheetOpen]);

  // Telefonon a felcsúszó panel alatt ne görögjön az oldal; Esc bezárja a panelt.
  useEffect(() => {
    if (!sheetOpen) return;
    const prev = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape' && !document.querySelector('[role="dialog"]')) setSel(null); };
    document.addEventListener('keydown', onKey);
    return () => { document.body.style.overflow = prev; document.removeEventListener('keydown', onKey); };
  }, [sheetOpen]);

  useEffect(() => {
    const onHash = () => setView(location.hash === '#tanar' && !STUDENT ? 'teacher' : 'game');
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);

  if (contentErrors.length) {
    return (
      <main className="page">
        <h1>Hibás tartalomcsomag</h1>
        <p>A játék nem indítható, mert a tartalomcsomag hibás hivatkozásokat tartalmaz:</p>
        <ul>{contentErrors.map(e => <li key={e}>{e}</li>)}</ul>
      </main>
    );
  }

  // újrakezdés után a nyitott panel se maradjon a régi feladványon
  useEffect(() => { if (!s.briefingSeen) setSel(null); }, [s.briefingSeen]);
  const openTeacher = () => { setDrawer(null); history.replaceState(null, '', '#tanar'); setView('teacher'); };
  const backToGame = () => { history.replaceState(null, '', location.pathname + location.search); setView('game'); };

  if (view === 'teacher' && !STUDENT) return <TeacherView c={c} s={s} onBack={backToGame} />;
  if (view === 'results') return <Results c={c} s={s} onBack={() => setView('game')} onRestart={() => { dispatch({ type: 'RESTART' }); setView('game'); }} />;

  if (!s.briefingSeen) {
    return (
      <main className={`briefing${reduced ? ' reduced' : ''}`} data-testid="briefing">
        <div className="briefing-bg" aria-hidden="true" style={{ backgroundImage: `url(${asset('assets/scenes/kiallitas.svg')})` }} />
        <Snow reduced={reduced} count={40} />
        <div className="briefing-card">
          <p className="eyebrow">TEMPUS • karácsonyi különkiadás • osztályfőnöki óra</p>
          <h1 className="logo">{c.title}</h1>
          <p className="subtitle">{c.subtitle}</p>
          <div className="music-row"><MusicButton /><span className="small muted">Halk zenedoboz-zene: „Csendes éj” és „Jingle Bells”</span></div>
          <Meander />
          {notice && <p className="warn-box" role="status">{notice} <button className="btn-ghost" onClick={dismissNotice}>Rendben</button></p>}
          <div className="speaker">
            <img src={asset(c.briefing.portrait)} alt={`${c.briefing.speaker.split(',')[0]} portréja`} width={112} height={112} />
            <div>
              <h2>{c.briefing.speaker.split(',')[0]}</h2>
              <p className="muted small">{c.briefing.speaker.split(',').slice(1).join(',').trim()}</p>
            </div>
          </div>
          <button type="button" className="btn-secondary reading-cta" onClick={() => setDrawer('reading')}>
            <span className="aa" aria-hidden="true">Aa</span> Olvasássegítő (diszlexia): betűtípus, méret, háttér, felolvasás
          </button>
          <div className="bubbles">{c.briefing.lines.map((l, i) => <p key={i} className="bubble">{l}</p>)}</div>
          <Speak text={c.briefing.lines} label="Az eligazítás felolvasása" />
          <h2 className="gate-title">Indulás</h2>
          <div className="gates">
            {c.chapters.map(ch => (
              <button key={ch.id} className={`gate-card gate-${ch.id}`} onClick={() => { dispatch({ type: 'SEE_BRIEFING' }); dispatch({ type: 'GO_SCENE', sceneId: ch.startSceneId }); }}>
                <span className="gate-name">{ch.title}</span>
                <span className="gate-era">{ch.eraLabel}</span>
                <span className="gate-text">{ch.gateText}</span>
              </button>
            ))}
          </div>
          {!STUDENT && <p className="small muted"><a href="#tanar">Tanári nézet (megoldókulcs)</a></p>}
        </div>
        {drawer === 'reading' && <Modal title="Olvasássegítő" onClose={() => setDrawer(null)}><ReadingPanel /></Modal>}
      </main>
    );
  }

  const scene = c.scenes.find(x => x.id === s.currentSceneId)!;
  const pg = progress(c, s);

  const onHotspot = (h: Hotspot) => {
    const a = h.action;
    if (a.type === 'witness') { dispatch({ type: 'TALK', witnessId: a.witnessId }); setSel({ kind: 'witness', id: a.witnessId }); }
    else if (a.type === 'evidence') { dispatch({ type: 'COLLECT', evidenceId: a.evidenceId }); setSel({ kind: 'evidence', id: a.evidenceId, description: a.description }); }
    else if (a.type === 'look') setSel({ kind: 'look', label: h.label, text: a.description });
    else setSel({ kind: 'puzzle', id: a.puzzleId });
  };

  return (
    <div className={`app era-${scene.era}${reduced ? ' reduced' : ''}`}>
      <a className="skip" href="#panel">Ugrás a vizsgálati panelre</a>
      <header className="topbar">
        <span className="brand"><span className="brand-mark" aria-hidden="true" />TEMPUS</span>
        <span className="where"><strong>{scene.title}</strong> <span className="muted">{scene.eraLabel}</span></span>
        <span className="progress" aria-label={`Haladás: ${pg.done} / ${pg.total} feladat`}>
          <span className="bar"><span style={{ width: `${(pg.done / pg.total) * 100}%` }} /></span> {pg.done}/{pg.total}
        </span>
        {c.chapters.some(ch => isChapterDone(s, ch.id)) && <button className="btn-secondary small-btn" onClick={() => setView('results')}>Eredménylap</button>}
        <MusicButton compact />
        <button className="btn-ghost icon-btn aa-btn" onClick={() => setDrawer('reading')} aria-label="Olvasássegítő (diszlexia)" title="Olvasássegítő"><span aria-hidden="true">Aa</span></button>
        <button className="btn-ghost icon-btn" onClick={() => setDrawer('settings')} aria-label="Beállítások"><IconGear /></button>
      </header>
      <Meander className="meander-top" />

      {(notice || saveFailed) && (
        <p className="warn-box" role="status">
          {saveFailed ? 'A mentés ezen az eszközön nem érhető el; a haladás a lap bezárásakor elveszhet.' : notice}
          {notice && <button className="btn-ghost" onClick={dismissNotice}>Rendben</button>}
        </p>
      )}

      <main className="layout">
        <SceneView c={c} scene={scene} s={s} onSelect={onHotspot} reducedMotion={reduced} />
        {sheetOpen && <button className="sheet-backdrop" aria-label="Panel bezárása" onClick={() => setSel(null)} />}
        <div id="panel" ref={panelRef} tabIndex={-1} className={`panel-wrap${sheetOpen ? ' sheet' : ''}`} data-testid="panel">
          {sheetOpen && <span className="sheet-handle" aria-hidden="true" />}
          <Panel c={c} s={s} scene={scene} sel={sel} setSel={setSel} dispatch={dispatch} onResults={() => setView('results')} />
        </div>
      </main>

      <nav className="bottomnav" aria-label="Fő navigáció">
        <button onClick={() => setDrawer('map')}><IconMap /><span>Térkép</span></button>
        <button onClick={() => setDrawer('evidence')}><span className="icon-wrap"><IconScroll /><span className="badge">{s.evidenceIds.length}</span></span><span>Bizonyítéktár</span></button>
        <button onClick={() => setDrawer('journal')}><IconBook /><span>Napló</span></button>
        <button onClick={() => setDrawer('help')}><IconLamp /><span>Segítség</span></button>
      </nav>

      <div className="toast-region" aria-live="polite">{toast && <div className="toast">{toast}</div>}</div>

      <Drawer kind={drawer} c={c} s={s} dispatch={dispatch} onClose={() => setDrawer(null)} onTeacher={openTeacher} onTravel={() => { setDrawer(null); setSel(null); }} />
    </div>
  );
}
