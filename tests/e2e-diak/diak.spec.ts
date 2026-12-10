import { expect, test } from '@playwright/test';

test('diákváltozat: tanári felület és megoldókulcs nélkül', async ({ page }) => {
  await page.goto('/#tanar');
  await expect(page.getByTestId('teacher')).toHaveCount(0);
  await expect(page.getByRole('button', { name: /^Az összekevert kiállítás/ })).toBeVisible();
  await expect(page.getByText('Tanári nézet')).toHaveCount(0);
  await page.getByRole('button', { name: /^Az összekevert kiállítás/ }).click();
  await page.getByRole('button', { name: 'Beállítások' }).click();
  await expect(page.getByRole('dialog')).toContainText('diákváltozat');
  await expect(page.getByRole('dialog')).not.toContainText('Tanári nézet');
  // a teljes, beágyazott forrásban sincs megoldás vagy magyarázat
  const src = await (await page.request.get('/')).text();
  expect(src).toContain('solution:`h:');
  expect(src).toMatch(/falseStatementId:`h:/);
  for (const leak of ['Diák neve', 'Megoldókulcs', 'solution:`julian`', 'falseStatementId:`d`', '"f1":"r-naptar"', 'f1:`r-naptar`',
    'ezt maga a vállalat is elismeri',                                  // záró magyarázat
    'Az adventi koszorú és a fegyverszünet felirata felesleges volt',   // K2 magyarázat
    'Az elterelő pontok: Párizs (2), Krakkó (6) és Athén (8)',          // K3 magyarázat
    'Haddon Sundblom festményeivel csak egységesítette',                // kijavított bejegyzés
    'as the company itself acknowledges',                               // angol záró magyarázat
    'The labels for the Advent wreath and the truce were not needed',   // angol K2 magyarázat
    'The distractor points: Paris (2)',                                 // angol K3 magyarázat
    'with Haddon Sundblom’s paintings, only standardised',
    'das räumt das Unternehmen selbst ein',                             // német záró magyarázat
    'Die Ablenkungspunkte: Paris (2)',                                  // német K3 magyarázat
    'come riconosce l’azienda stessa',                                  // olasz záró magyarázat
    'I punti di disturbo: Parigi (2)'])                                 // olasz K3 magyarázat             // angol kijavított bejegyzés
    expect(src, leak).not.toContain(leak);
});

test('diákváltozat angolul: nyelvváltó működik, megoldás továbbra sincs', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.getByTestId('lang-select').selectOption('en');
  await expect(page.getByRole('button', { name: /^The Mixed-up Exhibition/ })).toBeVisible();
  await expect(page.getByText('Tanári nézet')).toHaveCount(0);
});
