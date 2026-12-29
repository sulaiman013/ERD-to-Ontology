"""Checks that version 1.1 adds, all from the saved verdicts:   python stats.py   writes stats.json (about a minute, needs numpy and scipy).
A second judge, lenient counting, the 71 questions that do not need the last day of the data, permutation tests with corrections,
equivalence, a mixed-effects logistic regression, kappa, and what consulting the ontology did inside the same question."""
import json, re, sys
from collections import Counter, defaultdict
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit, logsumexp
from scipy.stats import chi2
from data import *
sys.stdout.reconfigure(encoding='utf-8')
QI = {q: i for i, q in enumerate(QS)}; REST = np.array([q not in END for q in QS]); N = 100
ALL = STEPS + [('Search instead of prompt', 'layer_text', 'layer_ontology')]; NOTE = [('layer', 'layer_note'), ('view_from', 'view_note'), ('star', 'star_note')]
key = lambda x: (ai(x['model']), x['setup'], x['question_id'], x['run'])
R4B = {}
for p in 'SDF':
    s = {}
    for f in (P / FOLD[p] / 'runner/results-100/round-4').glob('*results-b.csv'):
        for x in rd(f): s[key(x)] = x
    R4B[p] = list(s.values())
def share_q(rows, ok):
    z, n = np.zeros(N), np.zeros(N)
    for x in rows: z[QI[x['question_id']]] += x['verdict'] in ok; n[QI[x['question_id']]] += 1
    assert n.min() > 0; return 100 * z / n
SRC = {'A': (ROWS, R4), 'B': (B, R4B)}; M = {}
for j, (main, four) in SRC.items():
    for p in 'SDF':
        by = defaultdict(list)
        for x in main[p]: by[ai(x['model']), x['setup']].append(x)
        for x in four[p]: by[ai(x['model']), x['setup']].append(x)
        for (a, s), r in by.items(): M[j, p, a, s] = share_q(r, GOOD); M[j + 'L', p, a, s] = share_q(r, MILD)
def diff(j, a, b, c, ps='SDF'): return np.mean([M[j, p, a, c] - M[j, p, a, b] for p in ps], axis=0)
def boot(d, seed=7, n=10000): return d[np.random.default_rng(seed).integers(0, len(d), (n, len(d)))].mean(1)
def ci(d, q=(2.5, 97.5)): return [float(d.mean()), *map(float, np.percentile(boot(d), q))]
out = dict(effects={}, note={}, levels={}, kappa={}, looked={}, interaction={}, p={}, glmm={}, outside={}, program={})
for a in 'DO':
    for n, b, c in ALL:
        e = {v: ci(diff(j, a, b, c)[REST if rest else slice(None)]) for v, j, rest in (('A', 'A', 0), ('B', 'B', 0), ('AL', 'AL', 0), ('BL', 'BL', 0), ('AR', 'A', 1), ('BR', 'B', 1))}; e['AD'] = ci(diff('A', a, b, c)[~REST]); e['BD'] = ci(diff('B', a, b, c)[~REST])
        e['A90'] = ci(diff('A', a, b, c), (5, 95)); e['B90'] = ci(diff('B', a, b, c), (5, 95)); out['effects'][f'{a} {b} {c}'] = e
    for b, c in NOTE:
        for j in 'AB': out['note'][f'{a} {b} {j}'] = dict(mean=ci(diff(j, a, b, c)), lenient=ci(diff(j + 'L', a, b, c)), rest=ci(diff(j, a, b, c)[REST]), date=ci(diff(j, a, b, c)[~REST]), each={p: [float(M[j, p, a, b].mean()), float(M[j, p, a, c].mean())] for p in 'SDF'})
    for s in SET: out['levels'][f'{a} {s}'] = {j: {p: float(M[j, p, a, s].mean()) for p in 'SDF'} for j in ('A', 'B', 'AL', 'BL')}
out['pair'] = {f'{n} {j}': ci(diff(j, a, b, c)) for j in 'AB' for n, a, b, c in (('sentence_ontology', 'O', 'layer_ontology', 'layer_note'), ('sentence_star', 'O', 'star_described', 'layer_note'))}
out['pair'].update({f'base {j}': ci(diff(j, 'D', 'star_described', 'star_ontology') - diff(j, 'D', 'raw', 'raw_ontology')) for j in 'AB'})
out['pair'].update({f'models {j}L': ci(np.mean([M[j + 'L', p, 'D', 'layer_text'] - M[j + 'L', p, 'O', 'raw'] for p in 'SD'], axis=0)) for j in 'AB'})
out['pair'].update({f'models {p} {j}': ci(M[j, p, 'D', 'layer_text'] - M[j, p, 'O', 'raw']) for p in 'SD' for j in 'AB'})
out['supported_b_zero'] = [f'{a} {b} {c} {p}' for a in 'DO' for n, b, c in STEPS + [('Search instead of prompt', 'layer_text', 'layer_ontology')] for p in 'SDF' if WORDS[a, n][p][1] == 'E' and (lambda v: v[1] <= 0 <= v[2])(ci(diff('B', a, b, c, p)))]
out['only_b'] = sum(bv['verdict'] == 'good' and av != 'good' for p in 'SDF' for av, bv in [({key(x): x['verdict'] for x in sel(p, 'O', 'star_described')}[k], v) for k, v in {key(x): x for x in B[p] if ai(x['model']) == 'O' and x['setup'] == 'star_described'}.items()])
# ---- permutation tests: the sign of every question's difference is flipped at random
SI = np.random.default_rng(7).choice([-1.0, 1.0], (20000, N))
def pv(d): return float((1 + np.sum(np.abs(SI @ d) >= abs(d.sum()) - 1e-9)) / 20001)
def holm(p):
    p = np.array(p); o = np.argsort(p); r = np.empty(len(p)); c = 0
    for i, k in enumerate(o): c = max(c, (len(p) - i) * p[k]); r[k] = min(1, c)
    return r.tolist()
def bh(p):
    p = np.array(p); o = np.argsort(p)[::-1]; r = np.empty(len(p)); c = 1
    for i, k in enumerate(o): c = min(c, p[k] * len(p) / (len(p) - i)); r[k] = c
    return r.tolist()
one = [(f'{a} {b} {c}', p, pv(diff('A', a, b, c, p))) for a in 'DO' for n, b, c in ALL for p in 'SDF']
for (k, p, v), h, f in zip(one, holm([x[2] for x in one]), bh([x[2] for x in one])): out['p'][f'{k} {p}'] = [v, h, f]
for j in 'AB':
    mean = [(f'{a} {b} {c}', pv(diff(j, a, b, c))) for a in 'DO' for n, b, c in ALL]
    for (k, v), h, f in zip(mean, holm([x[1] for x in mean]), bh([x[1] for x in mean])): out['p'][f'{k} mean {j}'] = [v, h, f]
# ---- does an effect differ between the two models? Only the two platforms on which the models may be compared
for n, b, c in ALL: out['interaction'][f'{b} {c}'] = {j: ci(diff(j, 'O', b, c, 'SD') - diff(j, 'D', b, c, 'SD')) for j in 'AB'}
# ---- agreement of the judges beyond chance
def kap(z):
    n = len(z); po = sum(a == b for a, b in z) / n; ca, cb = Counter(a for a, _ in z), Counter(b for _, b in z); pe = sum(ca[k] * cb[k] for k in ca) / n ** 2; return [100 * po, (po - pe) / (1 - pe)]
for p in 'SDF':
    bd = {key(x): x['verdict'] for x in B[p]}
    for a in ('D', 'O', 'DO'):
        r = [(x['verdict'], bd[key(x)]) for x in ROWS[p] if ai(x['model']) in a]; out['kappa'][f'{p} {a}'] = dict(two=kap([(u == 'good', v == 'good') for u, v in r]), four=kap(r))
# ---- answers that judge A called good although their reading is not in the key ("not in the file" is the judge's own mark)
OUTK = re.compile(r'^\W*not in the (file|key)\b', re.I)      # at the start: further on it can be a side remark
for a in 'DO':
    for s in SET:
        out['outside'][f'{a} {s}'] = float(np.mean([100 * sum(x['verdict'] == 'good' and bool(OUTK.search(x['why'])) for x in sel(p, a, s)) / len(sel(p, a, s)) for p in 'SDF']))
        c = [[x for x in C[p] if ai(x['model']) == a and x['setup'] == s and x['checkable'] == 'yes'] for p in 'SDF']; out['program'][f'{a} {s}'] = float(np.mean([100 * sum(x['verdict'] == 'good' for x in r) / len(r) for r in c]))
r = [x for p in 'SDF' for x in sel(p, 'O', 'star_described') if x['verdict'] == 'good' and OUTK.search(x['why'])]
bd = {(p, key(x)): x['verdict'] for p in 'SDF' for x in B[p]}; out['own_b'] = sum(bd[p, key(x)] == 'good' for p in 'SDF' for x in sel(p, 'O', 'star_described') if x['verdict'] == 'good' and OUTK.search(x['why']))
out['own_loss'] = [sum(bool(re.search('handling|expense|paid|loss(es)? only|damage only', x['why'].lower())) for x in r), len(r)]
# ---- the ontology: did runs that looked do better than runs of the same question that did not?
looked = lambda x: int(x['searches'] or 0) + int(x['opened'] or 0) > 0
for s in ('raw_ontology', 'star_ontology', 'layer_ontology', 'view_from_ontology'):
    d = defaultdict(lambda: [[], []]); n = [0, 0]
    for p in 'SDF':
        for x in sel(p, 'D', s): d[p, x['question_id']][looked(x)].append(x['verdict'] == 'good'); n[looked(x)] += 1
    m = {k: v for k, v in d.items() if v[0] and v[1]}; q = defaultdict(list)
    for (p, i), v in m.items(): q[i].append(100 * (np.mean(v[1]) - np.mean(v[0])))
    out['looked'][s] = dict(share=100 * n[1] / sum(n), cases=len(m), questions=len(q), diff=ci(np.array([np.mean(v) for v in q.values()])))
# ---- logistic regression: every question has its own difficulty (random intercept), platforms, setups, models and their interaction are fixed effects
X_ = np.linspace(-6, 6, 161); W_ = -X_ ** 2 / 2; W_ -= logsumexp(W_)      # a dense grid: 144 answers per question make the likelihood too narrow for a few quadrature points
def fit(src, extra, ps='SDF'):
    c = defaultdict(lambda: [0, 0])
    for p in ps:
        for x in src[p]:
            if x['setup'] in SET: k = (QI[x['question_id']], p, ai(x['model']), x['setup']); c[k][0] += x['verdict'] == 'good'; c[k][1] += 1
    K = sorted(c); y, n = (np.array([c[k][i] for k in K], float) for i in (0, 1)); q = np.array([k[0] for k in K]); cut = np.flatnonzero(np.r_[True, q[1:] != q[:-1]]); reps = np.diff(np.r_[cut, len(q)])
    col = [('1', np.ones(len(K)))] + [(s, np.array([k[3] == s for k in K], float)) for s in SET[1:]] + [(p, np.array([k[1] == p for k in K], float)) for p in ps[1:]] + [('O', np.array([k[2] == 'O' for k in K], float))]
    if extra == 'model': col += [('O:' + s, np.array([k[2] == 'O' and k[3] == s for k in K], float)) for s in SET[1:]]
    if extra == 'platform': col += [(p + ':' + s, np.array([k[1] == p and k[3] == s for k in K], float)) for p in ps[1:] for s in SET[1:]]
    X = np.column_stack([v for _, v in col])
    def f(t):
        s = np.exp(t[-1]); e = (X @ t[:-1])[:, None] + s * X_[None, :]; L = np.add.reduceat(y[:, None] * e - n[:, None] * np.logaddexp(0, e), cut) + W_; z = logsumexp(L, axis=1)
        r = (y[:, None] - n[:, None] * expit(e)) * np.repeat(np.exp(L - z[:, None]), reps, axis=0); return -z.sum(), -np.r_[X.T @ r.sum(1), (r * X_[None, :]).sum() * s]
    r = minimize(f, np.r_[np.zeros(X.shape[1]), .3], jac=True, method='BFGS', options=dict(gtol=1e-3, maxiter=500)); H = np.array([(f(r.x + h)[1] - f(r.x - h)[1]) / 2e-4 for h in np.eye(len(r.x)) * 1e-4])
    return r.fun, r.x, np.linalg.inv((H + H.T) / 2), {k: i for i, (k, _) in enumerate(col)}
for j in 'AB':
    base = fit(SRC[j][0], '')[0]; f1, t, V, ix = fit(SRC[j][0], 'model'); f2 = fit(SRC[j][0], 'platform')[0]; lr = 2 * (fit(SRC[j][0], '', 'SD')[0] - fit(SRC[j][0], 'model', 'SD')[0])      # models only where they may be compared
    o = dict(sd=float(np.exp(t[-1])), model=[float(lr), 11, float(chi2.sf(lr, 11))], platform=[float(2 * (base - f2)), 22, float(chi2.sf(2 * (base - f2), 22))])
    for a in 'DO':
        for n, b, c in ALL:
            z = np.zeros(len(t))
            for s, g in ((c, 1), (b, -1)):
                if s != 'raw': z[ix[s]] += g; z[ix['O:' + s]] += g * (a == 'O')
            e, se = z @ t, float(np.sqrt(z @ V @ z)); o[f'{a} {b} {c}'] = [float(np.exp(v)) for v in (e, e - 1.96 * se, e + 1.96 * se)]
    out['glmm'][j] = o
(Path(__file__).resolve().parent / 'stats.json').write_text(json.dumps(out, indent=1), encoding='utf-8', newline='\n')
if __name__ == '__main__':
    e = out['effects']; print('72 single:', 'BH', sum(v[2] < .05 for k, v in out['p'].items() if 'mean' not in k), 'Holm', sum(v[1] < .05 for k, v in out['p'].items() if 'mean' not in k)); print('means A BH', [k for k, v in out['p'].items() if k.endswith('mean A') and v[2] < .05]); print('means B BH', [k for k, v in out['p'].items() if k.endswith('mean B') and v[2] < .05]); print('Holm A', [k for k, v in out['p'].items() if k.endswith('mean A') and v[1] < .05], 'Holm B', [k for k, v in out['p'].items() if k.endswith('mean B') and v[1] < .05])
    print('equivalent within 5: A', [k for k, v in e.items() if v['A90'][1] > -5 and v['A90'][2] < 5], 'B', [k for k, v in e.items() if v['B90'][1] > -5 and v['B90'][2] < 5]); print('glmm', {j: (round(o['sd'], 2), o['model'], o['platform']) for j, o in out['glmm'].items()}); print('looked', out['looked']); print('own loss', out['own_loss'])
    print({k: [round(v, 1) for v in x['mean']] for k, x in out['note'].items()})
