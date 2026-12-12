import { expect, test, type Page } from '@playwright/test';

const shot = async (page: Page, name: string) => {
  const project = test.info().project.name;
  await page.screenshot({ path: `docs/screenshots/${project}-${name}.png`, fullPage: false });
};

async function noHorizontalScroll(page: Page) {
  const { sw, iw } = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth }));
  expect(sw, 'nincs vízszintes görgetés').toBeLessThanOrEqual(iw);
}

const chip = (page: Page, name: string | RegExp) =>
  page.getByRole('navigation', { name: 'A helyszín elemei' }).getByRole('button', { name });

async function start(page: Page) {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.getByRole('button', { name: /^Az összekevert kiállítás/ }).click();
}

const back = (page: Page) => page.getByRole('button', { name: 'Vissza a helyszínhez' }).click();
const openTask = (page: Page, id: string) => page.getByTestId(`task-${id}`).click();
const visit = async (page: Page, names: (string | RegExp)[]) => { for (const n of names) { await chip(page, n).click(); await back(page); } };

async function prove(page: Page, evidence: RegExp) {
  await page.getByRole('radio', { name: evidence }).check();
  await page.getByRole('button', { name: 'Bizonyíték csatolása' }).click();
  await expect(page.getByText('Megoldva.')).toBeVisible();
  await back(page);
}
async function decideAndProve(page: Page, evidence: RegExp) {
  await page.getByRole('button', { name: 'Döntés rögzítése' }).click();
  await prove(page, evidence);
}
const pick = async (page: Page, map: [string, string][]) => { for (const [item, opt] of map) await page.getByLabel(item, { exact: true }).selectOption({ label: opt }); };

const ALL_ITEMS = [/^Fekete Márton/, /^Szabó Lili/, /^Horváth Gyula/, /^Római tabló/, /^Vándortérkép/, /^Középkori tárló/, /^Karácsonyfa/, /^Vitrin: XIX/, /^Vitrin: naptárak/, /^Az ajándékhozók/, /^Újságkivágás/];

async function solveAll(page: Page, opts: { mistakes?: boolean } = {}) {
  await visit(page, ALL_ITEMS);
  await expect(page.getByRole('button', { name: /Bizonyítéktár/ })).toContainText('11');

  await openTask(page, 'K1');
  for (const [i, t] of ['Aurelianus birodalmi rangra emeli a Legyőzhetetlen Nap kultuszát', 'Rómában már december 25-én ünneplik a karácsonyt',
    'Szent Ferenc élő betlehemet rendez Greccióban', 'Először csendül fel a „Csendes éj”', 'Wichern elkészíti az első adventi koszorút',
    'Megjelenik az első nyomtatott karácsonyi képeslap'].entries())
    await page.getByLabel(`Hányadik: ${t}`).selectOption(String(i + 1));
  await decideAndProve(page, /Római tabló/);

  await openTask(page, 'K2');
  await expect(page.locator('.match-row-photo img')).toHaveCount(6);
  await expect(page.locator('.match-row-photo img').first()).toHaveJSProperty('complete', true);
  await pick(page, [['1. kép', 'A 354-es római naptár decemberi lapja'], ['2. kép', 'Giotto freskója a grecciói betlehemről'],
    ['3. kép', 'Az első nyomtatott karácsonyi képeslap (1843)'], ['4. kép', 'Viktória és Albert karácsonyfája (1848)'],
    ['5. kép', 'Thomas Nast Mikulás-rajza (1881)'], ['6. kép', 'A Csendes éj-kápolna, Oberndorf']]);
  await page.locator('.match-row-photo').first().scrollIntoViewIfNeeded();
  await shot(page, '04-kepfelismeres');
  await noHorizontalScroll(page);
  await decideAndProve(page, /Márton leltára/);

  await openTask(page, 'K3');
  await expect(page.locator('.map-marker')).toHaveCount(9);
  await pick(page, [['Betlehem', '7. pont'], ['Róma', '5. pont'], ['Myra', '1. pont'], ['Oberndorf', '3. pont'], ['Hamburg', '9. pont'], ['London', '4. pont']]);
  await shot(page, '03-terkep');
  await decideAndProve(page, /A vándortérkép jelmagyarázata/);

  await openTask(page, 'K4');
  await pick(page, [['Magyarország', 'Szenteste a Jézuska'], ['Olaszország', 'Január 6-án a Befana, a jóságos öregasszony'],
    ['Spanyolország', 'Január 6-ra virradóra a háromkirályok'], ['Hollandia', 'December 5-én este Sinterklaas'],
    ['Oroszország', 'Szilveszterkor Gyed Moroz (Fagy apó)'], ['Egyesült Államok', 'December 25-re virradóra Santa Claus']]);
  await decideAndProve(page, /Az ajándékhozók tablója/);

  await openTask(page, 'K5');
  await pick(page, [['Angliában 1647-ben a parlament eltörölte a karácsony megünneplését.', 'Igazolt tény'], ['Cromwell egymaga tiltotta be a karácsonyt.', 'Legenda vagy tévhit'],
    ['1914 karácsonyán brit és német katonák a senki földjén találkoztak.', 'Igazolt tény'], ['A római Saturnalia december 25-én volt.', 'Legenda vagy tévhit'],
    ['Szent Miklós a kis-ázsiai Myra püspöke volt a 4. században.', 'Igazolt tény'], ['Luther Márton állította az első gyertyás karácsonyfát.', 'Legenda vagy tévhit'],
    ['Az első adventi koszorú 1839-ben készült Hamburgban.', 'Igazolt tény'], ['Brunszvik Teréz 1824-es fája bizonyítottan az első magyarországi karácsonyfa.', 'Legenda vagy tévhit']]);
  await shot(page, '05-teny-vagy-legenda');
  await decideAndProve(page, /Horváth tanár úr jegyzete/);

  await openTask(page, 'K6');
  if (opts.mistakes) {
    await page.getByRole('radio', { name: /vízkereszttel/ }).check();
    await page.getByRole('button', { name: 'Döntés rögzítése' }).click();
    await expect(page.getByRole('alert')).toContainText('naptárvitrin');
    await page.getByRole('button', { name: /Segítség kérése/ }).click();
    await expect(page.getByText('Éva 1. tippje:')).toBeVisible();
  }
  await page.getByRole('radio', { name: /Julián-naptár/ }).check();
  await noHorizontalScroll(page);
  await decideAndProve(page, /A naptárvitrin felirata/);
}

async function closeCase(page: Page, mistakes: boolean) {
  await page.getByTestId('go-katalogus').click();
  await expect(page.getByRole('heading', { name: /A kurátor irodája/, level: 2 })).toBeVisible();
  await page.getByTestId('open-final').click();
  await page.waitForTimeout(600); // a felcsúszó panel animációja
  await page.locator('label.option', { hasText: 'a Coca-Cola 1931-es reklámja' }).click();
  await page.getByRole('button', { name: 'Ez a hamis bejegyzés' }).click();
  await page.getByRole('checkbox', { name: /Lili tárlatvezetői jegyzete/ }).check();
  if (mistakes) {
    await page.getByRole('checkbox', { name: /A naptárvitrin felirata/ }).check();
    await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
    await expect(page.getByRole('alert')).toContainText('Lili jegyzete');
    await page.getByRole('checkbox', { name: /A naptárvitrin felirata/ }).uncheck();
  }
  await page.getByRole('checkbox', { name: /Újságkivágás/ }).check();
  await shot(page, '06-lezaras');
  await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
  await expect(page.getByText('Ügy lezárva.')).toBeVisible();
  await expect(page.getByText(/19\. században Thomas Nast rajzai/).first()).toBeVisible();
  await page.getByRole('button', { name: 'Eredménylap megnyitása' }).click();
}

test('teljes játékút hibás válasszal, segítséggel, lezárással és igazolással', async ({ page }) => {
  test.setTimeout(180_000);
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });

  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await expect(page.getByRole('heading', { name: 'Éva' })).toBeVisible();
  await shot(page, '01-eligazitas');
  await noHorizontalScroll(page);
  await page.getByRole('button', { name: /^Az összekevert kiállítás/ }).click();
  await expect(page.getByRole('heading', { name: 'Kiállítóterem – „A karácsony története”', level: 2 })).toBeVisible();
  await page.waitForTimeout(700);
  await shot(page, '02-kiallitas');
  await noHorizontalScroll(page);

  await solveAll(page, { mistakes: true });

  await closeCase(page, true);

  const results = page.getByTestId('results');
  await expect(results).toBeVisible();
  // K6: döntés 2. próbára (5) + bizonyíték (5) − 1 tipp (2) = 8; a többi 5 × 15 = 75; záró: 10 + 30/2 = 25 → 108
  await expect(page.locator('.score-num')).toHaveText('108');
  await expect(page.getByTestId('result-karacsony')).toContainText('108 / 130 pont • lezárva');
  await shot(page, '07-eredmenylap');
  await noHorizontalScroll(page);

  if (process.env.TEMPUS_DIAK) {
    await expect(page.getByRole('button', { name: 'Eredmény mentése (JSON)' })).toHaveCount(0);
  } else {
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Eredmény mentése (JSON)' }).click();
    expect((await download).suggestedFilename()).toMatch(/^tempus-eredmeny-.*\.json$/);
  }

  await expect(page.getByTestId('certificate')).toHaveCount(0);
  await page.getByLabel('Teljes név').fill('Kovács Ádám');
  await page.getByLabel('Osztály').fill('10.B');
  const cert = page.getByTestId('certificate');
  await expect(cert).toBeVisible();
  await expect(cert).toContainText('108 / 130 pont');
  const code = (await page.getByTestId('cert-code').textContent())!.trim();
  expect(code).toMatch(/^[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}$/);
  await page.getByRole('button', { name: 'Igazolás képként' }).click();
  const img = page.getByTestId('cert-image').getByRole('img');
  await expect(img).toBeVisible();
  expect(await img.getAttribute('src')).toMatch(/^data:image\/png;base64,/);
  await img.scrollIntoViewIfNeeded();
  await shot(page, '08-igazolas-kepkent');
  await noHorizontalScroll(page);
  const png = page.waitForEvent('download');
  await page.getByRole('button', { name: 'Letöltés fájlként' }).click();
  const pngFile = await png;
  expect(pngFile.suggestedFilename()).toBe('tempus-igazolas-kovacs-adam.png');
  await pngFile.saveAs(`docs/screenshots/${test.info().project.name}-09-igazolas-letoltott.png`);

  if (!process.env.TEMPUS_DIAK) {
    await page.goto('/#tanar');
    await page.getByLabel('Diák neve').fill('kovacs adam');
    await page.getByLabel('Ellenőrző kód').fill(code);
    await page.getByRole('button', { name: 'Ellenőrzés' }).click();
    await expect(page.getByTestId('verify-ok')).toContainText('108 / 130');
    await page.getByLabel('Diák neve').fill('Nagy Péter');
    await page.getByRole('button', { name: 'Ellenőrzés' }).click();
    await expect(page.getByRole('alert')).toContainText('nem érvényes');
  }

  const restart = page.getByRole('button', { name: /Újrakezdés gyakorlásként/ });
  if (process.env.TEMPUS_DIAK) {
    await restart.scrollIntoViewIfNeeded();
    await restart.click();
    await expect(page.getByRole('alert')).toContainText('előbb töltsd le');
    await page.getByRole('button', { name: 'Igen, újrakezdem' }).click();
    await expect(page.getByRole('button', { name: /^Az összekevert kiállítás/ })).toBeVisible();
  }
  expect(errors).toEqual([]);
});

test('hibátlan játékút: 130 pont', async ({ page }) => {
  test.setTimeout(180_000);
  await start(page);
  await solveAll(page);
  await closeCase(page, false);
  await expect(page.getByTestId('result-karacsony')).toContainText('130 / 130 pont • lezárva');
});

test('olvasássegítő: betűtípus és felolvasás működik', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.getByRole('button', { name: /Olvasássegítő \(diszlexia\)/ }).click();
  const dlg = page.getByRole('dialog', { name: 'Olvasássegítő' });
  await dlg.getByRole('radio', { name: /OpenDyslexic/ }).check();
  await dlg.getByRole('checkbox', { name: /Felolvasás/ }).check();
  await page.keyboard.press('Escape');
  expect(await page.evaluate(() => getComputedStyle(document.body).fontFamily)).toContain('OpenDyslexic');
  await expect(page.getByRole('button', { name: 'Az eligazítás felolvasása' })).toBeVisible();
  await noHorizontalScroll(page);
});

test('a mentés frissítés után helyreáll', async ({ page }) => {
  await start(page);
  await chip(page, /^Fekete Márton/).click();
  await back(page);
  await chip(page, /^Vándortérkép/).click();
  await page.reload();
  await expect(page.getByRole('heading', { name: 'Kiállítóterem – „A karácsony története”', level: 2 })).toBeVisible();
  await expect(page.getByRole('button', { name: /Bizonyítéktár/ })).toContainText('2');
  await expect(chip(page, /Fekete Márton/)).toContainText('✓');
});

test('sérült mentés: tájékoztatás és biztonságos újrakezdés', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.setItem('tempus-karacsony.save.v1', '{sérült'));
  await page.reload();
  await expect(page.getByRole('status')).toContainText('A mentés sérült volt');
  await expect(page.getByRole('button', { name: /^Az összekevert kiállítás/ })).toBeVisible();
});

test('zárolt feladvány és a kurátori iroda nem érhető el idő előtt', async ({ page }) => {
  await start(page);
  await openTask(page, 'K5');
  await expect(page.getByText('Ez a feladvány még zárolt.')).toBeVisible();
  await back(page);
  await page.getByRole('button', { name: /Térkép|Helyszínek/ }).first().click();
  const dialog = page.getByRole('dialog');
  await expect(dialog.locator('li', { hasText: 'kurátor irodája' })).toContainText('előbb oldd meg');
  await expect(dialog.locator('li', { hasText: 'kurátor irodája' }).getByRole('button', { name: 'Ugrás' })).toHaveCount(0);
});

test('tanári nézet: megoldókulcs és fotók', async ({ page }) => {
  test.skip(!!process.env.TEMPUS_DIAK, 'a diákváltozatban nincs');
  await page.goto('/#tanar');
  const t = page.getByTestId('teacher');
  await expect(t).toBeVisible();
  await expect(t).toContainText('Melyik kép, melyik tárgy?');
  await expect(t).toContainText('Kiállítás: A vándortérkép');
  await expect(t).toContainText('a Coca-Cola 1931-es reklámja');
  await shot(page, '10-tanari-nezet');
  await noHorizontalScroll(page);
});

test('telefonon a vizsgálat felcsúszó panelben nyílik; minden érintési célpont elég nagy', async ({ page }) => {
  test.skip(!['mobil-360x800', 'iphone-390x844', 'fekvo-844x390'].includes(test.info().project.name), 'csak telefonos nézet');
  await start(page);
  await page.getByTestId('hs-h-marton').tap();
  const panel = page.getByTestId('panel');
  await expect(panel).toHaveClass(/sheet/);
  await expect(panel).toContainText('leszedte a feliratokat');
  await shot(page, '11-mobil-panel');
  await page.getByRole('button', { name: 'Panel bezárása' }).click({ position: { x: 20, y: 20 } });
  await expect(panel).not.toHaveClass(/sheet/);
  const small = await page.evaluate(() => Array.from(document.querySelectorAll('button, select, .option'))
    .filter(el => { const r = el.getBoundingClientRect(); return r.width > 0 && (r.width < 43.5 || r.height < 43.5); })
    .map(el => (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 30)));
  expect(small).toEqual([]);
  await noHorizontalScroll(page);
});

test('karácsonyi hangulat: zene be/ki, hóesés, mozgáscsökkentésnél nincs hó', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await expect(page.getByTestId('snow')).toBeVisible();
  const music = page.getByTestId('music-btn');
  await expect(music).toHaveAttribute('aria-pressed', 'false');
  await music.click();
  await expect(music).toHaveAttribute('aria-pressed', 'true');
  expect(await page.evaluate(() => localStorage.getItem('tempus.zene'))).toBe('1');
  await shot(page, '00-karacsonyi-eligazitas');
  await music.click();
  await expect(music).toHaveAttribute('aria-pressed', 'false');
  await page.getByRole('button', { name: /^Az összekevert kiállítás/ }).click();
  await expect(page.getByTestId('music-btn')).toBeVisible();
  await expect(page.locator('.scene [data-testid="snow"]')).toHaveCount(1);
  await expect(page.getByTestId('scene-art')).toHaveAttribute('data-motion', 'anim');
  const loaded = await page.getByTestId('scene-art').evaluate(img => (img as HTMLImageElement).complete && (img as HTMLImageElement).naturalWidth > 0);
  expect(loaded, 'az animált jelenetkép betöltődik').toBe(true);
  expect(await page.getByTestId('scene-bg').evaluate(img => (img as HTMLImageElement).complete && (img as HTMLImageElement).naturalWidth === 1600), 'a festett háttérkép betöltődik').toBe(true);
  await page.waitForTimeout(800);
  await shot(page, '01-papirkivagas-jelenet');
  await noHorizontalScroll(page);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.reload();
  await expect(page.getByTestId('snow')).toHaveCount(0);
  await expect(page.getByTestId('scene-art')).toHaveAttribute('data-motion', 'still');
  expect(await page.getByTestId('scene-art').evaluate(img => (img as HTMLImageElement).naturalWidth > 0)).toBe(true);
});
