// Verziózott helyi mentés (localStorage), személyes adat nélkül.
import type { Campaign, SaveState } from '../engine/types';

export const SAVE_KEY = 'tempus-karacsony-plusz.save.v1';

export type LoadResult =
  | { kind: 'empty' }
  | { kind: 'ok'; state: SaveState }
  | { kind: 'reset'; reason: string };

function storage(): Storage | null {
  try { return typeof window !== 'undefined' ? window.localStorage : null; } catch { return null; }
}

export function isValidSave(x: unknown, c: Campaign): x is SaveState {
  if (!x || typeof x !== 'object') return false;
  const s = x as Partial<SaveState>;
  if (s.schemaVersion !== 2 || s.campaignId !== c.id || s.campaignVersion !== c.version) return false;
  if (!Array.isArray(s.evidenceIds) || !Array.isArray(s.talkedWitnessIds) || !Array.isArray(s.visitedSceneIds) || !Array.isArray(s.journal)) return false;
  if (typeof s.currentSceneId !== 'string' || !c.scenes.some(sc => sc.id === s.currentSceneId)) return false;
  if (!s.puzzles || typeof s.puzzles !== 'object' || !s.finals || typeof s.finals !== 'object') return false;
  if (!c.chapters.every(ch => !!(s.finals as Record<string, unknown>)[ch.id])) return false;
  return c.puzzles.every(p => {
    const pr = (s.puzzles as Record<string, unknown>)[p.id] as Record<string, unknown> | undefined;
    return !!pr && ['decision', 'evidence', 'done'].includes(pr.stage as string) && typeof pr.decisionAttempts === 'number' && typeof pr.hintsUsed === 'number';
  });
}

export function loadSave(c: Campaign): LoadResult {
  const st = storage();
  if (!st) return { kind: 'empty' };
  let rawText: string | null = null;
  try { rawText = st.getItem(SAVE_KEY); } catch { return { kind: 'empty' }; }
  if (!rawText) return { kind: 'empty' };
  try {
    const parsed = JSON.parse(rawText);
    if (isValidSave(parsed, c)) return { kind: 'ok', state: parsed };
    const old = parsed && typeof parsed === 'object' && ((parsed as SaveState).campaignVersion !== c.version || (parsed as { schemaVersion?: number }).schemaVersion !== 2);
    return { kind: 'reset', reason: old ? 'A mentés a játék egy korábbi verziójából származik, ezért új játék indult.' : 'A mentés sérült volt, ezért új játék indult.' };
  } catch {
    return { kind: 'reset', reason: 'A mentés sérült volt, ezért új játék indult.' };
  }
}

export function writeSave(s: SaveState): boolean {
  const st = storage();
  if (!st) return false;
  try { st.setItem(SAVE_KEY, JSON.stringify(s)); return true; } catch { return false; }
}

export function clearSave(): void {
  try { storage()?.removeItem(SAVE_KEY); } catch { /* nem elérhető tároló */ }
}
