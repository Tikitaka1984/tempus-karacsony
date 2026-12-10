import { STUDENT } from '../engine/mode';
import { useState } from 'react';
import { t } from '../i18n';
import { RestartBox } from './ui';
import type { Campaign, PuzzleProgress, SaveState } from '../engine/types';
import { FINAL_MAX, PUZZLE_MAX, assess, puzzlesOfChapter, durations, finalScore, puzzleScore, totalMinutes, wrongOf } from '../engine/rules';
import { campaign as campaignHu, campaignEn } from '../engine/content';
import { getLang } from '../i18n';
/** Az igazolás nyelve a választott felületi nyelv; angolul a fejlécek magyar megfelelője is szerepel, hogy a tanár is olvashassa. */
const L = (hu: string, en: string) => (getLang() === 'en' ? en : hu);
import { makeCode, today } from '../engine/certificate';

export function buildExport(c: Campaign, s: SaveState) {
  const a = assess(c, s);
  const st = loadStudent();
  return {
    jatek: `${c.title} ${c.version}`,
    nev: st.name || undefined,
    osztaly: st.klass || undefined,
    ellenorzoKod: st.name.trim() ? certificateOf(s, st.name).code : undefined,
    exportalva: new Date().toISOString(),
    mindenFejezetLezarva: s.finished,
    pontszam: a.score,
    maximum: a.max,
    fejezetek: a.chapters.map(x => ({ fejezet: x.chapter.title, pontszam: x.score, maximum: x.max, lezarva: x.done, temakorok: x.byTopic })),
    onalloanMegoldott: a.independentCount,
    segitsegekSzama: a.totalHints,
    hibasProbalkozasok: a.wrongAttempts,
    jatekidoPerc: totalMinutes(s),
    ugyenkentiIdoPerc: durations(c, s).map(d => ({ id: d.id, perc: d.minutes })),
    feladvanyok: [
      ...c.puzzles.map(p => ({ id: p.id, cim: p.title, ...s.puzzles[p.id], lastFeedback: undefined })),
      ...c.chapters.map(ch => ({ id: ch.finalCase.id, cim: ch.finalCase.title, ...s.finals[ch.id], lastFeedback: undefined }))
    ]
  };
}

type Downloads = { save: (f: { filename: string; data: string | Blob }) => Promise<unknown> };
type ClaudeHost = { use: (name: string) => Promise<unknown> };

// Claude-artifactban a böngészős letöltés tiltott; ott a platform „downloads” képességét
// használjuk. Önálló HTML-fájlban vagy saját tárhelyen nincs window.claude: marad a sima letöltés.
const host = (globalThis as unknown as { claude?: ClaudeHost }).claude;
const downloadsReady: Promise<Downloads | null> | null =
  host && typeof host.use === 'function' ? host.use('downloads').then(d => (d as Downloads | null) ?? null).catch(() => null) : null;

function browserDownload(filename: string, data: string | Blob) {
  const blob = typeof data === 'string' ? new Blob([data], { type: 'application/json' }) : data;
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/** 'saved' – mentve (vagy átadva a böngészőnek); 'declined' – a felhasználó elutasította / nem sikerült. */
async function saveFile(filename: string, data: string | Blob): Promise<'saved' | 'declined'> {
  const dl = downloadsReady ? await downloadsReady : null;
  if (dl) {
    try { await dl.save({ filename, data }); return 'saved'; } catch { return 'declined'; }
  }
  browserDownload(filename, data);
  return 'saved';
}

export async function downloadExport(c: Campaign, s: SaveState): Promise<'saved' | 'declined'> {
  const filename = `tempus-eredmeny-${new Date().toISOString().slice(0, 10)}.json`;
  return saveFile(filename, JSON.stringify(buildExport(c, s), null, 2));
}

// ---------------- Teljesítési igazolás ----------------

const STUDENT_KEY = 'tempus.student';  // a TEMPUS-játékok közös: a diák nevét elég egyszer beírni
type Student = { name: string; klass: string };
export function loadStudent(): Student {
  try {
    const v = JSON.parse(localStorage.getItem(STUDENT_KEY) ?? 'null');
    if (v && typeof v.name === 'string') return { name: v.name, klass: typeof v.klass === 'string' ? v.klass : '' };
  } catch { /* nincs vagy sérült */ }
  return { name: '', klass: '' };
}
function saveStudent(st: Student) {
  try { localStorage.setItem(STUDENT_KEY, JSON.stringify(st)); } catch { /* nem menthető */ }
}

type Row = { id: string; title: string; status: string; points: number; max: number; hints: number; wrong: number };
const statusHu = (pr: PuzzleProgress) => (pr.stage === 'done' ? L('megoldva', 'solved') : pr.decisionAttempts || pr.evidenceAttempts || pr.hintsUsed ? L('folyamatban', 'in progress') : L('nincs kész', 'not done'));

/** Az igazolás adatai a választott nyelven; az ellenőrző kód nyelvtől független. */
export function certificateOf(s: SaveState, name: string) {
  const c = getLang() === 'en' ? campaignEn : campaignHu;
  const a = assess(c, s);
  const rows: Row[] = [];
  for (const ch of c.chapters) {
    for (const p of puzzlesOfChapter(c, ch.id)) {
      const pr = s.puzzles[p.id];
      rows.push({ id: p.id, title: p.title, status: statusHu(pr), points: puzzleScore(pr), max: PUZZLE_MAX, hints: pr.hintsUsed, wrong: wrongOf(pr) });
    }
    const f = s.finals[ch.id];
    rows.push({ id: ch.finalCase.id, title: ch.finalCase.title, status: statusHu(f), points: finalScore(f), max: FINAL_MAX, hints: f.hintsUsed, wrong: wrongOf(f) });
  }
  const date = today(s.finished && s.finishedAt ? s.finishedAt : Date.now());
  const code = makeCode(name, { finished: s.finished, score: a.score, solved: a.solvedCount, hints: a.totalHints, wrong: a.wrongAttempts, date });
  return { a, rows, date, code, finished: s.finished, title: `${c.title} – ${c.subtitle}`, version: c.version, chapters: a.chapters.map(x => ({ title: x.chapter.title, score: x.score, max: x.max, done: x.done })) };
}

const fmtDate = (ms: number) => new Date(ms).toLocaleDateString(getLang() === 'en' ? 'en-GB' : 'hu-HU', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });

/** PNG-kép az igazolásról (vászonra rajzolva, külső könyvtár nélkül). */
function certificateCanvas(st: Student, cert: ReturnType<typeof certificateOf>, minutes: number): HTMLCanvasElement {
  const W = 1000, rowH = 30, H = 470 + cert.rows.length * rowH;
  const cv = document.createElement('canvas');
  cv.width = W; cv.height = H;
  const g = cv.getContext('2d');
  if (!g) throw new Error('canvas');
  g.fillStyle = '#f5ecd7'; g.fillRect(0, 0, W, H);
  g.strokeStyle = '#8a6a3a'; g.lineWidth = 4; g.strokeRect(16, 16, W - 32, H - 32);
  g.fillStyle = '#2a1c0e';
  const txt = (s: string, x: number, y: number, font: string, align: CanvasTextAlign = 'left') => { g.font = font; g.textAlign = align; g.fillText(s, x, y); };
  txt(L('TELJESÍTÉSI IGAZOLÁS', 'CERTIFICATE OF COMPLETION'), W / 2, 70, 'bold 34px Georgia, serif', 'center');
  txt(`${cert.title} (${cert.version})`, W / 2, 104, '18px Georgia, serif', 'center');
  txt(`${L('Név', 'Name')}: ${st.name}`, 50, 160, 'bold 24px Georgia, serif');
  txt(`${L('Osztály', 'Class')}: ${st.klass || '–'}`, 50, 194, '20px Georgia, serif');
  txt(`${L('Dátum', 'Date')}: ${fmtDate(cert.date)}`, 50, 226, '20px Georgia, serif');
  txt(`${L('Állapot', 'Status')}: ${cert.finished ? L('az ügy lezárva', 'case closed') : L('részeredmény', 'partial result')}`, 50, 258, '20px Georgia, serif');
  txt(`${cert.a.score} / ${cert.a.max} ${L('pont', 'points')}`, W - 50, 166, 'bold 40px Georgia, serif', 'right');
  txt(`${L('Megoldva', 'Solved')}: ${cert.a.solvedCount} / ${cert.a.total} • ${L('segítség', 'hints')}: ${cert.a.totalHints} • ${L('hibás próba', 'wrong attempts')}: ${cert.a.wrongAttempts}`, W - 50, 200, '18px Georgia, serif', 'right');
  txt(`${L('Játékidő', 'Playing time')}: ${minutes} ${L('perc', 'min')}`, W - 50, 228, '18px Georgia, serif', 'right');
  g.fillStyle = '#2a1c0e'; g.fillRect(50, 280, W - 100, 64);
  g.fillStyle = '#f5ecd7';
  txt(L('Ellenőrző kód:', 'Verification code (ellenőrző kód):'), 74, 321, '20px Georgia, serif');
  txt(cert.code, W - 74, 324, 'bold 32px "Courier New", monospace', 'right');
  g.fillStyle = '#2a1c0e';
  let y = 390;
  const head = (s: string, x: number, a: CanvasTextAlign = 'left') => txt(s, x, y, 'bold 17px Georgia, serif', a);
  head(L('Feladat', 'Task'), 50); head(L('Állapot', 'Status'), 640); head(L('Pont', 'Points'), 790, 'right'); head(L('Tipp', 'Hints'), 860, 'right'); head(L('Hibás', 'Wrong'), 950, 'right');
  g.fillRect(50, y + 8, W - 100, 1.5);
  for (const r of cert.rows) {
    y += rowH;
    const f = '16px Georgia, serif';
    txt(`${r.id} • ${r.title}`.slice(0, 64), 50, y, f);
    txt(r.status, 640, y, f); txt(`${r.points}/${r.max}`, 790, y, f, 'right'); txt(String(r.hints), 860, y, f, 'right'); txt(String(r.wrong), 950, y, f, 'right');
  }
  txt(L('Ellenőrzés: tanári nézet → „Teljesítési igazolás ellenőrzése” (név + kód).', 'Teacher check: tanári nézet → „Teljesítési igazolás ellenőrzése” (name + code).'), W / 2, H - 40, 'italic 15px Georgia, serif', 'center');
  return cv;
}
const certificatePng = (st: Student, cert: ReturnType<typeof certificateOf>, minutes: number): Promise<Blob> =>
  new Promise((res, rej) => certificateCanvas(st, cert, minutes).toBlob(b => (b ? res(b) : rej(new Error('png'))), 'image/png'));

function Certificate({ s }: { s: SaveState }) {
  const [st, setSt] = useState<Student>(loadStudent);
  const [msg, setMsg] = useState('');
  const [img, setImg] = useState('');
  const update = (p: Partial<Student>) => { const n = { ...st, ...p }; setSt(n); saveStudent(n); setImg(''); };
  const ready = st.name.trim().length >= 3;
  const cert = ready ? certificateOf(s, st.name.trim()) : null;
  const minutes = Math.max(1, Math.round(totalMinutes(s)));
  return (
    <section className="cert-section" aria-labelledby="cert-h">
      <h2 id="cert-h">{t('Teljesítési igazolás')}</h2>
      <p className="small muted">{t('Írd be a teljes nevedet és az osztályodat. Az igazolást mutasd meg a tanárodnak, vagy mentsd el képként, és töltsd fel.')}</p>
      <div className="cert-form">
        <label>{t('Teljes név')}<input value={st.name} maxLength={60} autoComplete="name" onChange={e => update({ name: e.target.value })} /></label>
        <label>{t('Osztály')}<input value={st.klass} maxLength={12} onChange={e => update({ klass: e.target.value })} /></label>
      </div>
      {!ready && <p className="small muted">{t('Az igazolás a név megadása után jelenik meg.')}</p>}
      {cert && (
        <>
          <article className="certificate" data-testid="certificate" lang={getLang() === 'en' ? 'en' : 'hu'}>
            <header>
              <p className="cert-kicker">{L('TEMPUS • Karácsonyi különkiadás', 'TEMPUS • Christmas special')}</p>
              <h3>{L('Teljesítési igazolás', 'Certificate of completion')}</h3>
              <p className="cert-game">{cert.title} ({cert.version})</p>
            </header>
            <div className="cert-top">
              <dl>
                <div><dt>{L('Név', 'Name')}</dt><dd data-testid="cert-name">{st.name.trim()}</dd></div>
                <div><dt>{L('Osztály', 'Class')}</dt><dd>{st.klass.trim() || '–'}</dd></div>
                <div><dt>{L('Dátum', 'Date')}</dt><dd>{fmtDate(cert.date)}</dd></div>
                <div><dt>{L('Állapot', 'Status')}</dt><dd>{s.finished ? L('az ügy lezárva', 'case closed') : L('részeredmény', 'partial result')}</dd></div>
              </dl>
              <div className="cert-score"><strong>{cert.a.score}</strong> / {cert.a.max} {L('pont', 'points')}
                <span>{L('megoldva', 'solved')} {cert.a.solvedCount} / {cert.a.total} • {L('segítség', 'hints')} {cert.a.totalHints} • {L('hibás próba', 'wrong attempts')} {cert.a.wrongAttempts} • {minutes} {L('perc', 'min')}</span>
              </div>
            </div>
            <p className="cert-code">{L('Ellenőrző kód:', 'Verification code:')} <code data-testid="cert-code">{cert.code}</code></p>
            <table className="cert-table">
              <thead><tr><th scope="col">{L('Feladat', 'Task')}</th><th scope="col">{L('Állapot', 'Status')}</th><th scope="col">{L('Pont', 'Points')}</th><th scope="col">{L('Tipp', 'Hints')}</th><th scope="col">{L('Hibás', 'Wrong')}</th></tr></thead>
              <tbody>{cert.rows.map(r => <tr key={r.id}><td>{r.id} • {r.title}</td><td>{r.status}</td><td>{r.points}/{r.max}</td><td>{r.hints}</td><td>{r.wrong}</td></tr>)}</tbody>
            </table>
            <p className="cert-foot">{L('Ellenőrzés: tanári nézet → „Teljesítési igazolás ellenőrzése” (név + kód).', 'Teacher check: tanári nézet → „Teljesítési igazolás ellenőrzése” (name + code).')}</p>
          </article>
          <div className="row">
            <button className="btn-primary" onClick={() => {
              setMsg('');
              try { setImg(certificateCanvas(st, cert, minutes).toDataURL('image/png')); }
              catch { setMsg(t('A kép nem készült el. Fényképezd le a képernyőt.')); }
            }}>{t('Igazolás képként')}</button>
            <button className="btn-ghost" onClick={async () => {
              setMsg('');
              try {
                const blob = await certificatePng(st, cert, minutes);
                const r = await saveFile(`tempus-igazolas-${normFile(st.name)}.png`, blob);
                if (r !== 'saved') setMsg(t('A letöltés nem sikerült (a Claude-oldalon bejelentkezést kérhet). Használd az „Igazolás képként” gombot.'));
              } catch { setMsg(t('A kép nem készült el. Fényképezd le a képernyőt.')); }
            }}>{t('Letöltés fájlként')}</button>
          </div>
          {img && (
            <figure className="cert-image" data-testid="cert-image">
              <figcaption>
                <strong>{t('Mentsd el ezt a képet, és töltsd fel a Classroomba:')}</strong>
                <span>📱 {t('Telefonon: tartsd nyomva az ujjad a képen → „Kép mentése” / „Hozzáadás a Fotókhoz”. Utána a Classroom alkalmazásban: Hozzáadás → Fájl/Fotó.')}</span>
                <span>💻 {t('Számítógépen: jobb egérgomb a képen → „Kép mentése másként…”.')}</span>
                <span>📸 {t('Ha ez sem megy, készíts képernyőképet – a kód azon is olvasható.')}</span>
              </figcaption>
              <img src={img} alt={t('Teljesítési igazolás – {n}, kód: {c}', { n: st.name.trim(), c: cert.code })} />
              {canShareFiles() && (
                <button className="btn-secondary" onClick={async () => {
                  setMsg('');
                  try {
                    const blob = await certificatePng(st, cert, minutes);
                    const file = new File([blob], `tempus-igazolas-${normFile(st.name)}.png`, { type: 'image/png' });
                    await navigator.share({ files: [file], title: 'TEMPUS – teljesítési igazolás' });
                  } catch (e) {
                    if ((e as Error)?.name !== 'AbortError') setMsg(t('A megosztás itt nem érhető el. Mentsd el a képet hosszan nyomva, vagy készíts képernyőképet.'));
                  }
                }}>{t('Megosztás (Classroom, galéria…)')}</button>
              )}
            </figure>
          )}
          {msg && <p className="export-msg" role="status">{msg}</p>}
        </>
      )}
    </section>
  );
}
/** Telefonos megosztás (Web Share, fájllal) – csak ahol a böngésző támogatja. */
function canShareFiles(): boolean {
  try {
    if (typeof navigator === 'undefined' || !navigator.canShare) return false;
    return navigator.canShare({ files: [new File([new Uint8Array(1)], 'x.png', { type: 'image/png' })] });
  } catch { return false; }
}
const normFile = (n: string) => n.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '-').replace(/^-|-$/g, '').toLowerCase() || 'diak';

export function ExportButton({ c, s, label }: { c: Campaign; s: SaveState; label: string }) {
  const [msg, setMsg] = useState('');
  return (
    <>
      <button className="btn-secondary" onClick={async () => {
        setMsg('');
        const r = await downloadExport(c, s);
        setMsg(r === 'saved' ? '' : t('A mentés nem történt meg. Próbáld újra, és engedélyezd a letöltést.'));
      }}>{label}</button>
      {msg && <p className="export-msg" role="status">{msg}</p>}
    </>
  );
}

export function Results({ c, s, onBack, onRestart }: { c: Campaign; s: SaveState; onBack: () => void; onRestart: () => void }) {
  const a = assess(c, s);
  return (
    <main className="page" data-testid="results">
      <p className="eyebrow">{t('Eredménylap')}</p>
      <h1>{s.finished ? t('Az ügy lezárva') : t('Részeredmény')}</h1>
      <div className="score" aria-label={t('Pontszám: {a} a {b}-ból', { a: a.score, b: a.max })}>
        <div className="medal" style={{ ['--p' as string]: `${(a.score / a.max) * 360}deg` }}>
          <span className="score-num">{a.score}</span><span className="score-max">/ {a.max} pont</span>
        </div>
      </div>
      <dl className="stats">
        <div><dt>{t('Megoldott feladat')}</dt><dd>{a.solvedCount} / {a.total}</dd></div>
        <div><dt>{t('Önállóan (segítség nélkül) megoldva')}</dt><dd>{a.independentCount} / {a.total}</dd></div>
        <div><dt>{t('Felhasznált segítség')}</dt><dd>{a.totalHints}</dd></div>
        <div><dt>{t('Hibás próbálkozás')}</dt><dd>{a.wrongAttempts}</dd></div>
        <div><dt>{t('Játékidő')}</dt><dd>{t('{n} perc', { n: totalMinutes(s).toLocaleString('hu-HU') })}</dd></div>
      </dl>
      {a.chapters.map(x => (
        <section key={x.chapter.id} className="chapter-result" data-testid={`result-${x.chapter.id}`}>
          <h2>{x.chapter.title} <span className="muted small">{t('{a} / {b} pont • {st}', { a: x.score, b: x.max, st: x.done ? t('lezárva') : t('folyamatban') })}</span></h2>
          <table className="table">
            <thead><tr><th scope="col">{t('Témakör')}</th><th scope="col">{t('Pont')}</th></tr></thead>
            <tbody>{x.byTopic.map(t => <tr key={t.topic}><td>{t.topic}</td><td>{t.score} / {t.max}</td></tr>)}</tbody>
          </table>
        </section>
      ))}
      <Certificate s={s} />
      <RestartBox onConfirm={onRestart} />
      <p className="small muted">{t('Pontozás: döntés és bizonyíték külön; első próbálkozásra teljes pont, másodikra fele, később 0. Tippenként 2 pont levonás (a záró ügyben 4).')}</p>
      <div className="row">
        <button className="btn-primary" onClick={onBack}>{t('Vissza a játékhoz')}</button>
        {!STUDENT && <ExportButton c={c} s={s} label={t('Eredmény mentése (JSON)')} />}
      </div>
    </main>
  );
}
