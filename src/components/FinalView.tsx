import { Speak } from './Reading';
import { t } from '../i18n';
import { reveal } from '../engine/secure';
import { useEffect, useMemo, useState } from 'react';
import type { Campaign, Chapter, SaveState } from '../engine/types';
import { finalOpen, FINAL_MAX, finalScore, HINT_PENALTY, puzzlesOfChapter, type Action } from '../engine/rules';
import { seededShuffle } from '../engine/shuffle';
import { Hints } from './PuzzleView';
import { Refs, RestartBox } from './ui';

export function FinalView({ c, ch, s, dispatch, onResults }: { c: Campaign; ch: Chapter; s: SaveState; dispatch: (a: Action) => void; onResults: () => void }) {
  const f = ch.finalCase;
  const pr = s.finals[ch.id];
  const statements = useMemo(() => seededShuffle(f.statements, `${s.startedAt}-${f.id}`), [f, s.startedAt]);
  const [st, setSt] = useState('');
  const [sel, setSel] = useState<string[]>([]);
  const collected = c.evidence.filter(e => s.evidenceIds.includes(e.id));
  const open = finalOpen(s, c, ch.id);
  useEffect(() => { if (open) dispatch({ type: 'OPEN', target: f.id }); }, [open, f.id]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!open) return <p>{t('A lezáráshoz előbb oldd meg a fejezet mind a(z) {n} feladványát.', { n: puzzlesOfChapter(c, ch.id).length })}</p>;

  return (
    <section className="puzzle" data-seal={ch.seal} aria-labelledby="final-title" data-testid="final">
      <p className="eyebrow">{t('{t} – az ügy lezárása', { t: ch.title })}</p>
      <h3 id="final-title">{f.title}</h3>
      <p className="prompt">{f.prompt}</p>
      <Speak text={[f.prompt, ...statements.map((x, i) => `${i + 1}. ${x.text}`)]} label={t('A bejegyzések felolvasása')} />

      {pr.stage === 'decision' && (
        <form onSubmit={e => { e.preventDefault(); dispatch({ type: 'FINAL_DECIDE', chapterId: ch.id, statementId: st }); }}>
          <fieldset>
            <legend className="sr-only">{t('Bejegyzések')}</legend>
            {statements.map(x => (
              <label key={x.id} className={`option${st === x.id ? ' selected' : ''}`}>
                <input type="radio" name={`final-st-${ch.id}`} value={x.id} checked={st === x.id} onChange={() => setSt(x.id)} />
                <span>{x.text}</span>
              </label>
            ))}
          </fieldset>
          {pr.lastFeedback && <p className="feedback feedback-wrong" role="alert">{pr.lastFeedback}</p>}
          <button type="submit" className="btn-primary" disabled={!st}>{t('Ez a hamis bejegyzés')}</button>
        </form>
      )}

      {pr.stage === 'evidence' && (
        <form onSubmit={e => { e.preventDefault(); dispatch({ type: 'FINAL_ATTACH', chapterId: ch.id, evidenceIds: sel }); }}>
          <p className="feedback feedback-ok" role="status">{t('Megtaláltad a hamis bejegyzést. Most bizonyítsd!')}</p>
          <fieldset>
            <legend>{f.evidencePrompt} ({sel.length}/{f.evidenceCount})</legend>
            {collected.map(e => {
              const on = sel.includes(e.id);
              return (
                <label key={e.id} className={`option${on ? ' selected' : ''}`}>
                  <input type="checkbox" checked={on} disabled={!on && sel.length >= f.evidenceCount}
                    onChange={() => setSel(on ? sel.filter(x => x !== e.id) : [...sel, e.id])} />
                  <span><strong>{e.title}</strong> – {e.short}</span>
                </label>
              );
            })}
          </fieldset>
          {pr.lastFeedback && <p className="feedback feedback-wrong" role="alert">{pr.lastFeedback}</p>}
          <button type="submit" className="btn-primary" disabled={sel.length !== f.evidenceCount}>{t('Vádirat benyújtása')}</button>
        </form>
      )}

      {pr.stage === 'done' && (
        <div className="solved" role="status">
          <div className="stamp stamp-big" aria-hidden="true"><span>{ch.seal}</span><small>{t('ügy lezárva')}</small></div>
          <p className="feedback feedback-ok"><strong>{t('Ügy lezárva.')}</strong> {t('Pontszám: {a} / {b}', { a: finalScore(pr), b: FINAL_MAX })}{pr.hintsUsed > 0 && t(' (tippek miatt −{p})', { p: pr.hintsUsed * HINT_PENALTY.final })}</p>
          <p>{reveal(f.explanation)}</p>
          <Speak text={reveal(f.explanation)} label={t('A magyarázat felolvasása')} />
          <p className="record"><span className="tag tag-book">{t('Visszaállított bejegyzés')}</span> {reveal(f.correctedRecord)}</p>
          <Refs refs={f.textbookRefs} />
          <button className="btn-primary" onClick={onResults}>{t('Eredménylap megnyitása')}</button>
          {s.finished && <RestartBox onConfirm={() => dispatch({ type: 'RESTART' })} />}
        </div>
      )}

      {pr.stage !== 'done' && <Hints hints={f.hints} used={pr.hintsUsed} mentor={c.briefing.speaker.split(',')[0]} penalty={HINT_PENALTY.final} onHint={() => dispatch({ type: 'HINT', target: f.id })} />}
    </section>
  );
}
