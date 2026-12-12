import type { Campaign, Hotspot, SaveState, Scene } from '../engine/types';
import { t } from '../i18n';
import { IconCheck, IconSearch } from './Icons';
import { asset } from '../engine/assets';
import { Snow } from './Festive';

function done(h: Hotspot, s: SaveState): boolean {
  const a = h.action;
  if (a.type === 'witness') return s.talkedWitnessIds.includes(a.witnessId);
  if (a.type === 'evidence') return s.evidenceIds.includes(a.evidenceId);
  return false;
}

export function SceneView({ scene, s, onSelect, reducedMotion }: { c: Campaign; scene: Scene; s: SaveState; onSelect: (h: Hotspot) => void; reducedMotion: boolean }) {
  return (
    <div className="scene-wrap">
      <figure className="scene" key={scene.id}>
        {scene.background && <img className="scene-bg" src={asset(scene.background)} alt="" aria-hidden="true" width={1600} height={900} data-testid="scene-bg" />}
        <img className={scene.background ? 'scene-overlay' : undefined} src={asset(reducedMotion ? scene.image.replace(/\.svg$/, '.still.svg') : scene.image)} alt={scene.imageAlt} width={1600} height={900} data-motion={reducedMotion ? 'still' : 'anim'} data-testid="scene-art" />
        <Snow reduced={reducedMotion} count={22} />
        {scene.hotspots.map(h => (
          <button
            key={h.id}
            type="button"
            className={`hotspot${done(h, s) ? ' hotspot-done' : ''}${reducedMotion ? '' : ' hotspot-anim'}`}
            style={{ left: `${h.x}%`, top: `${h.y}%` }}
            onClick={() => onSelect(h)}
            aria-label={h.label}
            data-testid={`hs-${h.id}`}
          >
            <span aria-hidden="true" className="hotspot-icon">{done(h, s) ? <IconCheck /> : <IconSearch />}</span>
            <span className="hotspot-label" aria-hidden="true">{h.label}</span>
          </button>
        ))}
      </figure>
      {scene.hotspots.length > 0 && (
        <nav className="hotspot-list" aria-label={t('A helyszín elemei')}>
          {scene.hotspots.map(h => (
            <button key={h.id} type="button" className={`chip${done(h, s) ? ' chip-done' : ''}`} onClick={() => onSelect(h)}>
              {done(h, s) ? '✓ ' : ''}{h.label}
            </button>
          ))}
        </nav>
      )}
    </div>
  );
}
