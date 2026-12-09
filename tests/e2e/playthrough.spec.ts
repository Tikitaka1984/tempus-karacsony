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
  await page.getByRole('button', { name: /^A hamis kalauz/ }).click();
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

const ALL_ITEMS = [/^Szabó Réka/, /^Molnár Bence/, /^Clara Hoffmann/, /^Falitérkép/, /^Rendezvénynaptár/, /^Könyvespolc/, /^Prospektusállvány/, /^Kék mappa/, /^Laptop a pulton/, /^Termékvitrin/];

async function solveAll(page: Page, opts: { mistakes?: boolean } = {}) {
  await visit(page, ALL_ITEMS);
  await expect(page.getByRole('button', { name: /Bizonyítéktár/ })).toContainText('10');

  await openTask(page, 'K1');
  await expect(page.locator('.map-marker')).toHaveCount(9);
  await pick(page, [['Székesfehérvár', '3. pont'], ['Veszprém', '1. pont'], ['Tatabánya', '8. pont'], ['Pápa', '7. pont'], ['Komárom', '5. pont'], ['Zirc', '9. pont']]);
  await shot(page, '03-terkep');
  await decideAndProve(page, /A régió falitérképe/);

  await openTask(page, 'K2');
  await expect(page.locator('.match-row-photo img')).toHaveCount(6);
  await expect(page.locator('.match-row-photo img').first()).toHaveJSProperty('complete', true);
  await pick(page, [['1. fotó', 'Bory-vár, Székesfehérvár'], ['2. fotó', 'Gorsium, Tác'], ['3. fotó', 'Sümegi vár'],
    ['4. fotó', 'Ciszterci apátság, Zirc'], ['5. fotó', 'Tatai vár'], ['6. fotó', 'Turul-emlékmű, Tatabánya']]);
  await page.locator('.match-row-photo').first().scrollIntoViewIfNeeded();
  await shot(page, '04-kepfelismeres');
  await noHorizontalScroll(page);
  await decideAndProve(page, /A kalauz fotóarchívuma/);

  await openTask(page, 'K3');
  await pick(page, [['Gorsium–Herculia romjai', 'Fejér megye'], ['Brunszvik-kastély, Martonvásár', 'Fejér megye'], ['Csókakő vára', 'Fejér megye'],
    ['Herendi Porcelánmanufaktúra', 'Veszprém megye'], ['Somló-hegy', 'Veszprém megye'], ['Szent Mauríciusz-monostor, Bakonybél', 'Veszprém megye'],
    ['Monostori Erőd', 'Komárom-Esztergom megye'], ['Kamalduli remeteség, Majk', 'Komárom-Esztergom megye']]);
  await decideAndProve(page, /Fejér megye látnivalói/);

  await openTask(page, 'K4');
  await pick(page, [['Mór', 'Borvidék, amelynek jelképe az ezerjó'], ['Somló', 'Bazalt tanúhegy borvidéke, jellegzetes fajtája a juhfark'],
    ['Herend', 'Világhírű porcelánmanufaktúra'], ['Pápa', 'Kékfestő múzeum és működő műhely'],
    ['Magyarpolány', 'Nemzetközileg ismert passiójáték a Kálvária-dombon'], ['Bakonybél', 'Csillagvizsgáló, a csillagturizmus központja']]);
  await decideAndProve(page, /A termékvitrin ismertető kártyái/);

  await openTask(page, 'K5');
  for (const [i, t] of ['Floralia, Tác', 'Tatai Patara Történelmi Fesztivál', 'Királyi Napok, Székesfehérvár', 'Móri Bornapok', 'Tatai Vadlúd Sokadalom'].entries())
    await page.getByLabel(`Hányadik: ${t}`).selectOption(String(i + 1));
  await decideAndProve(page, /A rendezvénynaptár/);

  await openTask(page, 'K6');
  await expect(page.locator('label.option-photo')).toHaveCount(4);
  if (opts.mistakes) {
    await page.locator('label.option-photo', { hasText: 'B kép' }).click();
    await page.getByRole('button', { name: 'Döntés rögzítése' }).click();
    await expect(page.getByRole('alert')).toContainText('királyoké');
    await page.getByRole('button', { name: /Segítség kérése/ }).click();
    await expect(page.getByText('Anna 1. tippje:')).toBeVisible();
  }
  await page.locator('label.option-photo', { hasText: 'A kép' }).click();
  await expect(page.locator('label.option-photo.selected')).toHaveCount(1);
  await shot(page, '05-kiralynek-varosa');
  await noHorizontalScroll(page);
  await decideAndProve(page, /Helytörténeti kötet/);
}

test('teljes játékút hibás válasszal, segítséggel, lezárással és igazolással', async ({ page }) => {
  test.setTimeout(180_000);
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });

  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await expect(page.getByRole('heading', { name: 'Anna' })).toBeVisible();
  await shot(page, '01-eligazitas');
  await noHorizontalScroll(page);
  await page.getByRole('button', { name: /^A hamis kalauz/ }).click();
  await expect(page.getByRole('heading', { name: 'A székesfehérvári Tourinform-iroda', level: 2 })).toBeVisible();
  await shot(page, '02-iroda');
  await noHorizontalScroll(page);

  await solveAll(page, { mistakes: true });

  await page.getByTestId('go-korrektura').click();
  await expect(page.getByRole('heading', { name: /Korrektúra/, level: 2 })).toBeVisible();
  await page.getByTestId('open-final').click();
  await page.waitForTimeout(600); // a felcsúszó panel animációja
  await page.locator('label.option', { hasText: 'az 1867-es párizsi világkiállításon' }).click();
  await page.getByRole('button', { name: 'Ez a hamis bejegyzés' }).click();
  await page.getByRole('checkbox', { name: /Szórólap a herendi manufaktúrából/ }).check();
  await page.getByRole('checkbox', { name: /Komárom-Esztergom megye látnivalói/ }).check();
  await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
  await expect(page.getByRole('alert')).toContainText('világkiállítást');
  await page.getByRole('checkbox', { name: /Komárom-Esztergom megye látnivalói/ }).uncheck();
  await page.getByRole('checkbox', { name: /Bence idegenvezetői jegyzete/ }).check();
  await shot(page, '06-lezaras');
  await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
  await expect(page.getByText('Ügy lezárva.')).toBeVisible();
  await expect(page.getByText(/1851-es londoni világkiállításon/).first()).toBeVisible();
  await page.getByRole('button', { name: 'Eredménylap megnyitása' }).click();

  const results = page.getByTestId('results');
  await expect(results).toBeVisible();
  // K6: döntés 2. próbára (5) + bizonyíték (5) − 1 tipp (2) = 8; a többi 5 × 15 = 75; záró: 10 + 30/2 = 25 → 108
  await expect(page.locator('.score-num')).toHaveText('108');
  await expect(page.getByTestId('result-regio')).toContainText('108 / 130 pont • lezárva');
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
  await page.getByLabel('Osztály').fill('13.T');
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
    await expect(page.getByRole('button', { name: /^A hamis kalauz/ })).toBeVisible();
  }
  expect(errors).toEqual([]);
});

test('hibátlan játékút: 130 pont', async ({ page }) => {
  test.setTimeout(180_000);
  await start(page);
  await solveAll(page);
  await page.getByTestId('go-korrektura').click();
  await page.getByTestId('open-final').click();
  await page.waitForTimeout(600);
  await page.locator('label.option', { hasText: 'az 1867-es párizsi világkiállításon' }).click();
  await page.getByRole('button', { name: 'Ez a hamis bejegyzés' }).click();
  await page.getByRole('checkbox', { name: /Szórólap a herendi manufaktúrából/ }).check();
  await page.getByRole('checkbox', { name: /Veszprém megye látnivalói/ }).check();
  await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
  await expect(page.getByText('Ügy lezárva.')).toBeVisible();
  await page.getByRole('button', { name: 'Eredménylap megnyitása' }).click();
  await expect(page.getByTestId('result-regio')).toContainText('130 / 130 pont • lezárva');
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
  await chip(page, /^Szabó Réka/).click();
  await back(page);
  await chip(page, /^Falitérkép/).click();
  await page.reload();
  await expect(page.getByRole('heading', { name: 'A székesfehérvári Tourinform-iroda', level: 2 })).toBeVisible();
  await expect(page.getByRole('button', { name: /Bizonyítéktár/ })).toContainText('2');
  await expect(chip(page, /Szabó Réka/)).toContainText('✓');
});

test('sérült mentés: tájékoztatás és biztonságos újrakezdés', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.setItem('tempus-kozepdunantul.save.v1', '{sérült'));
  await page.reload();
  await expect(page.getByRole('status')).toContainText('A mentés sérült volt');
  await expect(page.getByRole('button', { name: /^A hamis kalauz/ })).toBeVisible();
});

test('zárolt feladvány és a korrektúraterem nem érhető el idő előtt', async ({ page }) => {
  await start(page);
  await openTask(page, 'K3');
  await expect(page.getByText('Ez a feladvány még zárolt.')).toBeVisible();
  await back(page);
  await page.getByRole('button', { name: /Térkép|Helyszínek/ }).first().click();
  const dialog = page.getByRole('dialog');
  await expect(dialog.locator('li', { hasText: 'Korrektúra' })).toContainText('előbb oldd meg');
  await expect(dialog.locator('li', { hasText: 'Korrektúra' }).getByRole('button', { name: 'Ugrás' })).toHaveCount(0);
});

test('tanári nézet: megoldókulcs és fotók', async ({ page }) => {
  test.skip(!!process.env.TEMPUS_DIAK, 'a diákváltozatban nincs');
  await page.goto('/#tanar');
  const t = page.getByTestId('teacher');
  await expect(t).toBeVisible();
  await expect(t).toContainText('Melyik fotó, melyik helyszín?');
  await expect(t).toContainText('Tk. 7. fejezet: 7.1. táblázat');
  await expect(t).toContainText('az 1867-es párizsi világkiállításon');
  await shot(page, '10-tanari-nezet');
  await noHorizontalScroll(page);
});

test('telefonon a vizsgálat felcsúszó panelben nyílik; minden érintési célpont elég nagy', async ({ page }) => {
  test.skip(!['mobil-360x800', 'iphone-390x844', 'fekvo-844x390'].includes(test.info().project.name), 'csak telefonos nézet');
  await start(page);
  await page.getByTestId('hs-h-reka').tap();
  const panel = page.getByTestId('panel');
  await expect(panel).toHaveClass(/sheet/);
  await expect(panel).toContainText('feliratokat valaki összekeverte');
  await shot(page, '11-mobil-panel');
  await page.getByRole('button', { name: 'Panel bezárása' }).click({ position: { x: 20, y: 20 } });
  await expect(panel).not.toHaveClass(/sheet/);
  const small = await page.evaluate(() => Array.from(document.querySelectorAll('button, select, .option'))
    .filter(el => { const r = el.getBoundingClientRect(); return r.width > 0 && (r.width < 43.5 || r.height < 43.5); })
    .map(el => (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 30)));
  expect(small).toEqual([]);
  await noHorizontalScroll(page);
});
