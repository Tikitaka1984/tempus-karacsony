import meta from '../../content/campaign.json';
import karacsony from '../../content/karacsony/karacsony.json';
import { assemble, campaign as open, validateCampaign } from '../../src/engine/content';
import { checkDecision, checkEvidence, checkFinalEvidence, evidenceCountOf, isFalseStatement } from '../../src/engine/rules';
import { reveal, sealPack } from '../../src/engine/secure';
import type { Puzzle } from '../../src/engine/types';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const sealed = assemble(meta as any, [sealPack(karacsony)] as any);
const S = (id: string) => sealed.puzzles.find(p => p.id === id)!;

/** Egy szabályos bizonyítéksor a nyílt tartalomból: a kötelezők, kiegészítve elfogadottakkal. */
function goodEvidence(p: Puzzle) {
  const ids = [...(p.evidenceMustInclude ?? [])];
  for (const id of p.evidenceAccepted) if (ids.length < evidenceCountOf(p) && !ids.includes(id)) ids.push(id);
  return ids;
}
/** Egy biztosan rossz válasz ugyanabban az alakban. */
function wrong(p: Puzzle): unknown {
  if (p.type === 'choice') return p.choices.find(c => c.id !== p.solution)!.id;
  if (p.type === 'order') return [...p.solution].reverse();
  const sol = p.solution as Record<string, string>, keys = Object.keys(sol);
  const b = keys.find(k => sol[k] !== sol[keys[0]])!;   // két eltérő értékű elem felcserélése
  return { ...sol, [keys[0]]: sol[b], [b]: sol[keys[0]] };
}

describe('diákváltozat (lepecsételt tartalom)', () => {
  it('a lepecsételt csomag érvényes, és nem tartalmaz nyílt megoldást', () => {
    expect(validateCampaign(sealed)).toEqual([]);
    const text = JSON.stringify(sealed);
    open.puzzles.forEach(p => expect(text, p.id).not.toContain(p.explanation));
    open.chapters.forEach(ch => expect(text).not.toContain(ch.finalCase.explanation));
    sealed.puzzles.forEach(p => expect(JSON.stringify(p.solution)).toMatch(/h:/));
    sealed.puzzles.forEach(p => p.evidenceAccepted.forEach(id => expect(id).toMatch(/^h:/)));
  });
  it('minden feladványnál pontosan ugyanazt fogadja el, mint a tanári változat', () => {
    open.puzzles.forEach(p => {
      const s = S(p.id);
      expect(checkDecision(s, p.solution as never), `${p.id} helyes`).toBe(true);
      expect(checkDecision(s, wrong(p) as never), `${p.id} rossz`).toBe(false);
      expect(checkEvidence(s, goodEvidence(p)), `${p.id} bizonyíték`).toBe(true);
      const foreign = open.evidence.find(e => !p.evidenceAccepted.includes(e.id))!.id;
      expect(checkEvidence(s, [...goodEvidence(p).slice(1), foreign]), `${p.id} idegen bizonyíték`).toBe(false);
      expect(reveal(s.explanation)).toBe(p.explanation);
    });
  });
  it('a záró ügyek: hamis bejegyzés, bizonyítékok és magyarázat', () => {
    open.chapters.forEach(ch => {
      const f = ch.finalCase, sf = sealed.chapters.find(x => x.id === ch.id)!.finalCase;
      f.statements.forEach(st => expect(isFalseStatement(sf, st.id)).toBe(st.id === f.falseStatementId));
      expect(checkFinalEvidence(sf, [...f.evidenceMustInclude, ...f.evidenceAlsoRelevant].slice(0, f.evidenceCount))).toBe(true);
      expect(checkFinalEvidence(sf, f.evidenceAlsoRelevant.slice(0, f.evidenceCount))).toBe(false);
      expect(reveal(sf.explanation)).toBe(f.explanation);
      expect(JSON.stringify(sf)).not.toContain(f.correctedRecord);
      expect(reveal(sf.correctedRecord)).toBe(f.correctedRecord);
    });
  });
});
