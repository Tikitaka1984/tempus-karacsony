import { describe, it, expect, vi, afterEach } from 'vitest';
import { campaign } from '../../src/engine/content';
import { newGame } from '../../src/engine/rules';

afterEach(() => { delete (globalThis as Record<string, unknown>).claude; vi.resetModules(); vi.restoreAllMocks(); });

describe('eredmény-export', () => {
  it('Claude-artifactban a downloads képességgel ment, JSON tartalommal', async () => {
    const save = vi.fn().mockResolvedValue(undefined);
    (globalThis as Record<string, unknown>).claude = { use: vi.fn().mockResolvedValue({ save }) };
    const { downloadExport } = await import('../../src/components/Results');
    expect(await downloadExport(campaign, newGame(campaign, 0))).toBe('saved');
    const arg = save.mock.calls[0][0];
    expect(arg.filename).toMatch(/^tempus-eredmeny-\d{4}-\d{2}-\d{2}\.json$/);
    expect(JSON.parse(arg.data)).toHaveProperty('jatek', 'TEMPUS 0.1.0');
  });
  it('ha a néző elutasítja a mentést: „declined”', async () => {
    (globalThis as Record<string, unknown>).claude = { use: vi.fn().mockResolvedValue({ save: vi.fn().mockRejectedValue(new Error('x')) }) };
    const { downloadExport } = await import('../../src/components/Results');
    expect(await downloadExport(campaign, newGame(campaign, 0))).toBe('declined');
  });
  it('önálló HTML-fájlban sima böngészős letöltés', async () => {
    URL.createObjectURL = vi.fn(() => 'blob:x'); URL.revokeObjectURL = vi.fn();
    const click = vi.spyOn(HTMLAnchorElement.prototype, 'click').mockImplementation(() => {});
    const { downloadExport } = await import('../../src/components/Results');
    expect(await downloadExport(campaign, newGame(campaign, 0))).toBe('saved');
    expect(click).toHaveBeenCalled();
  });
});
