import { campaign, campaignFor, validateCampaign } from '../../src/engine/content';
import { EN } from '../../src/i18n.en';
import { DE } from '../../src/i18n.de';
import { IT } from '../../src/i18n.it';
import { getLang, setLang, t } from '../../src/i18n';

/** A szöveges levelek útvonal szerint (azonosítók és képek nélkül). */
function leaves(o: unknown, path = '', out: Record<string, string> = {}): Record<string, string> {
  if (typeof o === 'string') out[path] = o;
  else if (Array.isArray(o)) o.forEach((x, i) => leaves(x, `${path}/${(x as { id?: string })?.id ?? i}`, out));
  else if (o && typeof o === 'object') for (const [k, v] of Object.entries(o)) leaves(v, `${path}/${k}`, out);
  return out;
}
const SKIP = /\/background$|\/(requires\w*|evidence(Accepted|MustInclude|AlsoRelevant))\/\d+$|\/(id|portrait|image|era|type|sceneId|startSceneId|chapterId|mapId|map|topicId|sourceId|book|label|version|witnessId|evidenceId|puzzleId|requires\w*|evidence(Accepted|MustInclude|AlsoRelevant)|givesEvidence|falseStatementId|solution\w*|closesChapter|title)$|\/solution\/|\/markers\//;
const SAME_OK = /^(TEMPUS|Roma|Hamburg|Oberndorf|Myra|London|Saturnalia \(Britannica\)|Greccio, 1223 \(Britannica\)|Windsor, 1848 \(Illustrated London News\)|Myra|Oberndorf|Hamburg|London|Lexend|Márton Fekete|Lili Szabó|Gyula Horváth)$/;

describe.each(['en', 'de', 'it'] as const)('%s nyelvű tartalom', lang => {
  const campaignEn = campaignFor(lang);

  it('az angol kampány érvényes, és a szerkezete (azonosítók, megoldások) azonos a magyarral', () => {
    expect(validateCampaign(campaignEn)).toEqual([]);
    const strip = (c: typeof campaign) => JSON.stringify(c.puzzles.map(p => [p.id, p.type, (p as { solution?: unknown }).solution]));
    expect(strip(campaignEn)).toBe(strip(campaign));
    expect(campaignEn.evidence.map(e => e.id)).toEqual(campaign.evidence.map(e => e.id));
  });

  it('minden tanulói szöveg le van fordítva (nem maradt magyar)', () => {
    const hu = leaves(campaign), en = leaves(campaignEn);
    const left = Object.keys(hu).filter(k => !SKIP.test(k) && /[a-záéíóöőúüű]{3}/i.test(hu[k]) && en[k] === hu[k] && !SAME_OK.test(hu[k]));
    expect(left).toEqual([]);
  });

  it('a címek is lefordítva jelennek meg', () => {
    const want = { en: 'Why 7 January?', de: 'Warum der 7. Januar?', it: 'Perché il 7 gennaio?' }[lang];
    expect(campaignEn.puzzles.find(p => p.id === 'K6')!.title).toBe(want);
  });
});

describe('felületi szótárak', () => {
  afterEach(() => setLang('hu'));

  it('t(): magyarul a kulcs, angolul a fordítás, helyőrzőkkel', () => {
    expect(t('Bizonyítéktár')).toBe('Bizonyítéktár');
    setLang('en');
    expect(getLang()).toBe('en');
    expect(t('Bizonyítéktár')).toBe('Evidence');
    expect(t('Haladás: {a} / {b} feladat', { a: 2, b: 7 })).toBe('Progress: 2 / 7 tasks');
    expect(document.documentElement.lang).toBe('en');
  });

  it('a három szótár kulcsai azonosak, helyőrzőik egyeznek a magyar kulcséival', () => {
    const ph = (s: string) => (s.match(/\{\w+\}/g) ?? []).sort().join();
    for (const d of [EN, DE, IT]) {
      expect(Object.keys(d).sort()).toEqual(Object.keys(EN).sort());
      for (const [k, v] of Object.entries(d)) expect([k, ph(v)]).toEqual([k, ph(k)]);
    }
  });

  it('németül és olaszul is fordít', () => {
    setLang('de'); expect(t('Bizonyítéktár')).toBe('Beweise');
    setLang('it'); expect(t('Bizonyítéktár')).toBe('Prove');
  });
});
