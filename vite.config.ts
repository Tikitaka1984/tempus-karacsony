import { defineConfig, type Plugin } from 'vite';
import react from '@vitejs/plugin-react';
import { viteSingleFile } from 'vite-plugin-singlefile';
import fs from 'node:fs';
import { sealPack } from './src/engine/secure';

// Diákváltozat: a fejezetfájlokat betöltéskor lepecsételjük (megoldás, elfogadott bizonyítékok,
// hamis bejegyzés → ujjlenyomat; magyarázat → kódolt szöveg). A forrásfájlok nem változnak.
function sealedContent(): Plugin {
  return {
    name: 'tempus-sealed-content',
    enforce: 'pre',
    load(id) {
      const file = id.split('?')[0];
      if (!/content[\\/](talpra|jobbra)[\\/][^\\/]+\.json$/.test(file)) return null;
      return JSON.stringify(sealPack(JSON.parse(fs.readFileSync(file, 'utf8'))));
    }
  };
}

// `vite build --mode single` → egyetlen, mindent tartalmazó HTML (tanári változat, dist-single/index.html)
// `vite build --mode diak`   → egyetlen HTML diákoknak, megoldókulcs nélkül (dist-diak/index.html)
export default defineConfig(({ mode }) => {
  const single = mode === 'single' || mode === 'diak';
  return {
    plugins: [...(mode === 'diak' ? [sealedContent()] : []), react(), ...(single ? [viteSingleFile()] : [])],
    base: './',
    build: single
      ? { outDir: mode === 'diak' ? 'dist-diak' : 'dist-single', assetsInlineLimit: 100_000_000, cssCodeSplit: false }
      : { outDir: 'dist' },
    test: {
      environment: 'jsdom',
      globals: true,
      include: ['tests/unit/**/*.test.{ts,tsx}'],
      setupFiles: ['tests/unit/setup.ts']
    }
  };
});
