// A tartalomcsomagokban „assets/…” alakú útvonalak állnak; a build ezeket a valódi
// (hash-elt vagy egyfájlos változatban beágyazott) URL-re cseréli.
const files = import.meta.glob('../assets/**/*.{svg,jpg,png,webp}', { eager: true, query: '?url', import: 'default' }) as Record<string, string>;

export function asset(path: string): string {
  return files[`../${path.replace(/^\.?\//, '')}`] ?? path;
}

export const assetExists = (path: string) => `../${path}` in files;
