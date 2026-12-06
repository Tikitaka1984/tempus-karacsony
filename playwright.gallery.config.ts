import { defineConfig } from '@playwright/test';
// Képes áttekintő (nem része a tesztkészletnek): npx playwright test -c playwright.gallery.config.ts
export default defineConfig({
  testDir: 'tests/gallery',
  timeout: 120_000,
  workers: 1,
  reporter: 'list',
  use: { baseURL: 'http://localhost:4173', launchOptions: { executablePath: process.env.CHROME_PATH || '/usr/bin/google-chrome' } },
  webServer: { command: 'npm run preview', port: 4173, reuseExistingServer: true },
  projects: [{ name: 'galeria', use: { viewport: { width: 1366, height: 768 }, deviceScaleFactor: 1.5, reducedMotion: 'reduce' } }]
});
