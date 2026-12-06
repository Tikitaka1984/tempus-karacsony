import { expect, test } from '@playwright/test';

test('diákváltozat: tanári felület és megoldókulcs nélkül', async ({ page }) => {
  await page.goto('/#tanar');
  await expect(page.getByTestId('teacher')).toHaveCount(0);
  await expect(page.getByRole('button', { name: /^Talpra állás/ })).toBeVisible();
  await expect(page.getByText('Tanári nézet')).toHaveCount(0);
  await page.getByRole('button', { name: /^Talpra állás/ }).click();
  await page.getByRole('button', { name: 'Beállítások' }).click();
  await expect(page.getByRole('dialog')).toContainText('diákváltozat');
  await expect(page.getByRole('dialog')).not.toContainText('Tanári nézet');
  // a teljes, beágyazott forrásban sincs megoldás vagy magyarázat
  const src = await (await page.request.get('/')).text();
  expect(src).toContain('solution:`h:');
  expect(src).toMatch(/falseStatementId:`h:/);
  for (const leak of ['Diák neve', 'Megoldókulcs', 'solution:`ketharmad`', 'falseStatementId:`b`',
    'zsoldos alapon szervezett hadsereget engedélyezett',          // 1920-as záró magyarázat
    'A 100 ezer fős létszám a Németországgal kötött',              // 1920-as záró magyarázat
    'sok helyen az új határ mentén, összefüggő tömbben',           // T01-1 magyarázat
    'Pozsony és Nyitra Szlovákia része maradt',                    // 1930-as záró magyarázat
    'A kompromisszumként a trónt nem töltötték be'])
    expect(src, leak).not.toContain(leak);
});
