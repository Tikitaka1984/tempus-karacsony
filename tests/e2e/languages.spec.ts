import { expect, test, type Page } from '@playwright/test';
import { readFileSync, writeFileSync } from 'node:fs';
import { EN } from '../../src/i18n.en';
import { DE } from '../../src/i18n.de';
import { IT } from '../../src/i18n.it';

type Pack = Record<string, any>; // eslint-disable-line @typescript-eslint/no-explicit-any
const UI: Record<string, Record<string, string>> = { en: EN, de: DE, it: IT };
const content = (code: string): Pack => JSON.parse(readFileSync(`content/karacsony/karacsony.${code}.json`, 'utf8'));
const esc = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const fill = (s: string, v: Record<string, string | number>) => Object.entries(v).reduce((a, [k, x]) => a.split(`{${k}}`).join(String(x)), s);

const shot = async (page: Page, name: string) => {
  await page.screenshot({ path: `docs/screenshots/${test.info().project.name}-${name}.png`, fullPage: false });
};
async function noHorizontalScroll(page: Page) {
  const { sw, iw } = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth }));
  expect(sw, 'nincs vízszintes görgetés').toBeLessThanOrEqual(iw);
}
async function startIn(page: Page, code: string) {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.getByTestId('lang-select').selectOption(code);
}

test('nyelvválasztó: a választás megmarad, játék közben is váltható', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  await startIn(page, 'en');
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  await expect(page.getByText('Christmas special – the history of Christmas')).toBeVisible();
  await page.getByTestId('lang-select').selectOption('de');
  await expect(page.getByRole('heading', { name: 'Los geht’s' })).toBeVisible();
  await page.reload();
  await expect(page.getByRole('button', { name: /^Die vertauschte Ausstellung/ })).toBeVisible();
  await page.getByRole('button', { name: /^Die vertauschte Ausstellung/ }).click();
  await expect(page.getByRole('heading', { name: 'Ausstellungssaal – „Die Geschichte von Weihnachten“', level: 2 })).toBeVisible();
  await noHorizontalScroll(page);
  await page.getByTestId('lang-select').selectOption('it');
  await expect(page.getByRole('heading', { name: 'Sala espositiva – «La storia del Natale»', level: 2 })).toBeVisible();
  await expect(page.getByRole('navigation', { name: 'Navigazione principale' })).toContainText('Prove');
  await page.getByTestId('lang-select').selectOption('hu');
  await expect(page.getByRole('heading', { name: 'Kiállítóterem – „A karácsony története”', level: 2 })).toBeVisible();
  await expect(page.locator('html')).toHaveAttribute('lang', 'hu');
  expect(errors).toEqual([]);
});

for (const code of ['en', 'de', 'it']) {
  test(`teljes végigjátszás (${code}): 130 pont és igazolás a választott nyelven`, async ({ page }) => {
    test.setTimeout(180_000);
    const tr = (hu: string, v: Record<string, string | number> = {}) => fill(UI[code][hu], v);
    const C = content(code);
    const P = C.puzzles, E = C.evidence, H = C.scenes.kiallitas.hotspots;
    const errors: string[] = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    const back = () => page.getByRole('button', { name: tr('Vissza a helyszínhez') }).click();
    const pick = async (map: [string, string][]) => { for (const [item, opt] of map) await page.getByLabel(item, { exact: true }).selectOption({ label: opt }); };
    const prove = async (evId: string) => {
      await page.getByRole('button', { name: tr('Döntés rögzítése') }).click();
      await page.getByRole('radio', { name: new RegExp(esc(E[evId].title)) }).check();
      await page.getByRole('button', { name: tr('Bizonyíték csatolása') }).click();
      await expect(page.getByText(tr('Megoldva.'), { exact: true })).toBeVisible();
      await back();
    };

    await startIn(page, code);
    await shot(page, `20-${code}-eligazitas`);
    await noHorizontalScroll(page);
    await page.getByRole('button', { name: new RegExp('^' + esc(C.chapter.title)) }).click();
    await expect(page.getByRole('heading', { name: C.scenes.kiallitas.title, level: 2 })).toBeVisible();
    for (const id of ['h-marton', 'h-lili', 'h-gyula', 'h-roma', 'h-terkep', 'h-tarlo', 'h-fa', 'h-xix', 'h-naptar', 'h-tablo', 'h-ujsag']) {
      await page.getByRole('navigation', { name: tr('A helyszín elemei') }).getByRole('button', { name: new RegExp('^' + esc(H[id].label)) }).click();
      await back();
    }
    await expect(page.getByRole('button', { name: new RegExp(tr('Bizonyítéktár')) }).first()).toContainText('11');

    await page.getByTestId('task-K1').click();
    for (const [i, id] of ['aurelianus', 'roma336', 'greccio', 'csendes', 'koszoru', 'kepeslap'].entries())
      await page.getByLabel(tr('Hányadik: {t}', { t: P.K1.items[id] })).selectOption(String(i + 1));
    await prove('E-roma');

    await page.getByTestId('task-K2').click();
    await pick((['naptar', 'greccio', 'kepeslap', 'windsor', 'nast', 'oberndorf'] as const).map((r, i) => [P.K2.left[`f${i + 1}`], P.K2.right[`r-${r}`]]));
    await noHorizontalScroll(page);
    await prove('E-leltar');

    await page.getByTestId('task-K3').click();
    await pick(([['betlehem', 7], ['roma', 5], ['myra', 1], ['oberndorf', 3], ['hamburg', 9], ['london', 4]] as const).map(([id, n]) => [P.K3.items[id], tr('{n}. pont', { n })]));
    await prove('E-terkep');

    await page.getByTestId('task-K4').click();
    await pick(([['hu', 'jezuska'], ['it', 'befana'], ['es', 'kiralyok'], ['nl', 'sinterklaas'], ['ru', 'moroz'], ['us', 'santa']] as const).map(([l, r]) => [P.K4.left[l], P.K4.right[`r-${r}`]]));
    await prove('E-ajandek');

    await page.getByTestId('task-K5').click();
    const fact = ['parlament', 'truce', 'miklos', 'wichern'];
    await pick(Object.entries(P.K5.items as Record<string, string>).map(([id, text]) => [text, P.K5.categories[fact.includes(id) ? 'teny' : 'legenda']]));
    await shot(page, `21-${code}-feladat`);
    await prove('E-tevhit');

    await page.getByTestId('task-K6').click();
    await page.getByRole('radio', { name: P.K6.choices.julian }).check();
    await prove('E-naptar');

    await page.getByTestId('go-katalogus').click();
    await expect(page.getByRole('heading', { name: C.scenes.katalogus.title, level: 2 })).toBeVisible();
    await page.getByTestId('open-final').click();
    await page.waitForTimeout(600);
    const F = C.chapter.finalCase;
    await page.locator('label.option', { hasText: F.statements.d }).click();
    await page.getByRole('button', { name: tr('Ez a hamis bejegyzés') }).click();
    await page.getByRole('checkbox', { name: new RegExp(esc(E['E-nast'].title)) }).check();
    await page.getByRole('checkbox', { name: new RegExp(esc(E['E-ujsag'].title)) }).check();
    await page.getByRole('button', { name: tr('Vádirat benyújtása') }).click();
    await expect(page.getByText(tr('Ügy lezárva.'), { exact: true })).toBeVisible();
    await expect(page.getByText(F.correctedRecord.slice(0, 40)).first()).toBeVisible();
    await page.getByRole('button', { name: tr('Eredménylap megnyitása') }).click();

    await expect(page.getByTestId('result-karacsony')).toContainText(tr('{a} / {b} pont • {st}', { a: 130, b: 130, st: tr('lezárva') }));
    await page.getByLabel(tr('Teljes név')).fill('Anna Kovács');
    await page.getByLabel(tr('Osztály')).fill('10.B');
    const cert = page.getByTestId('certificate');
    await expect(cert).toContainText(tr('Teljesítési igazolás'));
    await expect(cert).toContainText(`130 / 130 ${tr('pont')}`);
    await expect(cert).toContainText(tr('az ügy lezárva'));
    await expect(cert).toHaveAttribute('lang', code);
    await cert.scrollIntoViewIfNeeded();
    await shot(page, `22-${code}-igazolas`);
    await noHorizontalScroll(page);
    await page.getByRole('button', { name: tr('Igazolás képként') }).click();
    const img = page.getByTestId('cert-image').getByRole('img');
    await expect(img).toBeVisible();
    writeFileSync(`docs/screenshots/${test.info().project.name}-23-${code}-igazolas-kep.png`, Buffer.from((await img.getAttribute('src'))!.split(',')[1], 'base64'));
    expect(errors).toEqual([]);
  });
}
