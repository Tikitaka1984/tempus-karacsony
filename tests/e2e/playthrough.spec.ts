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

async function start(page: Page, gate: RegExp = /^Talpra állás/) {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.getByRole('button', { name: gate }).click();
}

const back = (page: Page) => page.getByRole('button', { name: 'Vissza a helyszínhez' }).click();
const openTask = (page: Page, id: string) => page.getByTestId(`task-${id}`).click();
const visit = async (page: Page, names: (string | RegExp)[]) => { for (const n of names) { await chip(page, n).click(); await back(page); } };

async function decideAndProve(page: Page, evidence: RegExp | RegExp[]) {
  await page.getByRole('button', { name: 'Döntés rögzítése' }).click();
  if (Array.isArray(evidence)) {
    for (const e of evidence) await page.getByRole('checkbox', { name: e }).check();
    await page.getByRole('button', { name: 'Bizonyítékok csatolása' }).click();
  } else {
    await page.getByRole('radio', { name: evidence }).check();
    await page.getByRole('button', { name: 'Bizonyíték csatolása' }).click();
  }
  await expect(page.getByText('Megoldva.')).toBeVisible();
  await back(page);
}
const classify = async (page: Page, map: [string, string][]) => { for (const [item, cat] of map) await page.getByLabel(item, { exact: true }).selectOption({ label: cat }); };
const orderItems = async (page: Page, items: string[]) => { for (const [i, t] of items.entries()) await page.getByLabel(`Hányadik: ${t}`).selectOption(String(i + 1)); };


async function solveTrianon(page: Page) {
  await visit(page, [/Fazekas Ödön/, /Claire Dubois/, /Szilágyi Gerő/, /Táblázat a falon/, /Szerződés az asztalon/]);
  await openTask(page, 'T01-1');
  await page.getByRole('radio', { name: /^A terület 71,4%-a/ }).check();
  await decideAndProve(page, /A békeszerződés következményei számokban/);
  await openTask(page, 'T01-2');
  await classify(page, [['Felvidék', 'Csehszlovákia'], ['Kárpátalja (Ruszinszkó)', 'Csehszlovákia'], ['Erdély', 'Románia'], ['Partium', 'Románia'],
    ['Bácska', 'Szerb–Horvát–Szlovén Királyság'], ['Muraköz', 'Szerb–Horvát–Szlovén Királyság'], ['Nyugat-Magyarország egy sávja (Burgenland)', 'Ausztria']]);
  await shot(page, '03-besorolas');
  await decideAndProve(page, /Jegyzőkönyv a megszállt területekről/);
  await openTask(page, 'T01-3');
  await expect(page.locator('.map-marker')).toHaveCount(12);
  for (const [name, n] of [['Pozsony', '2'], ['Kassa', '4'], ['Kolozsvár', '1'], ['Temesvár', '6'], ['Szabadka', '9'], ['Sopron', '8'], ['Budapest', '5']])
    await page.getByLabel(name, { exact: true }).selectOption({ label: `${n}. pont` });
  await shot(page, '04-terkep');
  await decideAndProve(page, /Szilágyi Gerő vázlata/);
}

async function solveNemzetgyules(page: Page, opts: { mistakes?: boolean } = {}) {
  await page.getByTestId('go-nemzetgyules').click();
  await expect(page.getByRole('heading', { name: 'A nemzetgyűlés ülésterme', level: 2 })).toBeVisible();
  await visit(page, [/Bodnár Klára/, /Varga Imre/, /Kelemen Ákos/, /Törvénykötet a padon/, /Faliújság a folyosón/]);
  await openTask(page, 'T02-1');
  if (opts.mistakes) {
    await page.getByRole('radio', { name: /^Az 1920-as választás után az ország köztársaság lett/ }).check();
    await page.getByRole('button', { name: 'Döntés rögzítése' }).click();
    await expect(page.getByRole('alert')).toContainText('ideiglenes');
    await page.getByRole('button', { name: /Segítség kérése/ }).click();
    await expect(page.getByText('Livia 1. tippje:')).toBeVisible();
  }
  await page.getByRole('radio', { name: /^A trónkérdésben nem volt egyetértés/ }).check();
  if (opts.mistakes) {
    await page.getByRole('button', { name: 'Döntés rögzítése' }).click();
    await page.getByRole('checkbox', { name: /Az 1920. évi I. törvény/ }).check();
    await page.getByRole('checkbox', { name: /A békeszerződés következményei számokban/ }).check();
    await page.getByRole('button', { name: 'Bizonyítékok csatolása' }).click();
    await expect(page.getByRole('alert')).toContainText('időrendje kell');
    await page.getByRole('checkbox', { name: /A békeszerződés következményei számokban/ }).uncheck();
    await page.getByRole('checkbox', { name: /A nemzetgyűlés jegyzőjének időrendje/ }).check();
    await page.getByRole('button', { name: 'Bizonyítékok csatolása' }).click();
    await expect(page.getByText('Megoldva.')).toBeVisible();
    await back(page);
  } else {
    await decideAndProve(page, [/Az 1920. évi I. törvény/, /A nemzetgyűlés jegyzőjének időrendje/]);
  }
  await openTask(page, 'T02-2');
  await classify(page, [['A törvényt kihirdetés előtt egyszer visszaküldheti megfontolásra.', 'Joga volt hozzá'], ['Kinevezi a miniszterelnököt.', 'Joga volt hozzá'],
    ['Berekesztheti az országgyűlést, de akkor új választást kell kiírnia.', 'Joga volt hozzá'], ['Nemesi címet adományozhat.', 'Nem volt joga hozzá'],
    ['Végleg megakadályozhatja, hogy egy elfogadott törvény hatályba lépjen.', 'Nem volt joga hozzá'], ['Megkoronáztathatja magát, ha az országgyűlés kétharmada támogatja.', 'Nem volt joga hozzá']]);
  await decideAndProve(page, /Az 1920. évi I. törvény/);
  await openTask(page, 'T02-3');
  await orderItems(page, ['Nemzetgyűlési választás', 'Horthy Miklós kormányzóvá választása', 'A trianoni békeszerződés aláírása', 'Bethlen István miniszterelnök lesz',
    'IV. Károly második visszatérési kísérlete', 'A Habsburg-ház trónfosztása', 'A Bethlen–Peyer-paktum']);
  await shot(page, '05-idorend');
  await decideAndProve(page, /A nemzetgyűlés jegyzőjének időrendje/);
}

async function solveSzabadsagter(page: Page) {
  await page.getByTestId('go-szabadsagter').click();
  await visit(page, [/Rosta Endre/, /Juhász Ilona/, /Pintér Lajos/, /Hirdetőoszlop/, /Napilap a padon/]);
  await shot(page, '06-szabadsagter');
  await openTask(page, 'T03-1');
  for (const [l, r] of [
    ['Konszolidáció', 'A háború és a forradalmak utáni rend, a politikai és gazdasági élet megszilárdítása.'],
    ['Numerus clausus', 'Az 1920-as törvény, amely a felsőoktatásba felvehetők számát vallási-származási alapon is korlátozta.'],
    ['Kultúrfölény', 'Klebelsberg célja: a kultúra és a tudomány terén kell fölényt szerezni a szomszédokkal szemben.'],
    ['Revízió', 'A békeszerződés felülvizsgálata, az elcsatolt területek visszaszerzése.'],
    ['Népszövetségi kölcsön', 'Az 1924-es nemzetközi hitel, amely az államháztartás rendbetételét segítette.']])
    await page.getByLabel(l, { exact: true }).selectOption({ label: r });
  await decideAndProve(page, /A Nemzeti Bank közleménye/);
  await openTask(page, 'T03-2');
  await classify(page, [['Az Egységes Párt létrehozása', 'Belpolitika'], ['A nyílt szavazás vidéken (1922)', 'Belpolitika'],
    ['A Magyar Nemzeti Bank megalapítása', 'Gazdaság'], ['A pengő bevezetése (1927)', 'Gazdaság'],
    ['Tanyasi iskolák építése (1926-tól)', 'Kultúra és oktatás'], ['Magyar intézetek (Collegium Hungaricum) külföldön', 'Kultúra és oktatás'],
    ['Barátsági szerződés Olaszországgal (1927)', 'Külpolitika'], ['Belépés a Népszövetségbe', 'Külpolitika']]);
  await decideAndProve(page, [/A Nemzeti Bank közleménye/, /Választási hirdetmény, 1922/]);
  await openTask(page, 'T03-3');
  await page.getByRole('radio', { name: /^A vidéki nyílt szavazás a kormánypárt győzelmét/ }).check();
  await decideAndProve(page, /Választási hirdetmény, 1922/);
}

async function solveJobbra(page: Page) {
  await visit(page, [/Kis Bálint/, /Horváth Jenő/, /Szőke Margit/, /Ártábla a piacon/, /Kifüggesztett hirdetmény/]);
  await openTask(page, 'J01-1');
  await page.getByRole('radio', { name: /^A mezőgazdasági termékek ára sokkal gyorsabban esett/ }).check();
  await decideAndProve(page, /A vásártéri ártábla/);
  await openTask(page, 'J01-2');
  const j012 = ['Zuhannak a gabonaárak a világpiacon.', 'A gazdák bevétele csökken, eladósodnak.', 'Visszaesik az ipari termékek iránti kereslet.',
    'Az ipar termelése visszaesik, nő a munkanélküliség.', 'Megszűnnek a külföldi hitelek, bankzárlat.', 'Megszorítások; Bethlen István lemond.'];
  await orderItems(page, [j012[0], j012[2], j012[1], j012[3], j012[4], j012[5]]);
  await page.getByRole('button', { name: 'Döntés rögzítése' }).click();
  await expect(page.getByRole('alert')).toContainText('pénztárosnő');
  await orderItems(page, j012);
  await decideAndProve(page, /Szőke Margit feljegyzése/);
  await openTask(page, 'J01-3');
  await page.getByRole('radio', { name: /^Elfogyott a jegybank devizatartaléka/ }).check();
  await decideAndProve(page, /Hatósági hirdetmény, 1931. július/);

  await page.getByTestId('go-kavehaz').click();
  await visit(page, [/Dénes Pál/, /Major Teréz/, /Lukács Béla/, /Újságtartó/, /Újságkivágások a falon/]);
  await shot(page, '11-kavehaz');
  await openTask(page, 'J02-1');
  await classify(page, [['Egységes Párt', 'Bethlen István (1921–1931)'], ['Megállapodás a szociáldemokratákkal (1921)', 'Bethlen István (1921–1931)'],
    ['Barátsági szerződés Olaszországgal (1927)', 'Bethlen István (1921–1931)'], ['Nemzeti Munkaterv (1932)', 'Gömbös Gyula (1932–1936)'],
    ['Nemzeti Egység Pártja', 'Gömbös Gyula (1932–1936)'], ['„Öncélú nemzeti állam” jelszava', 'Gömbös Gyula (1932–1936)']]);
  await decideAndProve(page, [/Napilap, 1932. október/, /Újságkivágások a falon/]);
  await openTask(page, 'J02-2');
  for (const [l, r] of [['Gömbös Gyula', 'Meghirdette a Nemzeti Munkatervet.'], ['Darányi Kálmán', 'Győrben bejelentette az egymilliárd pengős fejlesztési programot.'],
    ['Imrédy Béla', 'A Nemzeti Bank korábbi elnökeként lett miniszterelnök; kormánya alatt fogadták el az első zsidótörvényt.'],
    ['Szálasi Ferenc', 'A nyilaskeresztes (hungarista) mozgalom vezetője.'], ['Szent-Györgyi Albert', 'A C-vitamin kutatásáért Nobel-díjat kapott (1937).']])
    await page.getByLabel(l, { exact: true }).selectOption({ label: r });
  await decideAndProve(page, /Dénes Pál jegyzetei a politikusokról/);
  await openTask(page, 'J02-3');
  await page.getByRole('radio', { name: /^Ötéves, egymilliárd pengős fejlesztési terv/ }).check();
  await decideAndProve(page, /A győri program bejelentése, 1938/);

  await page.getByTestId('go-kassa').click();
  await visit(page, [/Nagy Ilona/, /Takács Gyula/, /Dr. Kertész Pál/, /Kifüggesztett határozat/, /Törvénylap/]);
  await shot(page, '12-kassa');
  await openTask(page, 'J03-1');
  await expect(page.locator('.map-marker')).toHaveCount(10);
  for (const [name, n] of [['Kassa', '1'], ['Komárom', '4'], ['Ungvár', '3'], ['Losonc', '5'], ['Pozsony', '6'], ['Huszt', '7']])
    await page.getByLabel(name, { exact: true }).selectOption({ label: `${n}. pont` });
  await shot(page, '13-terkep');
  await decideAndProve(page, /Takács hadnagy hadi vázlata/);
  await openTask(page, 'J03-2');
  await classify(page, [['A vallási hovatartozást vette alapul.', 'Első zsidótörvény'], ['A kamarákban és a vállalatoknál legfeljebb 20% lehetett a zsidók aránya.', 'Első zsidótörvény'],
    ['Imrédy Béla kormánya idején fogadták el (1938).', 'Első zsidótörvény'], ['Származási alapon határozta meg, ki számít zsidónak.', 'Második zsidótörvény'],
    ['A kikeresztelkedett zsidó származásúakra is vonatkozott.', 'Második zsidótörvény'], ['Teleki Pál kormánya idején fogadták el (1939).', 'Második zsidótörvény']]);
  await decideAndProve(page, [/Országos Törvénytár/, /Dénes Pál jegyzetei/]);
  await openTask(page, 'J03-3');
  await orderItems(page, ['Bankzárlat, Bethlen István lemondása', 'Gömbös Gyula miniszterelnök lesz', 'A győri program bejelentése', 'Az első bécsi döntés',
    'Kárpátalja birtokbavétele', 'A második zsidótörvény elfogadása']);
  await decideAndProve(page, /Az első bécsi döntés \(kivonat\)/);
}

test('1920–1931: teljes játékút hibás válaszokkal, segítséggel, lezárással és igazolással', async ({ page }) => {
  test.setTimeout(180_000);
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });

  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await shot(page, '01-eligazitas');
  await noHorizontalScroll(page);
  await page.getByRole('button', { name: /^Talpra állás/ }).click();
  await expect(page.getByRole('heading', { name: 'A Nagy-Trianon kastély', level: 2 })).toBeVisible();
  await shot(page, '02-trianon');
  await noHorizontalScroll(page);

  await solveTrianon(page);
  await solveNemzetgyules(page, { mistakes: true });
  await solveSzabadsagter(page);

  await page.getByTestId('go-archive-talpra').click();
  await page.getByTestId('open-final').click();
  await page.waitForTimeout(600); // a felcsúszó panel animációja
  await page.locator('label.option', { hasText: 'A békeszerződés 100 ezer fős hadsereget engedélyezett' }).click();
  await expect(page.getByRole('radio', { name: /^A békeszerződés 100 ezer fős hadsereget/ })).toBeChecked();
  await page.getByRole('button', { name: 'Ez a hamis bejegyzés' }).click();
  await page.getByRole('checkbox', { name: /A trianoni békeszerződés \(kivonat\)/ }).check();
  await page.getByRole('checkbox', { name: /A Nemzeti Bank közleménye/ }).check();
  await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
  await expect(page.getByRole('alert')).toContainText('francia oldalról');
  await page.getByRole('checkbox', { name: /A Nemzeti Bank közleménye/ }).uncheck();
  await page.getByRole('checkbox', { name: /Claire Dubois jegyzetfüzete/ }).check();
  await shot(page, '07-lezaras');
  await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
  await expect(page.getByText('Ügy lezárva.')).toBeVisible();
  await page.getByRole('button', { name: 'Eredménylap megnyitása' }).click();

  const results = page.getByTestId('results');
  await expect(results).toBeVisible();
  // T02-1: döntés 2. próbára (5) + bizonyíték 2. próbára (3) − 1 tipp (2) = 6; többi 8 × 15 = 120; záró: 10 + 30/2 = 25 → 151
  await expect(page.locator('.score-num')).toHaveText('151');
  await expect(page.getByTestId('result-talpra')).toContainText('151 / 175 pont • lezárva');
  await expect(page.getByTestId('result-jobbra')).toContainText('0 / 175 pont • folyamatban');
  await expect(results.locator('.stats')).toContainText('10 / 20');
  await shot(page, '08-eredmenylap');
  await noHorizontalScroll(page);

  if (process.env.TEMPUS_DIAK) {
    await expect(page.getByRole('button', { name: 'Eredmény mentése (JSON)' })).toHaveCount(0);
  } else {
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Eredmény mentése (JSON)' }).click();
    expect((await download).suggestedFilename()).toMatch(/^tempus-eredmeny-.*\.json$/);
  }

  // Teljesítési igazolás
  await expect(page.getByTestId('certificate')).toHaveCount(0);
  await page.getByLabel('Teljes név').fill('Kovács Ádám');
  await page.getByLabel('Osztály').fill('11.B');
  const cert = page.getByTestId('certificate');
  await expect(cert).toBeVisible();
  await expect(cert).toContainText('151 / 350 pont');
  await expect(cert).toContainText('részeredmény');
  const code = (await page.getByTestId('cert-code').textContent())!.trim();
  expect(code).toMatch(/^[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}$/);
  await page.getByRole('button', { name: 'Igazolás képként' }).click();
  const img = page.getByTestId('cert-image').getByRole('img');
  await expect(img).toBeVisible();
  expect(await img.getAttribute('src')).toMatch(/^data:image\/png;base64,/);
  await img.scrollIntoViewIfNeeded();
  await shot(page, '09-igazolas-kepkent');
  await noHorizontalScroll(page);
  const png = page.waitForEvent('download');
  await page.getByRole('button', { name: 'Letöltés fájlként' }).click();
  const pngFile = await png;
  expect(pngFile.suggestedFilename()).toBe('tempus-igazolas-kovacs-adam.png');
  await pngFile.saveAs(`docs/screenshots/${test.info().project.name}-10-igazolas-letoltott.png`);

  if (!process.env.TEMPUS_DIAK) {
    await page.goto('/#tanar');
    await page.getByLabel('Diák neve').fill('kovacs adam');
    await page.getByLabel('Ellenőrző kód').fill(code);
    await page.getByRole('button', { name: 'Ellenőrzés' }).click();
    await expect(page.getByTestId('verify-ok')).toContainText('151 / 350');
    await page.getByLabel('Diák neve').fill('Nagy Péter');
    await page.getByRole('button', { name: 'Ellenőrzés' }).click();
    await expect(page.getByRole('alert')).toContainText('nem érvényes');
  }
  expect(errors).toEqual([]);
});

test('1931–1939: a válságtól a bécsi döntésig, térképpel, lezárással és újrakezdéssel', async ({ page }) => {
  test.setTimeout(180_000);
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  await start(page, /^Jobbratolódás/);
  await expect(page.getByRole('heading', { name: 'Vásártér egy alföldi mezővárosban', level: 2 })).toBeVisible();
  await shot(page, '10-piac');
  await noHorizontalScroll(page);
  await solveJobbra(page);

  await page.getByTestId('go-archive-jobbra').click();
  await page.getByTestId('open-final').click();
  await page.waitForTimeout(600);
  await page.locator('label.option', { hasText: 'Pozsonyt és Nyitrát is visszajuttatta' }).click();
  await page.getByRole('button', { name: 'Ez a hamis bejegyzés' }).click();
  await page.getByRole('checkbox', { name: /Az első bécsi döntés \(kivonat\)/ }).check();
  await page.getByRole('checkbox', { name: /Városházi feljegyzés, Kassa/ }).check();
  await page.getByRole('button', { name: 'Vádirat benyújtása' }).click();
  await expect(page.getByText('Ügy lezárva.')).toBeVisible();
  await shot(page, '14-lezaras');
  await page.getByRole('button', { name: 'Eredménylap megnyitása' }).click();
  // J01-2 döntés 2. próbára: 5 + 5 = 10; a többi 8 × 15 = 120; záró 40 → 170
  await expect(page.getByTestId('result-jobbra')).toContainText('170 / 175 pont • lezárva');
  await shot(page, '15-eredmeny');
  await noHorizontalScroll(page);

  const restart = page.getByRole('button', { name: /Újrakezdés gyakorlásként/ });
  await restart.scrollIntoViewIfNeeded();
  await restart.click();
  await expect(page.getByRole('alert')).toContainText('előbb töltsd le');
  await page.getByRole('button', { name: 'Mégsem' }).click();
  await expect(page.getByTestId('result-jobbra')).toContainText('170 / 175 pont');
  await restart.click();
  await page.getByRole('button', { name: 'Igen, újrakezdem' }).click();
  await expect(page.getByRole('button', { name: /^Talpra állás/ })).toBeVisible();
  expect(errors).toEqual([]);
});

test('olvasássegítő: betűtípus, méret, háttér, sorvezető és felolvasás telefonon is', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.getByRole('button', { name: /Olvasássegítő \(diszlexia\)/ }).click();
  const dlg = page.getByRole('dialog', { name: 'Olvasássegítő' });
  await expect(dlg).toBeVisible();
  await dlg.getByRole('radio', { name: /OpenDyslexic/ }).check();
  await dlg.getByRole('button', { name: /Legnagyobb/ }).click();
  await dlg.getByRole('radio', { name: /Krém/ }).check();
  await dlg.getByRole('checkbox', { name: /Tágabb/ }).check();
  await dlg.getByRole('checkbox', { name: /Felolvasás/ }).check();
  await shot(page, '16-olvasassegito');
  await noHorizontalScroll(page);
  await page.keyboard.press('Escape');
  const font = await page.evaluate(() => getComputedStyle(document.body).fontFamily);
  expect(font).toContain('OpenDyslexic');
  expect(await page.evaluate(() => document.fonts.check('16px OpenDyslexic', 'őű'))).toBe(true);
  await expect(page.getByRole('button', { name: 'Livia szövegének felolvasása' })).toBeVisible();
  await page.getByRole('button', { name: /^Talpra állás/ }).click();
  await chip(page, /Fazekas Ödön/).click();
  await expect(page.getByRole('button', { name: 'A tanú szavainak felolvasása' })).toBeVisible();
  await shot(page, '17-olvasassegito-jatek');
  await noHorizontalScroll(page);
  await back(page);
  // sorvezető
  await page.getByRole('button', { name: 'Olvasássegítő (diszlexia)' }).click();
  await page.getByRole('dialog').getByRole('checkbox', { name: /Sorvezető/ }).check();
  await page.keyboard.press('Escape');
  await expect(page.getByTestId('ruler')).toBeAttached();
  await page.reload();
  expect(await page.evaluate(() => document.documentElement.dataset.font)).toBe('opendyslexic');
  await expect(page.getByTestId('ruler')).toBeAttached();
  await noHorizontalScroll(page);
});

test('a mentés frissítés után helyreáll', async ({ page }) => {
  await start(page);
  await chip(page, /Fazekas Ödön/).click();
  await back(page);
  await chip(page, /Táblázat a falon/).click();
  await page.reload();
  await expect(page.getByRole('heading', { name: 'A Nagy-Trianon kastély', level: 2 })).toBeVisible();
  await expect(page.getByRole('button', { name: /Bizonyítéktár/ })).toContainText('2');
  await expect(chip(page, /Fazekas Ödön/)).toContainText('✓');
});

test('megoldott ügy újranyitáskor megtekinthető, nem játszható újra', async ({ page }) => {
  await start(page);
  await solveTrianon(page);
  await openTask(page, 'T01-1');
  await expect(page.getByText('Megoldva.')).toBeVisible();
  await expect(page.getByRole('button', { name: 'Döntés rögzítése' })).toHaveCount(0);
});

test('sérült mentés: tájékoztatás és biztonságos újrakezdés', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => localStorage.setItem('tempus-horthy.save.v1', '{sérült'));
  await page.reload();
  await expect(page.getByRole('status')).toContainText('A mentés sérült volt');
  await expect(page.getByRole('button', { name: /^Jobbratolódás/ })).toBeVisible();
});

test('billentyűzettel kezelhető hotspot és modális ablak', async ({ page }) => {
  await start(page);
  const hs = page.getByTestId('hs-h-titkar');
  await hs.focus();
  await page.keyboard.press('Enter');
  await expect(page.getByText(/Apponyi Albert gróf vezette/)).toBeVisible();
  await page.keyboard.press('Escape');
  await page.getByRole('button', { name: /Napló/ }).click();
  await expect(page.getByRole('dialog', { name: 'Nyomozási napló' })).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.getByRole('dialog')).toHaveCount(0);
});

test('csökkentett mozgás kapcsoló', async ({ page }) => {
  await start(page);
  await expect(page.getByTestId('hs-h-tabla')).toHaveClass(/hotspot-anim/);
  await page.getByRole('button', { name: 'Beállítások' }).click();
  await page.getByLabel(/Csökkentett mozgás/).check();
  await page.keyboard.press('Escape');
  await expect(page.getByTestId('hs-h-tabla')).not.toHaveClass(/hotspot-anim/);
});

test('zárolt helyszín és feladvány nem érhető el idő előtt', async ({ page }) => {
  await start(page);
  await openTask(page, 'T01-2');
  await expect(page.getByText('Ez a feladvány még zárolt.')).toBeVisible();
  await back(page);
  await page.getByRole('button', { name: /Térkép/ }).click();
  const dialog = page.getByRole('dialog');
  await expect(dialog.locator('li', { hasText: 'A nemzetgyűlés ülésterme' })).toContainText('előbb oldd meg');
  await expect(dialog.locator('li', { hasText: 'A nemzetgyűlés ülésterme' }).getByRole('button', { name: 'Ugrás' })).toHaveCount(0);
  await expect(dialog.locator('li', { hasText: 'Egy pesti kávéház' })).toContainText('előbb oldd meg');
  await expect(dialog.locator('li', { hasText: 'Vásártér egy alföldi mezővárosban' }).getByRole('button', { name: 'Ugrás' })).toHaveCount(1);
});

test('tanári nézet: megoldókulcs tankönyvi hivatkozásokkal', async ({ page }) => {
  await page.goto('/#tanar');
  const t = page.getByTestId('teacher');
  await expect(t).toBeVisible();
  await expect(t).toContainText('A terület 71,4%-a és a népesség 63,5%-a veszett el');
  await expect(t).toContainText('Tk. 134–135.');
  await expect(t).toContainText('A békeszerződés 100 ezer fős hadsereget engedélyezett');
  await expect(t).toContainText('Pozsonyt és Nyitrát is visszajuttatta');
  await expect(t).toContainText('Mit tehet a kormányzó?');
  await shot(page, '18-tanari-nezet');
  await noHorizontalScroll(page);
});

test('telefonon a vizsgálat felcsúszó panelben nyílik, a jelenet látható marad', async ({ page }) => {
  test.skip(!['mobil-360x800', 'iphone-390x844', 'fekvo-844x390'].includes(test.info().project.name), 'csak telefonos nézet');
  await start(page);
  await page.getByTestId('hs-h-titkar').tap();
  const panel = page.getByTestId('panel');
  await expect(panel).toHaveClass(/sheet/);
  await expect(panel).toContainText('Apponyi Albert gróf vezette');
  const box = await page.locator('.scene').boundingBox();
  expect(box!.height).toBeGreaterThan(150);
  await shot(page, '20-mobil-panel');
  await page.getByRole('button', { name: 'Panel bezárása' }).click({ position: { x: 20, y: 20 } });
  await expect(panel).not.toHaveClass(/sheet/);
  const small = await page.evaluate(() => Array.from(document.querySelectorAll('button, select, .option'))
    .filter(el => { const r = el.getBoundingClientRect(); return r.width > 0 && (r.width < 43.5 || r.height < 43.5); })
    .map(el => (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 30)));
  expect(small).toEqual([]);
  await noHorizontalScroll(page);
});
