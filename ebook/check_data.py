"""Do my counts equal the published ones? Compares every step and every setup with the RESULTS files."""
import re, sys
from data import *
sys.stdout.reconfigure(encoding='utf-8')
bad = 0
for (a, n), w in WORDS.items():
    b, c = next(((x, y) for m, x, y in STEPS if m == n), ('layer_text', 'layer_ontology'))
    for p in 'SDF':
        g = step(p, a, b, c)
        if abs(round(g[0], 1) - w[p][0]) > .051: bad += 1; print('STEP', a, n, p, g, w[p])
print('steps compared:', 3 * len(WORDS), 'wrong:', bad, '| end-of-data questions:', len(END))
t = (P / 'fabric-100/RESULTS.md').read_text(encoding='utf-8')
names = ['raw data','cleaned data','star schema','star schema with descriptions','my own semantic layer','raw data + ontology','star with descriptions + ontology','my layer + ontology','my layer + the pages, pasted in',"the platform's own model","the platform's model + its extras","the platform's model + extras + ontology"]
n = bad = 0
for a, h in (('D', 'DeepSeek:'), ('O', 'Opus:')):
    part = t.split('## Good answers out of 100')[1].split('\n' + h)[1]
    for s, nm in zip(SET, names):
        c = [x.strip() for x in re.search(r'^\| ' + re.escape(nm) + r' \|(.*)\|$', part, re.M)[1].split('|')]
        for i, p in enumerate('FSD'):
            r = sel(p, a, s); good, fair = map(int, c[i].split(' + ')); mis = int(c[i + 3]); n += 3
            for want, v in ((good, 'good'), (fair, 'fair'), (mis, 'misleading')):
                if abs(share(r, (v,)) - want) > .51: bad += 1; print('CELL', a, s, p, v, share(r, (v,)), want)
print('cells compared:', n, 'wrong:', bad)
for a in 'DO':
    print(a, [f"{share(sel(p,a,'layer',lambda x:x['question_id'] in END)):.0f}/{share(sel(p,a,'layer',lambda x:x['question_id'] not in END)):.0f}" for p in 'FSD'])
g = step('F', 'D', 'raw', 'clean'); print('range like published (+9 to +21):', g)
print('round 4 setups', {p: sorted({x['setup'] for x in R4[p]}) for p in 'SDF'})
