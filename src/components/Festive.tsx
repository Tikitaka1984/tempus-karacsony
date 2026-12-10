import { useEffect, useMemo, useState } from 'react';
import { t } from '../i18n';
import { chime, isPlaying, musicPref, startMusic, stopMusic } from '../music';

/** Hóesés a háttérben: díszítő réteg, nem kattintható; mozgáscsökkentésnél nem jelenik meg. */
export function Snow({ reduced, count = 36 }: { reduced: boolean; count?: number }) {
  const flakes = useMemo(() => Array.from({ length: count }, (_, i) => {
    const r = (k: number) => ((Math.sin(i * 9301 + k * 49297) + 1) / 2);
    return { left: r(1) * 100, size: 3 + r(2) * 5, dur: 9 + r(3) * 12, delay: -r(4) * 20, drift: (r(5) - 0.5) * 60, op: 0.35 + r(6) * 0.5 };
  }), [count]);
  if (reduced) return null;
  return (
    <div className="snow" aria-hidden="true" data-testid="snow">
      {flakes.map((f, i) => (
        <span key={i} style={{ left: `${f.left}%`, width: f.size, height: f.size, opacity: f.op, animationDuration: `${f.dur}s`, animationDelay: `${f.delay}s`, ['--drift' as string]: `${f.drift}px` }} />
      ))}
    </div>
  );
}

/** Zene be/ki gomb. A böngészők csak kattintásra engedik a hangot, ezért a mentett beállítás is csak jelzés. */
export function MusicButton({ compact = false }: { compact?: boolean }) {
  const [on, setOn] = useState(isPlaying());
  const [unsupported, setUnsupported] = useState(false);
  useEffect(() => () => undefined, []);
  const toggle = async () => {
    if (on) { stopMusic(); setOn(false); musicPref.set(false); return; }
    const ok = await startMusic();
    if (!ok) { setUnsupported(true); return; }
    setOn(true); musicPref.set(true);
  };
  const label = on ? t('Karácsonyi zene kikapcsolása') : t('Karácsonyi zene bekapcsolása');
  return (
    <>
      <button type="button" className={`btn-ghost music-btn${compact ? ' icon-btn' : ''}${on ? ' on' : ''}`} onClick={toggle} aria-pressed={on} aria-label={label} title={label} data-testid="music-btn">
        <span aria-hidden="true">{on ? '♫' : '♪'}</span>{!compact && <span>{on ? t(' Zene: be') : t(' Zene: ki')}</span>}
      </button>
      {unsupported && <span className="small muted" role="status">{t('Ezen az eszközön a zene nem játszható le.')}</span>}
    </>
  );
}

export { chime };
