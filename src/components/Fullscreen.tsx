import { useEffect, useState } from 'react';
import { t } from '../i18n';

type FsDoc = Document & { webkitFullscreenEnabled?: boolean; webkitFullscreenElement?: Element | null; webkitExitFullscreen?: () => Promise<void> };
type FsEl = HTMLElement & { webkitRequestFullscreen?: () => Promise<void> };

const fsDoc = () => document as FsDoc;
const enabled = () => !!(fsDoc().fullscreenEnabled || fsDoc().webkitFullscreenEnabled);
const active = () => !!(fsDoc().fullscreenElement || fsDoc().webkitFullscreenElement);

/** Teljes képernyő be/ki. Ha a böngésző vagy a beágyazó keret nem engedi, a gomb nem jelenik meg. */
export function FullscreenButton() {
  const [supported] = useState(enabled);
  const [on, setOn] = useState(active);
  useEffect(() => {
    const h = () => setOn(active());
    document.addEventListener('fullscreenchange', h);
    document.addEventListener('webkitfullscreenchange', h);
    return () => { document.removeEventListener('fullscreenchange', h); document.removeEventListener('webkitfullscreenchange', h); };
  }, []);
  if (!supported) return null;
  const toggle = async () => {
    try {
      if (active()) await (document.exitFullscreen ? document.exitFullscreen() : fsDoc().webkitExitFullscreen?.());
      else { const el = document.documentElement as FsEl; await (el.requestFullscreen ? el.requestFullscreen() : el.webkitRequestFullscreen?.()); }
    } catch { /* a keret elutasította: nincs teendő */ }
  };
  const label = on ? t('Kilépés a teljes képernyőből') : t('Teljes képernyő');
  return (
    <button type="button" className="btn-ghost icon-btn fs-btn" onClick={toggle} aria-pressed={on} aria-label={label} title={label} data-testid="fullscreen-btn">
      <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
        {on
          ? <path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5" />
          : <path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" />}
      </svg>
    </button>
  );
}
