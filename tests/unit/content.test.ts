import { campaign, contentErrors, validateCampaign } from '../../src/engine/content';
import type { Campaign } from '../../src/engine/types';

describe('tartalomcsomag', () => {
  it('nincs hibás hivatkozás', () => expect(contentErrors).toEqual([]));

  it('terjedelem: kiállítóterem + adventi vásár + kurátori iroda, 12 feladvány és 1 záró ügy – 60–80 percre méretezve', () => {
    expect(campaign.chapters.map(ch => ch.id)).toEqual(['karacsony']);
    expect(campaign.scenes.map(s => s.id)).toEqual(['kiallitas', 'vasar', 'katalogus']);
    expect(campaign.puzzles.map(p => p.id)).toEqual(['K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7', 'K8', 'K9', 'K10', 'K11', 'K12']);
    expect(campaign.puzzles.slice(0, 6).every(p => p.sceneId === 'kiallitas')).toBe(true);
    expect(campaign.puzzles.slice(6).every(p => p.sceneId === 'vasar')).toBe(true);
    expect(campaign.witnesses).toHaveLength(6);
    expect(campaign.puzzles.map(p => p.type)).toEqual(['order', 'match', 'map', 'match', 'classify', 'choice', 'map', 'order', 'match', 'match', 'classify', 'classify']);
  });

  it('a vásár forrásainak kulcsadatai szerepelnek', () => {
    const all = JSON.stringify(campaign).toLowerCase();
    ['Striezelmarkt', '1434', '1310', '1570', '1678', '1628', '1296', '1908', 'Gerhard Lang', '2011', 'Borbála', 'Luca', 'regölés', 'aprószentek', 'Butterbrief', '1474', '1491',
      '1558', 'pozsonyi kifli', '2023', '1932', 'szaloncukor', 'Lucia', 'Tió', 'San Gregorio Armeno']
      .forEach(x => expect(all, x).toContain(x.toLowerCase()));
  });

  it('a források kulcsadatai szerepelnek', () => {
    const all = JSON.stringify(campaign).toLowerCase();
    ['336', '354', 'Saturnalia', 'december 17', 'Aurelianus', '274', 'Greccio', '1223', 'Myra', 'december 6', 'Csendes éj', '1818', 'Oberndorf', 'Joseph Mohr', 'Gruber',
      'Wichern', '1839', 'Hamburg', 'Henry Cole', 'Horsley', '1843', 'Windsor', '1848', 'Brunszvik', '1828', 'Thomas Nast', '1881', 'Sundblom', '1931', 'Julián', 'január 7',
      '1647', 'parlament', '1914', 'Befana', 'Sinterklaas', 'Gyed Moroz', 'Jézuska']
      .forEach(x => expect(all, x).toContain(x.toLowerCase()));
  });

  it('képfelismerés: a képek a projektben vannak, és sem a felirat, sem az alt szöveg nem árulja el a megoldást', async () => {
    const { assetExists } = await import('../../src/engine/assets');
    const photos = campaign.puzzles.flatMap(p => (p.type === 'match' ? p.left : p.type === 'choice' ? p.choices : []).filter(x => x.image));
    expect(photos.length).toBe(6);
    photos.forEach(ph => {
      expect(assetExists(ph.image!), ph.image).toBe(true);
      expect(ph.text).toMatch(/^\d\. kép$/);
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
