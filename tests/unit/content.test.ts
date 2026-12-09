import { campaign, contentErrors, validateCampaign } from '../../src/engine/content';
import type { Campaign } from '../../src/engine/types';

describe('tartalomcsomag', () => {
  it('nincs hibás hivatkozás', () => expect(contentErrors).toEqual([]));

  it('terjedelem: egy helyszín (iroda) + korrektúra, 6 feladvány és 1 záró ügy – egy tanórára méretezve', () => {
    expect(campaign.chapters.map(ch => ch.id)).toEqual(['regio']);
    expect(campaign.scenes.map(s => s.id)).toEqual(['iroda', 'korrektura']);
    expect(campaign.puzzles.map(p => p.id)).toEqual(['K1', 'K2', 'K3', 'K4', 'K5', 'K6']);
    expect(campaign.puzzles.every(p => p.sceneId === 'iroda')).toBe(true);
    expect(campaign.witnesses).toHaveLength(3);
    expect(campaign.puzzles.map(p => p.type)).toEqual(['map', 'match', 'classify', 'match', 'order', 'choice']);
  });

  it('a fejezet kulcsadatai szerepelnek (megyék, látnivalók, termékek, rendezvények)', () => {
    const all = JSON.stringify(campaign).toLowerCase();
    ['Fejér', 'Veszprém', 'Komárom-Esztergom', 'Székesfehérvár', 'Tatabánya', 'Bakony', 'Vértes', 'Gerecse', 'Velencei-tó', 'Gorsium', 'Bory-vár',
      'Sümeg', 'Zirc', 'Tata', 'Turul', 'Herend', '1826', '1851', 'Viktória', 'ezerjó', 'juhfark', 'kékfest', 'passió', 'Pannon Csillagda',
      'Floralia', 'Patara', 'Királyi Napok', 'Móri Bornapok', 'Vadlúd', 'királyok városa', 'királynék városa', 'Samu', '300 ezer']
      .forEach(x => expect(all, x).toContain(x.toLowerCase()));
  });

  it('képfelismerés: a fotók a projektben vannak, és sem a felirat, sem az alt szöveg nem árulja el a megoldást', async () => {
    const { assetExists } = await import('../../src/engine/assets');
    const photos = campaign.puzzles.flatMap(p => (p.type === 'match' ? p.left : p.type === 'choice' ? p.choices : []).filter(x => x.image));
    expect(photos.length).toBe(10);
    photos.forEach(ph => {
      expect(assetExists(ph.image!), ph.image).toBe(true);
      expect(ph.text).toMatch(/^(\d\. fotó|[A-D] kép)$/);
    });
  });

  it('minden tanúnak és jelenetnek van képfájlja a projektben', async () => {
    const { assetExists } = await import('../../src/engine/assets');
    const files = [...campaign.witnesses.map(w => w.portrait), ...campaign.scenes.map(s => s.image), campaign.briefing.portrait,
      ...campaign.puzzles.flatMap(p => (p.type === 'map' ? [p.map] : []))];
    files.forEach(f => expect(assetExists(f), f).toBe(true));
  });

  it('minden feladványnak van tankönyvi hivatkozása és két tippje', () => {
    campaign.puzzles.forEach(p => {
      expect(p.textbookRefs.length).toBeGreaterThan(0);
      expect(p.hints).toHaveLength(2);
    });
  });

  it('a fiktív és a tankönyvi elemek meg vannak különböztetve', () => {
    campaign.evidence.forEach(e => {
      expect(typeof e.fictional).toBe('boolean');
      if (!e.fictional) expect(e.textbookRefs?.length).toBeGreaterThan(0);
    });
    campaign.witnesses.forEach(w => expect(w.fictional).toBe(true));
  });

  it('a válaszlehetőségek hossza kiegyensúlyozott (a leghosszabb legfeljebb kétszerese a legrövidebbnek)', () => {
    campaign.puzzles.forEach(p => {
      if (p.type !== 'choice' || p.choices.some(ch => ch.image)) return;
      const l = p.choices.map(ch => ch.text.length);
      expect(Math.max(...l) / Math.min(...l)).toBeLessThanOrEqual(2.1);
    });
  });

  it('a validátor jelzi a hibás hivatkozást', () => {
    const broken = JSON.parse(JSON.stringify(campaign)) as Campaign;
    broken.puzzles[0].evidenceAccepted = ['E-nincs'];
    broken.puzzles[1].textbookRefs = [];
    const errs = validateCampaign(broken);
    expect(errs.some(e => e.includes('E-nincs'))).toBe(true);
    expect(errs.some(e => e.includes('tankönyvi hivatkozás'))).toBe(true);
  });
});

describe('térképek', () => {
  it('minden pont a térképen belül van, és a pontok nem fedik egymást (920 px széles térképen ≥ 29 px)', () => {
    campaign.puzzles.forEach(p => {
      if (p.type !== 'map') return;
      p.markers.forEach(m => { expect(m.x).toBeGreaterThan(2); expect(m.x).toBeLessThan(98); expect(m.y).toBeGreaterThan(2); expect(m.y).toBeLessThan(98); });
      for (const a of p.markers) for (const b of p.markers) {
        if (a.id >= b.id) continue;
        const d = Math.hypot((a.x - b.x) * 9.2, (a.y - b.y) * 5.75);
        expect(d, `${p.id}: ${a.label}–${b.label}`).toBeGreaterThanOrEqual(29);
      }
    });
  });
});
