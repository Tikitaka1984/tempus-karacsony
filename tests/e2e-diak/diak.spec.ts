import { expect, test } from '@playwright/test';

test('diákváltozat: tanári felület és megoldókulcs nélkül', async ({ page }) => {
  await page.goto('/#tanar');
  await expect(page.getByTestId('teacher')).toHaveCount(0);
  await expect(page.getByRole('button', { name: /^A hamis kalauz/ })).toBeVisible();
  await expect(page.getByText('Tanári nézet')).toHaveCount(0);
  await page.getByRole('button', { name: /^A hamis kalauz/ }).click();
  await page.getByRole('button', { name: 'Beállítások' }).click();
  await expect(page.getByRole('dialog')).toContainText('diákváltozat');
  await expect(page.getByRole('dialog')).not.toContainText('Tanári nézet');
  // a teljes, beágyazott forrásban sincs megoldás vagy magyarázat
  const src = await (await page.request.get('/')).text();
  expect(src).toContain('solution:`h:');
  expect(src).toMatch(/falseStatementId:`h:/);
  for (const leak of ['Diák neve', 'Megoldókulcs', 'solution:`veszprem`', 'falseStatementId:`b`', '"f1":"r-bory"', 'f1:`r-bory`',
    'A párizsi 1867-es évszám hamis',                                   // záró magyarázat
    'A pápai kastély és a komáromi erőd felesleges volt',               // K2 magyarázat
    'Az elterelő pontok: Mór (2), Sümeg (4) és Dunaújváros (6)',        // K1 magyarázat
    'windsori kastélyába (Viktória-minta).'])                          // kijavított bejegyzés
    expect(src, leak).not.toContain(leak);
});
