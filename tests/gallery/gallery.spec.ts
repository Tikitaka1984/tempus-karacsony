import { test, type Page } from '@playwright/test';
import fs from 'node:fs';
import type { Campaign, SaveState } from '../../src/engine/types';

// A tartalmat közvetlenül a JSON-fájlokból olvassuk (a játék ugyanígy fűzi össze: reformkor, majd 1848–49).
const read = (f: string) => JSON.parse(fs.readFileSync(f, 'utf8'));
const meta = read('content/campaign.json');
const packs = [read('content/reform/reform.json'), read('content/szabadsag/szabadsag.json')];
const campaign = {
  id: meta.id, version: meta.version,
  chapters: packs.map(p => p.chapter), scenes: packs.flatMap(p => p.scenes), witnesses: packs.flatMap(p => p.witnesses),
  evidence: packs.flatMap(p => p.evidence), puzzles: packs.flatMap(p => p.puzzles)
} as unknown as Campaign;
const sceneOf = (_c: Campaign, id: string) => campaign.scenes.find(x => x.id === id)!;
const blank = () => ({ stage: 'decision', decisionAttempts: 0, evidenceAttempts: 0, hintsUsed: 0, decisionPoints: 0, evidencePoints: 0 });
function newGame(c: Campaign, now: number): SaveState {
  return {
    schemaVersion: 2, campaignId: c.id, campaignVersion: c.version, startedAt: now, briefingSeen: false,
    currentSceneId: c.chapters[0].startSceneId, evidenceIds: [], talkedWitnessIds: [], visitedSceneIds: [],
    puzzles: Object.fromEntries(c.puzzles.map(p => [p.id, blank()])), finals: Object.fromEntries(c.chapters.map(ch => [ch.id, blank()])),
    finished: false, reducedMotion: true, journal: []
  } as unknown as SaveState;
}

const OUT = 'docs/galeria';
fs.mkdirSync(OUT, { recursive: true });
const manifest: { file: string; kind: string; id: string; title: string; scene: string }[] = [];

function stateUpTo(puzzleIndex: number, sceneId: string): SaveState {
  const s = newGame(campaign, Date.now());
  s.briefingSeen = true;
  s.currentSceneId = sceneId;
  s.evidenceIds = campaign.evidence.map(e => e.id);
  s.talkedWitnessIds = campaign.witnesses.map(w => w.id);
  s.visitedSceneIds = campaign.scenes.map(x => x.id);
  campaign.puzzles.slice(0, puzzleIndex).forEach(p => {
    s.puzzles[p.id] = { stage: 'done', decisionAttempts: 1, evidenceAttempts: 1, hintsUsed: 0, decisionPoints: 10, evidencePoints: 5 } as SaveState['puzzles'][string];
  });
  return s;
}

async function load(page: Page, s: SaveState) {
  await page.goto('/');
  await page.evaluate(v => { localStorage.clear(); localStorage.setItem('tempus-szabadsag.save.v1', v); }, JSON.stringify(s));
  await page.reload();
}

// a panel teljes hosszában: a görgethető tartalmat kiterítjük és a panelt fényképezzük
async function panelShot(page: Page, file: string) {
  await page.addStyleTag({ content: `.toast{display:none!important} .map-box{min-width:0!important}` });
  const panel = page.getByTestId('panel');
  const h = await panel.evaluate(el => {
    let max = el.scrollHeight;
    el.querySelectorAll('*').forEach(n => { const e = n as HTMLElement; if (e.scrollHeight > e.clientHeight + 4) max = Math.max(max, e.scrollHeight); });
    return max;
  });
  await page.setViewportSize({ width: 1366, height: Math.max(768, h + 160) });
  await page.waitForTimeout(250);
  await panel.screenshot({ path: `${OUT}/${file}` });
  await page.setViewportSize({ width: 1366, height: 768 });
}

test('helyszínek és feladványok', async ({ page }) => {
  // eligazítás
  await page.goto('/'); await page.evaluate(() => localStorage.clear()); await page.reload();
  await page.waitForTimeout(300);
  await page.screenshot({ path: `${OUT}/00-eligazitas.png` });
  manifest.push({ file: '00-eligazitas.png', kind: 'eligazitas', id: '', title: 'Eligazítás és időkapu', scene: '' });

  const seenScene = new Set<string>();
  for (const [i, p] of campaign.puzzles.entries()) {
    const sc = sceneOf(campaign, p.sceneId);
    await load(page, stateUpTo(i, sc.id));
    if (!seenScene.has(sc.id)) {
      seenScene.add(sc.id);
      const f = `${String(manifest.length).padStart(2, '0')}-helyszin-${sc.id}.png`;
      await page.waitForTimeout(300);
      await page.screenshot({ path: `${OUT}/${f}` });
      manifest.push({ file: f, kind: 'helyszin', id: sc.id, title: sc.title, scene: sc.id });
    }
    await page.getByTestId(`task-${p.id}`).click();
    const f = `${String(manifest.length).padStart(2, '0')}-feladvany-${p.id}.png`;
    await panelShot(page, f);
    manifest.push({ file: f, kind: 'feladvany', id: p.id, title: p.title, scene: sc.id });
  }

  // záró ügyek
  for (const ch of campaign.chapters) {
    const arch = campaign.scenes.find(x => x.chapterId === ch.id && x.closesChapter)!;
    const s = stateUpTo(campaign.puzzles.length, arch.id);
    await load(page, s);
    let f = `${String(manifest.length).padStart(2, '0')}-helyszin-${arch.id}.png`;
    await page.waitForTimeout(300);
    await page.screenshot({ path: `${OUT}/${f}` });
    manifest.push({ file: f, kind: 'helyszin', id: arch.id, title: arch.title, scene: arch.id });
    await page.getByTestId('open-final').click();
    f = `${String(manifest.length).padStart(2, '0')}-zaro-${ch.id}.png`;
    await panelShot(page, f);
    manifest.push({ file: f, kind: 'zaro', id: ch.finalCase.id, title: ch.finalCase.title, scene: arch.id });
  }
  fs.writeFileSync(`${OUT}/manifest.json`, JSON.stringify(manifest, null, 2));
});

