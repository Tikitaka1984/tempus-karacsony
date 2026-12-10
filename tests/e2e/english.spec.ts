import { expect, test, type Page } from '@playwright/test';
import { writeFileSync } from 'node:fs';

const shot = async (page: Page, name: string) => {
  await page.screenshot({ path: `docs/screenshots/${test.info().project.name}-${name}.png`, fullPage: false });
};
async function noHorizontalScroll(page: Page) {
  const { sw, iw } = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth }));
  expect(sw, 'no horizontal scroll').toBeLessThanOrEqual(iw);
}
const chip = (page: Page, name: string | RegExp) =>
  page.getByRole('navigation', { name: 'Items in this location' }).getByRole('button', { name });
const back = (page: Page) => page.getByRole('button', { name: 'Back to the location' }).click();
const openTask = (page: Page, id: string) => page.getByTestId(`task-${id}`).click();
const pick = async (page: Page, map: [string, string][]) => { for (const [item, opt] of map) await page.getByLabel(item, { exact: true }).selectOption({ label: opt }); };
async function decideAndProve(page: Page, evidence: RegExp) {
  await page.getByRole('button', { name: 'Submit decision' }).click();
  await page.getByRole('radio', { name: evidence }).check();
  await page.getByRole('button', { name: 'Attach evidence' }).click();
  await expect(page.getByText('Solved.')).toBeVisible();
  await back(page);
}

async function startEnglish(page: Page) {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.getByTestId('lang-btn').click();
}

test('language switch: English briefing, kept after reload, switchable back in the game', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  await startEnglish(page);
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  await expect(page.getByText('Christmas special – the history of Christmas')).toBeVisible();
  await expect(page.getByRole('heading', { name: 'Start' })).toBeVisible();
  await shot(page, '12-english-briefing');
  await noHorizontalScroll(page);
  await page.reload();
  await expect(page.getByRole('button', { name: /^The Mixed-up Exhibition/ })).toBeVisible();
  await page.getByRole('button', { name: /^The Mixed-up Exhibition/ }).click();
  await expect(page.getByRole('heading', { name: 'Exhibition hall – “The History of Christmas”', level: 2 })).toBeVisible();
  await expect(page.getByRole('navigation', { name: 'Main navigation' })).toContainText('Evidence');
  await noHorizontalScroll(page);
  await page.getByTestId('lang-btn').click();
  await expect(page.getByRole('heading', { name: 'Kiállítóterem – „A karácsony története”', level: 2 })).toBeVisible();
  await expect(page.locator('html')).toHaveAttribute('lang', 'hu');
  expect(errors).toEqual([]);
});

test('full English playthrough: 130 points and an English certificate', async ({ page }) => {
  test.setTimeout(180_000);
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await startEnglish(page);
  await page.getByRole('button', { name: /^The Mixed-up Exhibition/ }).click();

  for (const n of [/^Márton Fekete/, /^Lili Szabó/, /^Gyula Horváth/, /^Roman panel/, /^Travel map/, /^Medieval display case/, /^Christmas tree/, /^Cabinet: 19th/, /^Cabinet: calendars/, /^The gift-bringers/, /^Newspaper cutting/]) {
    await chip(page, n).click(); await back(page);
  }
  await expect(page.getByRole('button', { name: /Evidence/ }).first()).toContainText('11');

  await openTask(page, 'K1');
  for (const [i, t] of ['Aurelian raises the cult of the Unconquered Sun to imperial rank', 'Christmas is already celebrated on 25 December in Rome',
    'Saint Francis stages a living nativity scene at Greccio', '“Silent Night” is performed for the first time', 'Wichern makes the first Advent wreath',
    'The first printed Christmas card appears'].entries())
    await page.getByLabel(`Position: ${t}`).selectOption(String(i + 1));
  await decideAndProve(page, /Roman panel/);

  await openTask(page, 'K2');
  await pick(page, [['Picture 1', 'December page of the Roman calendar of 354'], ['Picture 2', 'Giotto’s fresco of the crib at Greccio'],
    ['Picture 3', 'The first printed Christmas card (1843)'], ['Picture 4', 'Victoria and Albert’s Christmas tree (1848)'],
    ['Picture 5', 'Thomas Nast’s drawing of Santa Claus (1881)'], ['Picture 6', 'The Silent Night Chapel, Oberndorf']]);
  await noHorizontalScroll(page);
  await decideAndProve(page, /Márton’s inventory/);

  await openTask(page, 'K3');
  await pick(page, [['Bethlehem', 'Point 7'], ['Rome', 'Point 5'], ['Myra', 'Point 1'], ['Oberndorf', 'Point 3'], ['Hamburg', 'Point 9'], ['London', 'Point 4']]);
  await decideAndProve(page, /Key to the travel map/);

  await openTask(page, 'K4');
  await pick(page, [['Hungary', 'On Christmas Eve, the Little Jesus (Jézuska)'], ['Italy', 'On 6 January, the Befana, the kind old woman'],
    ['Spain', 'On the night before 6 January, the Three Kings'], ['The Netherlands', 'On the evening of 5 December, Sinterklaas'],
    ['Russia', 'On New Year’s Eve, Ded Moroz (Grandfather Frost)'], ['United States', 'On the night before 25 December, Santa Claus']]);
  await decideAndProve(page, /The gift-bringers’ panel/);

  await openTask(page, 'K5');
  await pick(page, [['In England in 1647 Parliament abolished the celebration of Christmas.', 'Proven fact'], ['Cromwell banned Christmas all by himself.', 'Legend or myth'],
    ['At Christmas 1914 British and German soldiers met in no man’s land.', 'Proven fact'], ['The Roman Saturnalia was on 25 December.', 'Legend or myth'],
    ['Saint Nicholas was bishop of Myra in Asia Minor in the 4th century.', 'Proven fact'], ['Martin Luther put up the first Christmas tree with candles.', 'Legend or myth'],
    ['The first Advent wreath was made in Hamburg in 1839.', 'Proven fact'], ['Teréz Brunszvik’s tree of 1824 is proven to be the first Christmas tree in Hungary.', 'Legend or myth']]);
  await shot(page, '13-english-task');
  await decideAndProve(page, /Mr Horváth’s notes/);

  await openTask(page, 'K6');
  await page.getByRole('radio', { name: /Julian calendar/ }).check();
  await decideAndProve(page, /Label of the calendar cabinet/);

  await page.getByTestId('go-katalogus').click();
  await expect(page.getByRole('heading', { name: /The curator’s office/, level: 2 })).toBeVisible();
  await page.getByTestId('open-final').click();
  await page.waitForTimeout(600);
  await page.locator('label.option', { hasText: 'invented by a Coca-Cola advertisement' }).click();
  await page.getByRole('button', { name: 'This is the false entry' }).click();
  await page.getByRole('checkbox', { name: /Lili’s guide notes/ }).check();
  await page.getByRole('checkbox', { name: /Newspaper cutting/ }).check();
  await page.getByRole('button', { name: 'Submit your case' }).click();
  await expect(page.getByText('Case closed.')).toBeVisible();
  await expect(page.getByText(/shaped in the 19th century by the drawings of Thomas Nast/).first()).toBeVisible();
  await page.getByRole('button', { name: 'Open the results' }).click();

  await expect(page.getByTestId('result-karacsony')).toContainText('130 / 130 points • closed');
  await page.getByLabel('Full name').fill('Anna Smith');
  await page.getByLabel('Class').fill('10.B');
  const cert = page.getByTestId('certificate');
  await expect(cert).toContainText('Certificate of completion');
  await expect(cert).toContainText('130 / 130 points');
  await expect(cert).toContainText('case closed');
  await cert.scrollIntoViewIfNeeded();
  await shot(page, '14-english-certificate');
  await page.getByRole('button', { name: 'Certificate as image' }).click();
  const img = page.getByTestId('cert-image').getByRole('img');
  await expect(img).toBeVisible();
  const b64 = (await img.getAttribute('src'))!.split(',')[1];
  writeFileSync(`docs/screenshots/${test.info().project.name}-15-english-certificate-image.png`, Buffer.from(b64, 'base64'));
  await noHorizontalScroll(page);
  expect(errors).toEqual([]);
});
