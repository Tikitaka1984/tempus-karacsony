import { defineConfig } from '@playwright/test';
process.env.TEMPUS_DIAK = '1';
// A DIÁKVÁLTOZAT ellenőrzése a kész egyfájlos buildből (dist-diak): `npm run build:diak && npx playwright test -c playwright.diak.config.ts`
// A tanári játékutak (tests/e2e) változtatás nélkül futnak rajta, a tanári nézet tesztje kivételével;
// a tests/e2e-diak a diákváltozat saját ellenőrzései.
export default defineConfig({
  testDir: 'tests',
  testMatch: ['e2e/playthrough.spec.ts', 'e2e/languages.spec.ts', 'e2e-diak/*.spec.ts'],
  grepInvert: /tanári nézet/,
  timeout: 90_000,
  workers: 1,
  reporter: 'list',
  use: { baseURL: 'http://localhost:4174', launchOptions: { executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome' } },
  webServer: { command: 'npx vite preview --outDir dist-diak --port 4174 --strictPort', port: 4174, reuseExistingServer: false },
  projects: [
    { name: 'diak-mobil-360x800', use: { viewport: { width: 360, height: 800 }, hasTouch: true, isMobile: true, deviceScaleFactor: 2 } },
    { name: 'diak-asztali-1366x768', use: { viewport: { width: 1366, height: 768 } } }
  ]
});
