import { useState } from 'react';
import type { Campaign, Puzzle, SaveState } from '../engine/types';
import { verifyCode, type CertData } from '../engine/certificate';
import { assess, durations, puzzlesOfChapter, totalMinutes } from '../engine/rules';
import { ExportButton } from './Results';
import { Refs } from './ui';

function Answer({ p }: { p: Puzzle }) {
  if (p.type === 'choice') return <p><strong>Helyes válasz:</strong> {p.choices.find(ch => ch.id === p.solution)?.text}</p>;
  if (p.type === 'match') return <ul>{p.left.map(l => <li key={l.id}><strong>{l.text}:</strong> {p.right.find(r => r.id === p.solution[l.id])?.text}</li>)}</ul>;
  if (p.type === 'map') return <ul>{p.items.map(i => <li key={i.id}><strong>{i.text}:</strong> {p.markers.find(m => m.id === p.solution[i.id])?.label}. pont</li>)}</ul>;
  if (p.type === 'classify') return <ul>{p.items.map(i => <li key={i.id}>{i.text} → <strong>{p.categories.find(k => k.id === p.solution[i.id])?.text}</strong></li>)}</ul>;
  return <ol>{p.solution.map(id => <li key={id}>{p.items.find(i => i.id === id)?.text}</li>)}</ol>;
}

function VerifyCertificate({ max, total }: { max: number; total: number }) {
  const [name, setName] = useState('');
  const [code, setCode] = useState('');
  const [res, setRes] = useState<CertData | null | undefined>(undefined);
  return (
    <section className="key verify" aria-labelledby="verify-h">
      <h2 id="verify-h">Teljesítési igazolás ellenőrzése</h2>
      <p className="small">Írja be a diák nevét az igazoláson szereplő módon (az ékezet, a kis- és nagybetű nem számít) és az ellenőrző kódot. A játék a kódból visszafejti az eredményt; vesse össze az igazoláson láthatóval.</p>
      <form className="cert-form" onSubmit={e => { e.preventDefault(); setRes(verifyCode(name, code)); }}>
        <label>Diák neve<input value={name} onChange={e => { setName(e.target.value); setRes(undefined); }} /></label>
        <label>Ellenőrző kód<input value={code} placeholder="XXXX-XXXX-XXXX" onChange={e => { setCode(e.target.value); setRes(undefined); }} /></label>
        <button className="btn-primary" type="submit">Ellenőrzés</button>
      </form>
      {res === null && <p className="verify-bad" role="alert">A kód nem érvényes ehhez a névhez. Ellenőrizze a név és a kód írását; ha egyezik, az igazolás nem ebből a játékból származik vagy módosították.</p>}
      {res && (
        <div className="verify-ok" role="status" data-testid="verify-ok">
          <p><strong>Érvényes kód.</strong> A kódban rögzített eredmény:</p>
          <ul>
            <li>Állapot: {res.finished ? 'mindkét ügy lezárva' : 'részeredmény'}</li>
            <li>Pontszám: <strong>{res.score} / {max}</strong></li>
            <li>Megoldott feladat: {res.solved} / {total}</li>
            <li>Felhasznált segítség: {res.hints} • hibás próbálkozás: {res.wrong}</li>
            <li>Kiállítás napja: {new Date(res.date).toLocaleDateString('hu-HU', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' })}</li>
          </ul>
          <p className="small muted">Ha az igazoláson más szám szerepel, a lapot utólag módosították. A feladatonkénti sorokat a kód nem rögzíti egyenként, de az összesítésüknek egyeznie kell a fenti értékekkel.</p>
        </div>
      )}
    </section>
  );
}

export function TeacherView({ c, s, onBack }: { c: Campaign; s: SaveState; onBack: () => void }) {
  const ev = (id: string) => c.evidence.find(e => e.id === id)?.title ?? id;
  const a = assess(c, s);
  return (
    <main className="page" data-testid="teacher">
      <p className="eyebrow">Tanári nézet</p>
      <h1>Megoldókulcs – {c.subtitle}</h1>
      <p className="warn-box">Figyelem: ez az oldal tartalmazza a megoldásokat. A megoldókulcs a böngészőben technikailag hozzáférhető, ezért a játék gyakorlásra szolgál, nem felügyelt számonkérésre.</p>
      <button className="btn-primary" onClick={onBack}>Vissza a játékhoz</button>
      <VerifyCertificate max={a.max} total={a.total} />

      {c.chapters.map(ch => (
        <section key={ch.id}>
          <h2 className="chapter-head">{ch.title} <span className="muted small">{ch.eraLabel}</span></h2>
          {puzzlesOfChapter(c, ch.id).map(p => (
            <section key={p.id} className="key">
              <h3>{p.id} • {p.title} <span className="muted small">({p.topic})</span></h3>
              <p><strong>Feladat:</strong> {p.prompt}</p>
              <Answer p={p} />
              <p><strong>Elfogadott bizonyíték{(p.evidenceCount ?? 1) > 1 ? ` (${p.evidenceCount} db)` : ''}:</strong> {(p.evidenceCount ?? 1) > 1 && p.evidenceMustInclude && p.evidenceMustInclude.length === p.evidenceCount ? p.evidenceMustInclude.map(ev).join(' + ') : p.evidenceAccepted.map(ev).join(' vagy ')}</p>
              <p><strong>Magyarázat:</strong> {p.explanation}</p>
              <Refs refs={p.textbookRefs} />
            </section>
          ))}
          <section className="key">
            <h3>{ch.finalCase.id} • {ch.finalCase.title}</h3>
            <p><strong>Hamis bejegyzés:</strong> {ch.finalCase.statements.find(x => x.id === ch.finalCase.falseStatementId)?.text}</p>
            <p><strong>Bizonyítékok ({ch.finalCase.evidenceCount} db):</strong> kötelező: {ch.finalCase.evidenceMustInclude.map(ev).join(', ')}; mellé egy ezek közül: {ch.finalCase.evidenceAlsoRelevant.map(ev).join(', ')}.</p>
            <p><strong>Visszaállított bejegyzés:</strong> {ch.finalCase.correctedRecord}</p>
            <Refs refs={ch.finalCase.textbookRefs} />
          </section>
        </section>
      ))}

      <section className="key">
        <h2>Ezen az eszközön tárolt eredmény</h2>
        <p>{a.score} / {a.max} pont • megoldva: {a.solvedCount} / {a.total} • segítség nélkül: {a.independentCount} • segítségek: {a.totalHints}</p>
        <p>Játékidő: {totalMinutes(s).toLocaleString('hu-HU')} perc</p>
        <table className="table">
          <thead><tr><th scope="col">Feladat</th><th scope="col">Idő (megnyitástól megoldásig)</th></tr></thead>
          <tbody>{durations(c, s).map(d => <tr key={d.id}><td>{d.id} • {d.title}</td><td>{d.minutes === null ? '–' : `${d.minutes.toLocaleString('hu-HU')} perc`}</td></tr>)}</tbody>
        </table>
        <ExportButton c={c} s={s} label="Eredmény exportálása (JSON)" />
        <p className="small muted">Élő osztálynézet nincs: az eredmény csak az adott eszköz böngészőjében tárolódik.</p>
      </section>
    </main>
  );
}
