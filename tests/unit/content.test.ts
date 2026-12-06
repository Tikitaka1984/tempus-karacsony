import { campaign, contentErrors, validateCampaign } from '../../src/engine/content';
import type { Campaign } from '../../src/engine/types';

describe('tartalomcsomag', () => {
  it('nincs hibás hivatkozás', () => expect(contentErrors).toEqual([]));

  it('terjedelem: 1920–1931 (3 helyszín, 9 feladvány) és 1931–1939 (3 helyszín, 9 feladvány), térképpel', () => {
    expect(campaign.chapters.map(ch => ch.id)).toEqual(['talpra', 'jobbra']);
    expect(campaign.scenes.filter(s => s.era === 'talpra').map(s => s.id)).toEqual(['trianon', 'nemzetgyules', 'szabadsagter']);
    expect(campaign.scenes.filter(s => s.era === 'jobbra').map(s => s.id)).toEqual(['piac', 'kavehaz', 'kassa']);
    expect(campaign.puzzles.map(p => p.id)).toEqual(['T01-1', 'T01-2', 'T01-3', 'T02-1', 'T02-2', 'T02-3', 'T03-1', 'T03-2', 'T03-3',
      'J01-1', 'J01-2', 'J01-3', 'J02-1', 'J02-2', 'J02-3', 'J03-1', 'J03-2', 'J03-3']);
    expect(campaign.witnesses).toHaveLength(18);
    expect(campaign.chapters.map(ch => ch.seal)).toEqual(['1920', '1938']);
  });

  it('az érettségi minimumkövetelmény fogalmai, személyei, topográfiája és évszámai szerepelnek', () => {
    const all = JSON.stringify(campaign).toLowerCase();
    ['konszolidáció', 'antiszemit', 'numerus clausus', 'földreform', 'népszövetségi kölcsön', 'pengő', 'Magyar Nemzeti Bank', 'revízió',
      'irredent', 'kultúrfölény', 'agrárolló', 'népi mozgalom', 'nyilas', 'nyílt', 'titkos', 'zsidótörvény', 'győri program', 'első bécsi döntés',
      'Teleki Pál', 'Bethlen István', 'Klebelsberg Kunó', 'Gömbös Gyula', 'Imrédy Béla', 'Szent-Györgyi Albert', 'Horthy Miklós',
      'Felvidék', 'Kárpátalja', 'Csehszlovákia', 'Románia', '1920. június 4', '1920. március 1', '1927', '1932', '1938. november 2', '1939 márciusában']
      .forEach(x => expect(all, x).toContain(x.toLowerCase()));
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
      if (p.type !== 'choice') return;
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
