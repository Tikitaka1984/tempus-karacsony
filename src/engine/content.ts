// ContentLoader – a fejezetenkénti tartalomcsomagok összefűzése és ellenőrzése.
import meta from '../../content/campaign.json';
import karacsony from '../../content/karacsony/karacsony.json';
import metaEn from '../../content/campaign.en.json';
import karacsonyEn from '../../content/karacsony/karacsony.en.json';
import metaDe from '../../content/campaign.de.json';
import karacsonyDe from '../../content/karacsony/karacsony.de.json';
import metaIt from '../../content/campaign.it.json';
import karacsonyIt from '../../content/karacsony/karacsony.it.json';
import type { Lang } from '../i18n';
import type { Campaign, Chapter, Evidence, Puzzle, Scene, Witness } from './types';
import { isSealed } from './secure';

interface ChapterPack { chapter: Chapter; scenes: Scene[]; witnesses: Witness[]; evidence: Evidence[]; puzzles: Puzzle[] }

/** Fordítási réteg ráhúzása: azonosítós tömböknél id szerint, szövegnél csere. */
export function overlay<T>(base: T, over: unknown): T {
  if (over === undefined || over === null) return base;
  if (Array.isArray(base)) {
    if (Array.isArray(over)) return over as T;
    if (typeof over === 'object' && base.every(x => x && typeof x === 'object' && 'id' in x)) {
      const o = over as Record<string, unknown>;
      return base.map(el => {
        const v = o[(el as { id: string }).id];
        if (v === undefined) return el;
        return typeof v === 'string' ? { ...el, text: v } : overlay(el, v);
      }) as T;
    }
    return base;
  }
  if (base && typeof base === 'object' && typeof over === 'object') {
    const out: Record<string, unknown> = { ...(base as Record<string, unknown>) };
    for (const [k, v] of Object.entries(over as Record<string, unknown>)) if (k in out) out[k] = overlay(out[k], v);
    return out as T;
  }
  return (typeof base === 'string' && typeof over === 'string' ? over : base) as T;
}

export function assemble(m: typeof meta, packs: ChapterPack[]): Campaign {
  return {
    id: m.id, version: m.version, title: m.title, subtitle: m.subtitle, briefing: m.briefing, sources: m.sources,
    chapters: packs.map(p => p.chapter),
    scenes: packs.flatMap(p => p.scenes),
    witnesses: packs.flatMap(p => p.witnesses),
    evidence: packs.flatMap(p => p.evidence),
    puzzles: packs.flatMap(p => p.puzzles)
  };
}

export function validateCampaign(c: Campaign): string[] {
  const errors: string[] = [];
  const ev = new Set(c.evidence.map(e => e.id));
  const pz = new Set(c.puzzles.map(p => p.id));
  const wi = new Set(c.witnesses.map(w => w.id));
  const src = new Set(c.sources.map(s => s.id));
  const sc = new Set(c.scenes.map(s => s.id));
  const chs = new Set(c.chapters.map(ch => ch.id));
  const dup = (arr: string[], kind: string) => {
    const seen = new Set<string>();
    arr.forEach(id => { if (seen.has(id)) errors.push(`Ismétlődő ${kind}-azonosító: ${id}`); seen.add(id); });
  };
  dup(c.evidence.map(e => e.id), 'bizonyíték');
  dup(c.puzzles.map(p => p.id), 'feladvány');
  dup(c.scenes.map(s => s.id), 'jelenet');
  dup(c.witnesses.map(w => w.id), 'tanú');
  dup([...c.chapters.map(ch => ch.finalCase.id), ...c.puzzles.map(p => p.id)], 'feladvány/záró ügy');

  c.chapters.forEach(ch => {
    if (!sc.has(ch.startSceneId)) errors.push(`${ch.id}: ismeretlen kezdőjelenet (${ch.startSceneId})`);
    const closing = c.scenes.filter(s => s.chapterId === ch.id && s.closesChapter);
    if (closing.length !== 1) errors.push(`${ch.id}: pontosan egy lezáró jelenet kell (most: ${closing.length})`);
    const f = ch.finalCase;
    const sealedF = isSealed(f.falseStatementId);
    if (!sealedF && !f.statements.some(s => s.id === f.falseStatementId)) errors.push(`${f.id}: a hamis állítás nincs a listában`);
    if (!sealedF) [...f.evidenceMustInclude, ...f.evidenceAlsoRelevant].forEach(id => { if (!ev.has(id)) errors.push(`${f.id}: ismeretlen bizonyíték (${id})`); });
    if (f.evidenceMustInclude.length > f.evidenceCount) errors.push(`${f.id}: több kötelező bizonyíték, mint a kiválasztandó darabszám`);
    if (!f.textbookRefs.length) errors.push(`${f.id}: hiányzó tankönyvi hivatkozás`);
    if (!ch.seal) errors.push(`${ch.id}: hiányzó fejezetpecsét`);
  });
  c.evidence.forEach(e => {
    if (!src.has(e.sourceId)) errors.push(`${e.id}: ismeretlen forrás (${e.sourceId})`);
    if (!e.fictional && !(e.textbookRefs && e.textbookRefs.length)) errors.push(`${e.id}: nem fiktív bizonyítéknál kötelező a tankönyvi hivatkozás`);
  });
  c.scenes.forEach(s => {
    if (!chs.has(s.chapterId)) errors.push(`${s.id}: ismeretlen fejezet (${s.chapterId})`);
    s.requires.forEach(id => { if (!pz.has(id)) errors.push(`${s.id}: ismeretlen előfeltétel (${id})`); });
    if (s.allWitnessesEvidence && !ev.has(s.allWitnessesEvidence)) errors.push(`${s.id}: ismeretlen bizonyíték (${s.allWitnessesEvidence})`);
    s.hotspots.forEach(h => {
      if (h.x < 0 || h.x > 100 || h.y < 0 || h.y > 100) errors.push(`${h.id}: a koordináták 0–100 között legyenek`);
      const a = h.action;
      if (a.type === 'witness' && !wi.has(a.witnessId)) errors.push(`${h.id}: ismeretlen tanú (${a.witnessId})`);
      if (a.type === 'evidence' && !ev.has(a.evidenceId)) errors.push(`${h.id}: ismeretlen bizonyíték (${a.evidenceId})`);
      if (a.type === 'puzzle' && !pz.has(a.puzzleId)) errors.push(`${h.id}: ismeretlen feladvány (${a.puzzleId})`);
    });
  });
  c.witnesses.forEach(w => { if (w.givesEvidence && !ev.has(w.givesEvidence)) errors.push(`${w.id}: ismeretlen bizonyíték (${w.givesEvidence})`); });
  c.puzzles.forEach(p => {
    if (!sc.has(p.sceneId)) errors.push(`${p.id}: ismeretlen jelenet (${p.sceneId})`);
    const sealed = isSealed(p.solution);   // diákváltozat: a megoldás csak ujjlenyomatként szerepel
    [...p.requiresEvidence, ...(sealed ? [] : [...p.evidenceAccepted, ...(p.evidenceMustInclude ?? [])])].forEach(id => { if (!ev.has(id)) errors.push(`${p.id}: ismeretlen bizonyíték (${id})`); });
    const n = p.evidenceCount ?? 1;
    if (n > p.evidenceAccepted.length) errors.push(`${p.id}: kevesebb elfogadott bizonyíték, mint a kiválasztandó (${n})`);
    if (!sealed) (p.evidenceMustInclude ?? []).forEach(id => { if (!p.evidenceAccepted.includes(id)) errors.push(`${p.id}: a kötelező bizonyíték nincs az elfogadottak között (${id})`); });
    if ((p.evidenceMustInclude ?? []).length > n) errors.push(`${p.id}: több kötelező bizonyíték, mint a kiválasztandó darabszám`);
    p.requiresPuzzles.forEach(id => { if (!pz.has(id)) errors.push(`${p.id}: ismeretlen feladvány (${id})`); });
    if (!p.textbookRefs.length) errors.push(`${p.id}: hiányzó tankönyvi hivatkozás`);
    if (sealed) {
      if (p.type === 'map') p.markers.forEach(x => { if (typeof x.x !== 'number' || typeof x.y !== 'number') errors.push(`${p.id}: a(z) ${x.id} pont koordinátái hiányoznak`); });
      return;
    }
    if (p.type === 'choice' && !p.choices.some(ch => ch.id === p.solution)) errors.push(`${p.id}: a megoldás nincs a válaszok között`);
    if (p.type === 'match') {
      const r = new Set(p.right.map(x => x.id));
      p.left.forEach(l => { if (!r.has(p.solution[l.id])) errors.push(`${p.id}: hiányos párosítás (${l.id})`); });
    }
    if (p.type === 'classify') {
      const cat = new Set(p.categories.map(x => x.id));
      p.items.forEach(i => { if (!cat.has(p.solution[i.id])) errors.push(`${p.id}: hiányos besorolás (${i.id})`); });
    }
    if (p.type === 'map') {
      const m = new Set(p.markers.map(x => x.id));
      p.items.forEach(i => { if (!m.has(p.solution[i.id])) errors.push(`${p.id}: hiányos térképes megoldás (${i.id})`); });
      if (new Set(Object.values(p.solution)).size !== Object.values(p.solution).length) errors.push(`${p.id}: két helynév ugyanarra a pontra mutat`);
      p.markers.forEach(x => { if (typeof x.x !== 'number' || typeof x.y !== 'number') errors.push(`${p.id}: a(z) ${x.id} pont koordinátái hiányoznak – futtasd: node scripts/make_maps.mjs`); });
    }
    if (p.type === 'order') {
      const items = p.items.map(i => i.id).sort().join();
      if ([...p.solution].sort().join() !== items) errors.push(`${p.id}: a helyes sorrend nem az elemek permutációja`);
    }
  });
  return errors;
}

export const campaign = assemble(meta, [karacsony as unknown as ChapterPack]);
export const contentErrors = validateCampaign(campaign);
/** Angol nyelvű változat: ugyanaz a tartalom az .en.json rétegekkel. */
const translated = (m: unknown, k: unknown) => assemble(overlay(meta, m), [overlay(karacsony as unknown as ChapterPack, k)]);
export const campaignEn = translated(metaEn, karacsonyEn);
export const campaignDe = translated(metaDe, karacsonyDe);
export const campaignIt = translated(metaIt, karacsonyIt);
const BY_LANG: Record<Lang, Campaign> = { hu: campaign, en: campaignEn, de: campaignDe, it: campaignIt };
/** A választott nyelvű kampány (azonosítók és megoldások mindegyikben azonosak). */
export const campaignFor = (l: Lang): Campaign => BY_LANG[l];
