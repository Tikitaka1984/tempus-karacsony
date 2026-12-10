import { Speak } from './Reading';
import { t } from '../i18n';
import { reveal } from '../engine/secure';
import { useEffect, useMemo, useState } from 'react';
import type { Campaign, Puzzle, SaveState } from '../engine/types';
import { evidenceCountOf, HINT_PENALTY, missingRequirements, PUZZLE_MAX, puzzleScore, puzzleStatus, type Action, type DecisionAnswer } from '../engine/rules';
import { seededShuffle } from '../engine/shuffle';
import { Refs } from './ui';
import { asset } from '../engine/assets';

interface Props { c: Campaign; s: SaveState; p: Puzzle; dispatch: (a: Action) => void }

export function Hints({ hints, used, onHint, disabled, penalty, mentor }: { hints: [string, string]; used: number; onHint: () => void; disabled?: boolean; penalty: number; mentor: string }) {
  return (
    <div className="hints">
      {hints.slice(0, used).map((h, i) => <p key={i} className="hint"><strong>{t('{name} {n}. tippje:', { name: mentor, n: i + 1 })}</strong> {h} <Speak text={h} label={t('A tipp felolvasása')} /></p>)}
      {used < 2 && !disabled && (
        <button type="button" className="btn-secondary" onClick={onHint}>
          {t('Segítség kérése ({used}/2)', { used })}
        </button>
      )}
      <p className="small muted">{t('Minden tipp {p} pontot von le ennek a feladatnak a pontszámából.', { p: penalty })}</p>
    </div>
  );
}

export function PuzzleView({ c, s, p, dispatch }: Props) {
  const pr = s.puzzles[p.id];
  const status = puzzleStatus(s, p);
  const seed = `${s.startedAt}-${p.id}`;
  const choices = useMemo(() => (p.type === 'choice' ? seededShuffle(p.choices, seed) : []), [p, seed]);
  const rightOptions = useMemo(() => (p.type === 'match' ? seededShuffle(p.right, seed) : []), [p, seed]);
  const listItems = useMemo(() => (p.type === 'classify' || p.type === 'order' ? seededShuffle(p.items, seed) : []), [p, seed]);
  const [assign, setAssign] = useState<Record<string, string>>({});
  const [choice, setChoice] = useState('');
  const [match, setMatch] = useState<Record<string, string>>({});
  const [evSel, setEvSel] = useState<string[]>([]);
  const need = evidenceCountOf(p);
  const collected = c.evidence.filter(e => s.evidenceIds.includes(e.id));
  const chId = c.scenes.find(x => x.id === p.sceneId)?.chapterId;
  const seal = c.chapters.find(ch => ch.id === chId)?.seal ?? '';
  useEffect(() => { if (status !== 'locked' && status !== 'solved') dispatch({ type: 'OPEN', target: p.id }); }, [status, p.id]); // eslint-disable-line react-hooks/exhaustive-deps

  if (status === 'locked') {
    return (
      <section className="puzzle" data-seal={seal} aria-labelledby={`pz-${p.id}`}>
        <h3 id={`pz-${p.id}`}>🔒 {p.title}</h3>
        <p>{t('Ez a feladvány még zárolt. Hiányzik:')}</p>
        <ul>{missingRequirements(s, p, c).map(m => <li key={m}>{m}</li>)}</ul>
      </section>
    );
  }

  const matchComplete = p.type === 'match' && p.left.every(l => match[l.id]);
  const matchDuplicate = p.type === 'match' && new Set(Object.values(match).filter(Boolean)).size !== Object.values(match).filter(Boolean).length;
  const listComplete = (p.type === 'classify' || p.type === 'order' || p.type === 'map') && p.items.every(i => assign[i.id]);
  const orderDuplicate = (p.type === 'order' || p.type === 'map') && new Set(Object.values(assign).filter(Boolean)).size !== Object.values(assign).filter(Boolean).length;
  const answer = (): DecisionAnswer => {
    if (p.type === 'choice') return choice;
    if (p.type === 'match') return match;
    if (p.type === 'classify' || p.type === 'map') return assign;
    return [...p.items].sort((a, b) => Number(assign[a.id]) - Number(assign[b.id])).map(i => i.id);
  };
  const canSubmit = p.type === 'choice' ? !!choice : p.type === 'match' ? matchComplete && !matchDuplicate : listComplete && !orderDuplicate;

  return (
    <section className="puzzle" data-seal={seal} aria-labelledby={`pz-${p.id}`} data-testid={`puzzle-${p.id}`}>
      <p className="eyebrow">{p.topic}</p>
      <h3 id={`pz-${p.id}`}>{p.title}</h3>
      <p className="prompt">{p.prompt}</p>
      <Speak text={[p.title, p.prompt, ...(p.type === 'choice' ? choices.map((ch, i) => `${i + 1}. ${ch.text}`) : 'items' in p ? p.items.map(it => it.text) : [])]} label={t('A feladat felolvasása')} />

      {pr.stage === 'decision' && (
        <form onSubmit={e => {
          e.preventDefault();
          dispatch({ type: 'DECIDE', puzzleId: p.id, answer: answer() });
        }}>
          {p.type === 'choice' && (
            <fieldset>
              <legend className="sr-only">{t('Válaszlehetőségek')}</legend>
              {choices.map(ch => (
                <label key={ch.id} className={`option${ch.image ? ' option-photo' : ''}${choice === ch.id ? ' selected' : ''}`}>
                  <input type="radio" name={`ch-${p.id}`} value={ch.id} checked={choice === ch.id} onChange={() => setChoice(ch.id)} />
                  {ch.image && <img className="photo" src={asset(ch.image)} alt={t('Fénykép: {t}', { t: ch.text })} width={640} height={480} loading="lazy" />}
                  <span>{ch.text}</span>
                </label>
              ))}
            </fieldset>
          )}
          {p.type === 'match' && (
            <fieldset>
              <legend className="sr-only">{t('Párosítás')}</legend>
              {p.left.some(l => l.image) && <p className="small muted">{t('Nézd meg alaposan a képeket, és mindegyik alatt válaszd ki a helyes feliratot.')}</p>}
              {p.left.map(l => (
                <div key={l.id} className={`match-row${l.image ? ' match-row-photo' : ''}`}>
                  {l.image && <img className="photo" src={asset(l.image)} alt={t('Fénykép: {t}', { t: l.text })} width={640} height={480} loading="lazy" />}
                  <label htmlFor={`m-${p.id}-${l.id}`} className="match-left">{l.text}</label>
                  <select id={`m-${p.id}-${l.id}`} value={match[l.id] ?? ''} onChange={e => setMatch({ ...match, [l.id]: e.target.value })}>
                    <option value="">{t('– válassz –')}</option>
                    {rightOptions.map(r => <option key={r.id} value={r.id}>{r.text}</option>)}
                  </select>
                </div>
              ))}
              {matchDuplicate && <p className="small warn">{t('Minden lehetőséget csak egyszer választhatsz.')}</p>}
            </fieldset>
          )}
          {p.type === 'classify' && (
            <fieldset>
              <legend className="sr-only">{t('Besorolás')}</legend>
              {listItems.map(it => (
                <div key={it.id} className="match-row match-row-wide">
                  <label htmlFor={`c-${p.id}-${it.id}`} className="item-text">{it.text}</label>
                  <select id={`c-${p.id}-${it.id}`} value={assign[it.id] ?? ''} onChange={e => setAssign({ ...assign, [it.id]: e.target.value })}>
                    <option value="">{t('– válassz –')}</option>
                    {p.categories.map(cat => <option key={cat.id} value={cat.id}>{cat.text}</option>)}
                  </select>
                </div>
              ))}
            </fieldset>
          )}
          {p.type === 'map' && (
            <fieldset>
              <legend className="small muted">{t('A térkép oldalra görgethető. Minden helynévhez válaszd ki a pont számát.')}</legend>
              <div className="map-scroll" tabIndex={0} aria-label={t('Térkép számozott pontokkal')}>
                <div className="map-box">
                  <img src={asset(p.map)} alt={t('Vaktérkép felirat nélkül, számozott pontokkal')} width={1600} height={1000} />
                  {p.markers.map(m => {
                    const used = Object.entries(assign).find(([, v]) => v === m.id);
                    return (
                      <span key={m.id} className={`map-marker${used ? ' map-marker-used' : ''}`} style={{ left: `${m.x}%`, top: `${m.y}%` }} aria-hidden="true">{m.label}</span>
                    );
                  })}
                </div>
              </div>
              {p.items.map(it => (
                <div key={it.id} className="match-row">
                  <label htmlFor={`mp-${p.id}-${it.id}`} className="match-left">{it.text}</label>
                  <select id={`mp-${p.id}-${it.id}`} value={assign[it.id] ?? ''} onChange={e => setAssign({ ...assign, [it.id]: e.target.value })}>
                    <option value="">{t('– pont száma –')}</option>
                    {p.markers.map(m => <option key={m.id} value={m.id}>{t('{n}. pont', { n: m.label })}</option>)}
                  </select>
                </div>
              ))}
              {orderDuplicate && <p className="small warn">{t('Egy pontot csak egy helynévhez rendelhetsz.')}</p>}
            </fieldset>
          )}
          {p.type === 'order' && (
            <fieldset>
              <legend className="small muted">{t('Add meg mindegyik elem helyét a sorban ({l}: 1 = első).', { l: p.orderLabel })}</legend>
              {listItems.map(it => (
                <div key={it.id} className="match-row order-row">
                  <select id={`o-${p.id}-${it.id}`} aria-label={t('Hányadik: {t}', { t: it.text })} value={assign[it.id] ?? ''} onChange={e => setAssign({ ...assign, [it.id]: e.target.value })}>
                    <option value="">–</option>
                    {p.items.map((_, i) => <option key={i} value={String(i + 1)}>{i + 1}.</option>)}
                  </select>
                  <label htmlFor={`o-${p.id}-${it.id}`} className="item-text">{it.text}</label>
                </div>
              ))}
              {orderDuplicate && <p className="small warn">{t('Minden helyet csak egyszer használhatsz.')}</p>}
            </fieldset>
          )}
          {pr.lastFeedback && <p className="feedback feedback-wrong" role="alert">{pr.lastFeedback}</p>}
          <button type="submit" className="btn-primary" disabled={!canSubmit}>
            {t('Döntés rögzítése')}
          </button>
        </form>
      )}

      {pr.stage === 'evidence' && (
        <form onSubmit={e => { e.preventDefault(); dispatch({ type: 'ATTACH', puzzleId: p.id, evidenceIds: evSel }); }}>
          <p className="feedback feedback-ok" role="status">{t('Helyes döntés! Most indokold bizonyítékkal.')}</p>
          <fieldset>
            <legend>{p.evidencePrompt}{need > 1 && t(' (válassz {n}-t: {k}/{n})', { n: need, k: evSel.length })}</legend>
            {collected.map(e => {
              const on = evSel.includes(e.id);
              return (
                <label key={e.id} className={`option${on ? ' selected' : ''}`}>
                  {need === 1
                    ? <input type="radio" name={`ev-${p.id}`} value={e.id} checked={on} onChange={() => setEvSel([e.id])} />
                    : <input type="checkbox" checked={on} disabled={!on && evSel.length >= need} onChange={() => setEvSel(on ? evSel.filter(x => x !== e.id) : [...evSel, e.id])} />}
                  <span><strong>{e.title}</strong> – {e.short}</span>
                </label>
              );
            })}
          </fieldset>
          {pr.lastFeedback && <p className="feedback feedback-wrong" role="alert">{pr.lastFeedback}</p>}
          <button type="submit" className="btn-primary" disabled={evSel.length !== need}>{need > 1 ? t('Bizonyítékok csatolása') : t('Bizonyíték csatolása')}</button>
        </form>
      )}

      {pr.stage === 'done' && (
        <div className="solved" role="status">
          <div className="stamp" aria-hidden="true"><span>{seal}</span><small>{t('megoldva')}</small></div>
          <p className="feedback feedback-ok"><strong>{t('Megoldva.')}</strong> {t('Pontszám: {a} / {b}', { a: puzzleScore(pr), b: PUZZLE_MAX })}{pr.hintsUsed > 0 && t(' (tippek miatt −{p})', { p: pr.hintsUsed * HINT_PENALTY.puzzle })}</p>
          <p>{reveal(p.explanation)}</p>
          <Speak text={reveal(p.explanation)} label={t('A magyarázat felolvasása')} />
          <Refs refs={p.textbookRefs} />
        </div>
      )}

      {pr.stage !== 'done' && <Hints hints={p.hints} used={pr.hintsUsed} mentor={c.briefing.speaker.split(',')[0]} penalty={HINT_PENALTY.puzzle} onHint={() => dispatch({ type: 'HINT', target: p.id })} />}
    </section>
  );
}
