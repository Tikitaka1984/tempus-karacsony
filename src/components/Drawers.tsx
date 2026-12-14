import { ReadingPanel } from './Reading';
import { locale, t } from '../i18n';
import { STUDENT } from '../engine/mode';
import { useState } from 'react';
import type { Campaign, SaveState } from '../engine/types';
import { isChapterDone, isSceneOpen, type Action } from '../engine/rules';
import { FictionTag, Modal, Refs } from './ui';
import { asset } from '../engine/assets';

export type DrawerKind = 'map' | 'evidence' | 'journal' | 'help' | 'settings' | 'reading' | null;

interface Props {
  kind: DrawerKind; c: Campaign; s: SaveState; dispatch: (a: Action) => void;
  onClose: () => void; onTeacher: () => void; onTravel: () => void;
}

const time = (at: number) => new Date(at).toLocaleTimeString(locale(), { hour: '2-digit', minute: '2-digit' });

export function Drawer({ kind, c, s, dispatch, onClose, onTeacher, onTravel }: Props) {
  const [confirmRestart, setConfirmRestart] = useState(false);
  if (!kind) return null;

  if (kind === 'map') {
    return (
      <Modal title={t('Helyszínek')} onClose={onClose}>
        {c.chapters.map(ch => (
        <section key={ch.id} className="map-chapter">
        <h3>{ch.title} <span className="muted small">{ch.eraLabel}{isChapterDone(s, ch.id) ? t(' • lezárva ✓') : ''}</span></h3>
        <ul className="map-list">
          {c.scenes.filter(sc => sc.chapterId === ch.id).map(sc => {
            const open = isSceneOpen(s, sc);
            const here = s.currentSceneId === sc.id;
            return (
              <li key={sc.id} className={open ? '' : 'locked'}>
                <div><strong>{sc.title}</strong><br /><span className="small muted">{sc.eraLabel}</span></div>
                {here ? <span className="tag">{t('itt vagy')}</span>
                  : open ? <button className="btn-secondary" onClick={() => { dispatch({ type: 'GO_SCENE', sceneId: sc.id }); onTravel(); }}>{t('Ugrás')}</button>
                    : <span className="small muted">🔒 {t('előbb oldd meg: {t}', { t: sc.requires.map(id => c.puzzles.find(p => p.id === id)?.title).join(', ') })}</span>}
              </li>
            );
          })}
        </ul>
        </section>
        ))}
      </Modal>
    );
  }

  if (kind === 'evidence') {
    const items = c.evidence.filter(e => s.evidenceIds.includes(e.id));
    return (
      <Modal title={t('Bizonyítéktár ({a}/{b})', { a: items.length, b: c.evidence.length })} onClose={onClose} wide>
        {items.length === 0 && <p>{t('Még nincs bizonyítékod. Vizsgáld meg a helyszín elemeit, és beszélj a tanúkkal.')}</p>}
        <div className="evidence-grid">
          {items.map(e => (
            <article key={e.id} className="evidence-card">
              <h3>{e.title}</h3>
              <FictionTag fictional={e.fictional} />
              <p>{e.text}</p>
              <Refs refs={e.textbookRefs} />
            </article>
          ))}
        </div>
      </Modal>
    );
  }

  if (kind === 'journal') {
    return (
      <Modal title={t('Nyomozási napló')} onClose={onClose}>
        {s.journal.length === 0 ? <p>{t('A napló még üres.')}</p> : (
          <ol className="journal" reversed>
            {[...s.journal].reverse().map((j, i) => <li key={i}><span className="muted small">{time(j.at)}</span> {t(j.text)}</li>)}
          </ol>
        )}
      </Modal>
    );
  }

  if (kind === 'help') {
    return (
      <Modal title={t('Segítség – {n}', { n: c.briefing.speaker.split(',')[0] })} onClose={onClose}>
        <div className="witness">
          <img src={asset(c.briefing.portrait)} alt={t('{name} portréja', { name: c.briefing.speaker.split(',')[0] })} width={72} height={72} />
          <p>{t('„Itt vagyok. Így haladj:”')}</p>
        </div>
        <ol>
          <li>{t('Kattints a helyszín elemeire (vagy válaszd ki őket a kép alatti listából): beszélj a tanúkkal, vizsgáld meg a tárgyakat.')}</li>
          <li>{t('A megszerzett bizonyítékokat a Bizonyítéktárban olvashatod el.')}</li>
          <li>{t('A Nyomozási feladatok a szükséges bizonyítékok után nyílnak meg. Minden döntés után bizonyítékkal is alá kell támasztanod.')}</li>
          <li>{t('Ha elakadsz, a feladványnál kérj tippet a Segítség kérése gombbal (feladványonként kettő, mindegyik pontlevonással jár).')}</li>
          <li>{t('Ha a kiállítóterem hat feladványát megoldottad, kimehetsz a múzeum előtti adventi vásárra; ott újabb hat feladvány vár.')}</li>
          <li>{t('Ha mind a tizenkét feladványt megoldottad, a kurátor irodájába léphetsz, ahol lezárhatod az ügyet: meg kell találnod a katalógus hamis bejegyzését.')}</li>
        </ol>
        <p className="small muted">{t('A „Játékbeli rekonstrukció” jelölésű szövegek kitaláltak; a „Forrás-összefoglaló” jelölésűek ellenőrzött források (Britannica, múzeumok, UNESCO, városi és néprajzi források) tényeit foglalják össze.')}</p>
      </Modal>
    );
  }

  if (kind === 'reading') return <Modal title={t('Olvasássegítő')} onClose={onClose}><ReadingPanel /></Modal>;

  // settings
  return (
    <Modal title={t('Beállítások')} onClose={onClose}>
      <h3>{t('Olvasássegítő (diszlexia)')}</h3>
      <ReadingPanel />
      <label className="toggle">
        <input type="checkbox" checked={s.reducedMotion} onChange={e => dispatch({ type: 'SET_REDUCED_MOTION', value: e.target.checked })} />
        {t('Csökkentett mozgás (animációk és hóesés kikapcsolása)')}
      </label>
      <h3>{t('Új játék')}</h3>
      {!confirmRestart
        ? <button className="btn-secondary" onClick={() => setConfirmRestart(true)}>{t('Újrakezdés…')}</button>
        : (
          <div className="confirm" role="alert">
            <p>{t('Biztosan újrakezded? A jelenlegi mentés törlődik.')}</p>
            <button className="btn-danger" onClick={() => { dispatch({ type: 'RESTART' }); setConfirmRestart(false); onClose(); }}>{t('Igen, újrakezdem')}</button>
            <button className="btn-ghost" onClick={() => setConfirmRestart(false)}>{t('Mégsem')}</button>
          </div>
        )}
      {!STUDENT && (<>
        <h3>Tanároknak</h3>
        <p className="small">A tanári nézet a megoldókulcsot és a helyi eredményexportot tartalmazza.</p>
        <button className="btn-secondary" onClick={onTeacher}>Tanári nézet megnyitása</button>
      </>)}
      <h3>{t('Forrásjelölés')}</h3>
      <ul className="small">{c.sources.map(x => <li key={x.id}><strong>{x.title}.</strong> {x.rights}</li>)}</ul>
      <p className="small muted">TEMPUS {c.version}{STUDENT ? t(' (diákváltozat)') : ''} – {t('a mentés (és az igazoláshoz megadott név) csak ezen az eszközön, a böngészőben tárolódik; semmi nem kerül szerverre.')}</p>
    </Modal>
  );
}
