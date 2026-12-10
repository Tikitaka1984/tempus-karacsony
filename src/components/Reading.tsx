import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { getLang, t } from '../i18n';
import { BG_LABEL, DEFAULT_PREFS, FONT_LABEL, applyPrefs, hungarianVoice, loadPrefs, savePrefs, speak, stopSpeaking, ttsSupported, type ReadBg, type ReadFont, type ReadPrefs } from '../reading';

type Ctx = { prefs: ReadPrefs; set: (p: Partial<ReadPrefs>) => void; reset: () => void };
const ReadingCtx = createContext<Ctx>({ prefs: DEFAULT_PREFS, set: () => undefined, reset: () => undefined });
export const useReading = () => useContext(ReadingCtx);

export function ReadingProvider({ children }: { children: ReactNode }) {
  const [prefs, setPrefs] = useState<ReadPrefs>(loadPrefs);
  useEffect(() => { applyPrefs(prefs); savePrefs(prefs); if (!prefs.tts) stopSpeaking(); }, [prefs]);
  const set = (p: Partial<ReadPrefs>) => setPrefs(old => ({ ...old, ...p }));
  const reset = () => setPrefs({ ...DEFAULT_PREFS });
  return (
    <ReadingCtx.Provider value={{ prefs, set, reset }}>
      {children}
      {prefs.ruler && <Ruler />}
    </ReadingCtx.Provider>
  );
}

const SAMPLE = { hu: 'Árvíztűrő tükörfúrógép – karácsony', en: 'Silent night, holy night – 1818', de: 'Stille Nacht, heilige Nacht – 1818', it: 'Astro del ciel – Natale 1818' } as const;

/** Felolvasó gomb egy szövegrész mellett (csak ha a felolvasás be van kapcsolva). */
export function Speak({ text, label }: { text: string | string[]; label?: string }) {
  label = label ?? t('Felolvasás');
  const { prefs } = useReading();
  const [on, setOn] = useState(false);
  useEffect(() => () => { if (on) stopSpeaking(); }, [on]);
  if (!prefs.tts || !ttsSupported()) return null;
  const said = Array.isArray(text) ? text.join(' ') : text;
  return (
    <button type="button" className={`speak-btn${on ? ' on' : ''}`} aria-pressed={on}
      aria-label={on ? t('Felolvasás leállítása') : label} title={on ? t('Leállítás') : label}
      onClick={() => { if (on) { stopSpeaking(); setOn(false); } else { setOn(true); speak(said, () => setOn(false)); } }}>
      <span aria-hidden="true">{on ? '■' : '🔊'}</span><span className="speak-txt">{on ? t('Állj') : t('Felolvas')}</span>
    </button>
  );
}

/**
 * Sorvezető: a képernyőn egy világos sáv marad szabadon, fölötte és alatta sötétített rész.
 * Egérrel a mutató, telefonon az ujj követi; a sáv magassága nagyjából három sor.
 */
function Ruler() {
  const [y, setY] = useState(() => Math.round(window.innerHeight * 0.42));
  useEffect(() => {
    const onMove = (e: PointerEvent) => { if (e.pointerType === 'mouse' || e.pointerType === 'pen') setY(e.clientY); };
    const onTouch = (e: TouchEvent) => { const t = e.touches[0]; if (t) setY(t.clientY); };
    window.addEventListener('pointermove', onMove, { passive: true });
    window.addEventListener('touchstart', onTouch, { passive: true });
    window.addEventListener('touchmove', onTouch, { passive: true });
    return () => { window.removeEventListener('pointermove', onMove); window.removeEventListener('touchstart', onTouch); window.removeEventListener('touchmove', onTouch); };
  }, []);
  return (
    <div className="reading-ruler" aria-hidden="true" style={{ ['--ry' as string]: `${y}px` }} data-testid="ruler">
      <div className="rr-top" /><div className="rr-band" /><div className="rr-bottom" />
    </div>
  );
}

/** Az olvasássegítő beállítások panelje. */
export function ReadingPanel() {
  const { prefs, set, reset } = useReading();
  const [voiceInfo, setVoiceInfo] = useState<string>('');
  useEffect(() => {
    if (!ttsSupported()) { setVoiceInfo(t('Ez a böngésző nem tud felolvasni.')); return; }
    const check = () => setVoiceInfo(hungarianVoice() ? '' : getLang() !== 'hu' ? t('A készüléken nem találtunk hangot a választott nyelvhez; a felolvasás idegen kiejtésű lehet.') : t('A készüléken nem találtunk magyar hangot; a felolvasás idegen kiejtésű lehet. Telefonon a beállításokban letölthető a magyar hang.'));
    check();
    speechSynthesis.addEventListener?.('voiceschanged', check);
    return () => speechSynthesis.removeEventListener?.('voiceschanged', check);
  }, []);
  return (
    <div className="reading-panel" data-testid="reading-panel">
      <p className="small">{t('Diszlexiabarát beállítások. A változás azonnal látszik, és a böngésző megjegyzi.')}</p>

      <fieldset>
        <legend>{t('Betűtípus')}</legend>
        <div className="font-choices">
          {(Object.keys(FONT_LABEL) as ReadFont[]).map(f => (
            <label key={f} className={`font-choice fc-${f}${prefs.font === f ? ' on' : ''}`}>
              <input type="radio" name="read-font" value={f} checked={prefs.font === f} onChange={() => set({ font: f })} />
              <span className="fc-name">{t(FONT_LABEL[f])}</span>
              <span className="fc-sample" aria-hidden="true">{SAMPLE[getLang()]}</span>
            </label>
          ))}
        </div>
      </fieldset>

      <fieldset>
        <legend>{t('Betűméret')}</legend>
        <div className="seg" role="group" aria-label={t('Betűméret')}>
          {([1, 2, 3] as const).map(n => (
            <button key={n} type="button" className={prefs.size === n ? 'on' : ''} aria-pressed={prefs.size === n} onClick={() => set({ size: n })}>
              <span style={{ fontSize: `${0.85 + n * 0.17}rem` }}>A</span> {n === 1 ? t('Alap') : n === 2 ? t('Nagyobb') : t('Legnagyobb')}
            </button>
          ))}
        </div>
      </fieldset>

      <label className="toggle">
        <input type="checkbox" checked={prefs.spacing} onChange={e => set({ spacing: e.target.checked })} />
        {t('Tágabb sor-, betű- és szóköz')}
      </label>

      <fieldset>
        <legend>{t('Olvasóháttér')}</legend>
        <div className="bg-choices">
          {(Object.keys(BG_LABEL) as ReadBg[]).map(b => (
            <label key={b} className={`bg-choice bgc-${b}${prefs.bg === b ? ' on' : ''}`}>
              <input type="radio" name="read-bg" value={b} checked={prefs.bg === b} onChange={() => set({ bg: b })} />
              <span className="bgc-swatch" aria-hidden="true">Aa</span>{t(BG_LABEL[b])}
            </label>
          ))}
        </div>
      </fieldset>

      <label className="toggle">
        <input type="checkbox" checked={prefs.ruler} onChange={e => set({ ruler: e.target.checked })} />
        {t('Sorvezető (kiemelt olvasósáv; telefonon az ujjad követi)')}
      </label>

      <label className="toggle">
        <input type="checkbox" checked={prefs.tts} disabled={!ttsSupported()} onChange={e => set({ tts: e.target.checked })} />
        {t('Felolvasás (🔊 gomb a szövegek mellett)')}
      </label>
      {prefs.tts && voiceInfo && <p className="small warn">{voiceInfo}</p>}

      <button type="button" className="btn-ghost" onClick={reset}>{t('Alapbeállítások visszaállítása')}</button>
    </div>
  );
}
