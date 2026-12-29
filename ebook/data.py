"""Every number of the paper that comes from the 14,400 answers, counted from the verdict files."""
import csv, json, random, statistics as st
from collections import defaultdict, Counter
from pathlib import Path
P = Path(__file__).resolve().parent.parent
FOLD = {'S': 'part-7', 'D': 'databricks-100', 'F': 'fabric-100'}
NAME = {'S': 'Snowflake', 'D': 'Databricks', 'F': 'Fabric'}
SET = ['raw', 'clean', 'star', 'star_described', 'layer', 'raw_ontology', 'star_ontology',
       'layer_ontology', 'layer_text', 'view_from', 'view_from_extras', 'view_from_ontology']
STEPS = [('Data preparation', 'raw', 'clean'), ('Star schema with keys', 'clean', 'star'),
         ('Descriptions', 'star', 'star_described'), ('Coded layer in place of the star', 'star_described', 'layer'),
         ('Ontology on raw data', 'raw', 'raw_ontology'),
         ('Ontology on described star', 'star_described', 'star_ontology'),
         ('Ontology on coded layer', 'layer', 'layer_ontology'),
         ('Ontology on native model', 'view_from_extras', 'view_from_ontology'),
         ('Native model in place of the star', 'star_described', 'view_from'),
         ('Extras of the native model', 'view_from', 'view_from_extras'),
         ('Definitions in the prompt', 'layer', 'layer_text')]

def rd(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def ai(m): return 'O' if 'opus' in m else 'D'
ROWS = {}
for k, d in FOLD.items():
    r = rd(P / d / 'runner/results-100/results.csv')
    r = [x for x in r if x['setup'] in SET]
    seen = {}
    for x in r:
        seen[(ai(x['model']), x['setup'], x['question_id'], x['run'])] = x
    ROWS[k] = list(seen.values())

def sel(p, a, s=None, f=None):
    return [x for x in ROWS[p] if ai(x['model']) == a and (s is None or x['setup'] == s) and (f is None or f(x))]

def share(rows, ok=('good',)):
    return 100 * sum(x['verdict'] in ok for x in rows) / len(rows) if rows else float('nan')

def per_q(p, a, s, ok=('good',)):
    d = defaultdict(list)
    for x in sel(p, a, s): d[x['question_id']].append(x['verdict'] in ok)
    return {q: 100 * sum(v) / len(v) for q, v in d.items()}

QS = sorted({x['question_id'] for x in ROWS['S']})
def boot(diff, n=10000, seed=1):
    r = random.Random(seed); v = [diff[q] for q in QS]; k = len(v)
    m = sorted(sum(r.choices(v, k=k)) / k for _ in range(n))
    return m[int(.025 * n)], m[int(.975 * n) - 1]

# ---- exactly the drawing of the published counts (part-7/judging/compare.py): questions sorted, seed 7
_boot_cache = {}
def spread(each, n=10000):
    k = tuple(round(x, 6) for x in each)
    if k in _boot_cache: return _boot_cache[k]
    r = random.Random(7)
    m = sorted(sum(r.choices(each, k=len(each))) / len(each) for _ in range(n))
    _boot_cache[k] = (sum(each) / len(each), m[int(n * .025)], m[int(n * .975) - 1])
    return _boot_cache[k]

GOOD, MILD = ('good',), ('good', 'fair')
def step(p, a, one, other, ok=GOOD):
    x, y = per_q(p, a, one, ok), per_q(p, a, other, ok)
    return spread([y[q] - x[q] for q in QS])
def pooled(a, one, other, ok=GOOD):
    t = {q: 0 for q in QS}
    for p in 'SDF':
        x, y = per_q(p, a, one, ok), per_q(p, a, other, ok)
        for q in QS: t[q] += (y[q] - x[q]) / 3
    return spread([t[q] for q in QS])

# ---- the word for every step, read from the record of Fabric, which lists all three platforms
WORD = {'proven, better': 'E', 'proven, worse': 'E', 'points that way, not proven': 'D', 'a draw': 'N'}
PIECE = {'Cleaning': 'Data preparation', 'Star schema, with its connections': 'Star schema with keys', 'Descriptions': 'Descriptions',
         'My own semantic layer': 'Coded layer in place of the star', 'Ontology on raw data': 'Ontology on raw data',
         'Ontology on the described star': 'Ontology on described star', 'Ontology on my layer': 'Ontology on coded layer',
         "Ontology on the platform's model": 'Ontology on native model', "The platform's model": 'Native model in place of the star',
         'Its extras': 'Extras of the native model', 'The pages pasted in, on my layer': 'Definitions in the prompt',
         'Searching instead of pasting': 'Search instead of prompt'}
def words():
    t = (P / 'fabric-100/RESULTS.md').read_text(encoding='utf-8'); out = {}
    for a, h in (('D', '## What each piece adds, DeepSeek'), ('O', '## What each piece adds, Opus')):
        for l in t.split(h)[1].split('\n## ')[0].splitlines():
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if len(c) != 8 or c[0] not in PIECE: continue
            f = lambda s: (float(s.split(',')[0]), WORD[s.split(', ', 1)[1]])
            out[a, PIECE[c[0]]] = {'F': (float(c[1].split()[0]), WORD[c[4]]), 'S': f(c[6]), 'D': f(c[7])}
    return out
WORDS = words()

# ---- the 29 questions that need the end of the data: the same word search as part-7/judging/end_of_data.py
import re
_W = re.compile(r"31 December 2024|end of (December )?2024|(data|records?) (ends?|stops?|reach)|not (final|finished|complete)|December 2024|still missing|nothing after|2024 (is|claims)", re.I)
_k = json.loads((P / 'questions-100/questions.json').read_text(encoding='utf-8')); _k = _k if isinstance(_k, list) else _k['questions']
KEY = {q['id']: q for q in _k}
END = {i for i, q in KEY.items() if _W.search(' '.join(str(q.get(f) or '') for f in ('must_say', 'right_answer', 'incomplete', 'would_mislead')) + json.dumps(q.get('rubric') or ''))}

B = {p: rd(P / FOLD[p] / 'runner/results-100/results-b.csv') for p in 'SDF'}
C = {p: rd(P / FOLD[p] / 'runner/results-100/results-c.csv') for p in 'SDF'}
def share_b(p, a, s): return share([x for x in B[p] if ai(x['model']) == a and x['setup'] == s])
R4 = {p: rd(P / FOLD[p] / 'runner/results-100/round-4/results.csv') for p in 'SDF'}
def share4(p, a, s, ok=GOOD): return share([x for x in R4[p] if ai(x['model']) == a and x['setup'] == s], ok)
def metrics(rows):
    """After SimpleQA: overall correct, correct given attempted, their harmonic mean, and the shares of no help and misleading."""
    n = len(rows); c = Counter(x['verdict'] for x in rows); att = n - c['useless']
    oc, cga = c['good'] / n, c['good'] / att
    return dict(oc=100 * oc, cga=100 * cga, f=200 * oc * cga / (oc + cga), att=100 * att / n, nohelp=100 * c['useless'] / n, mis=100 * c['misleading'] / n, fair=100 * c['fair'] / n)
