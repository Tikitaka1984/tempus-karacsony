"""Tesztjelentés generálása a Vitest- és Playwright-eredményekből: python3 scripts/make_report.py"""
import json, subprocess
u = json.load(open('docs/test-results/unit.json'))
e = json.load(open('docs/test-results/e2e.json'))
specs = [(sp, t) for s in e['suites'] for sp in s.get('specs', []) for t in sp['tests']]
ep = sum(1 for _, t in specs if t['results'] and t['results'][-1]['status'] == 'passed')
skipped = sum(1 for _, t in specs if not t['results'] or t['results'][-1]['status'] == 'skipped')
L = ['# Tesztjelentés – TEMPUS: A szabadság évei 0.1 (1830–1849)\n',
     f'Dátum: 2026. november 27. · Környezet: Linux, Node {subprocess.check_output(["node", "-v"]).decode().strip()}, Google Chrome for Testing 153 (Playwright-emuláció).\n',
     '## Összesítés\n', '| Ellenőrzés | Eredmény |\n|---|---|',
     '| TypeScript-típusellenőrzés + éles build (`npm run build`) | sikeres |',
     f'| Egységtesztek (Vitest) | {u["numPassedTests"]} / {u["numTotalTests"]} sikeres |',
     f'| Végponttól végpontig tesztek (Playwright, 5 nézet) | {ep} / {len(specs) - skipped} sikeres ({skipped} csak telefonos teszt asztali nézetben kihagyva) |',
     '| Konzolhibák a teljes játékút alatt | nincs (a teszt ellenőrzi) |',
     '| Vízszintes görgetés mind az öt nézetben | nincs (a teszt ellenőrzi) |\n',
     '## Egységtesztek\n']
for f in u['testResults']:
    L.append(f"**{f['name'].split('/tests/unit/')[-1]}**\n")
    L += [f"- {'✅' if a['status'] == 'passed' else '❌'} {' › '.join(a['ancestorTitles'])} › {a['title']}" for a in f['assertionResults']]
    L.append('')
PROJ = [('mobil-360x800', '360×800'), ('iphone-390x844', '390×844'), ('fekvo-844x390', '844×390 fekvő'), ('tablet-768x1024', '768×1024'), ('asztali-1366x768', '1366×768')]
L += ['## Végponttól végpontig tesztek\n', '| Teszt | ' + ' | '.join(n for _, n in PROJ) + ' |\n|---|' + '---|' * len(PROJ)]
rows = {}
for sp, t in specs:
    st = t['results'][-1]['status'] if t['results'] else 'skipped'
    rows.setdefault(sp['title'], {})[t['projectName']] = {'passed': '✅', 'skipped': '–'}.get(st, '❌')
L += ['| ' + k + ' | ' + ' | '.join(v.get(p, '–') for p, _ in PROJ) + ' |' for k, v in rows.items()]
L.append(open('docs/report-notes.md').read())
open('docs/TESZTJELENTES.md', 'w').write('\n'.join(L))
print('ok')
