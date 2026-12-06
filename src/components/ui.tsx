import { useEffect, useId, useRef, useState, type ReactNode } from 'react';
import { t } from '../i18n';
import type { TextbookRef } from '../engine/types';

export function Modal({ title, onClose, children, wide }: { title: string; onClose: () => void; children: ReactNode; wide?: boolean }) {
  const id = useId();
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const prev = document.activeElement as HTMLElement | null;
    ref.current?.querySelector<HTMLElement>('button, [href], input, select, [tabindex]:not([tabindex="-1"])')?.focus();
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'Tab' && ref.current) {
        const f = Array.from(ref.current.querySelectorAll<HTMLElement>('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])')).filter(el => !el.hasAttribute('disabled'));
        if (!f.length) return;
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
      }
    };
    document.addEventListener('keydown', onKey);
    return () => { document.removeEventListener('keydown', onKey); prev?.focus?.(); };
  }, [onClose]);
  return (
    <div className="overlay" onMouseDown={e => { if (e.target === e.currentTarget) onClose(); }}>
      <div className={`modal${wide ? ' modal-wide' : ''}`} role="dialog" aria-modal="true" aria-labelledby={id} ref={ref}>
        <div className="modal-head">
          <h2 id={id}>{title}</h2>
          <button className="btn-ghost" onClick={onClose} aria-label="Bezárás">✕</button>
        </div>
        <div className="modal-body">{children}</div>
      </div>
    </div>
  );
}

export const refText = (r: TextbookRef) => r.book === 'KOV' ? `Érettségi követelmény: ${r.page}` : `Tk. ${r.page}.`;

export function Refs({ refs }: { refs?: TextbookRef[] }) {
  if (!refs?.length) return null;
  return <p className="refs"><span className="tag tag-book">Tankönyv</span> {refs.map(refText).join('; ')}</p>;
}

export function FictionTag({ fictional }: { fictional: boolean }) {
  return fictional
    ? <span className="tag tag-fiction">Játékbeli rekonstrukció</span>
    : <span className="tag tag-book">Tankönyvi összefoglaló</span>;
}

/** Újrakezdés gyakorláshoz, megerősítéssel (a mostani eredmény és az igazolás adatai törlődnek). */
export function RestartBox({ onConfirm }: { onConfirm: () => void }) {
  const [ask, setAsk] = useState(false);
  return (
    <section className="restart-box" aria-labelledby="restart-h">
      <h2 id="restart-h">{t('Gyakorlás újra')}</h2>
      <p className="small">{t('Ha még egyszer végigjátszanád gyakorlásként, kezdd újra az elejéről. A nyelv és a neved megmarad.')}</p>
      {!ask ? (
        <button className="btn-secondary" onClick={() => setAsk(true)}>↻ {t('Újrakezdés gyakorlásként')}</button>
      ) : (
        <div className="confirm" role="alert">
          <p><strong>{t('Biztosan újrakezded?')}</strong> {t('A mostani pontszámod és a megoldott feladatok törlődnek. Ha az igazolásra még szükséged van, előbb töltsd le.')}</p>
          <button className="btn-danger" onClick={() => { setAsk(false); onConfirm(); }}>{t('Igen, újrakezdem')}</button>
          <button className="btn-ghost" onClick={() => setAsk(false)}>{t('Mégsem')}</button>
        </div>
      )}
    </section>
  );
}
