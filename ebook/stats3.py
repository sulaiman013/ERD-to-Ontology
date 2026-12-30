"""Phase III, counted from the saved verdicts of Part 9 (folder part-9/answers) into stats3.json:   python stats3.py
Same way of counting as in the results files of Part 9: every attempt counts once, and the ranges come from 5,000 draws of whole questions (whole conversations in the local exam).
Four things cannot be counted from that folder and stand below with their source: the second company, program C on the known questions, price and time, and the 295 messages by what their keys need."""
import json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from data import P, rd, END
sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent; A9 = P / 'part-9/answers'
VEN = {'S': 'snowflake', 'D': 'databricks', 'F': 'fabric'}; DS, OP = 'DeepSeek V4.1 Flash', 'Opus 5.6'
OLD, NEW, FORM, LONG = 'old desk', 'repaired desk', 'repaired desk, order slip', 'old desk, longest thinking'
R = {k: rd(A9 / f) for k, f in dict(known='the-100-questions.csv', opus='opus-at-the-repaired-desk.csv', long='control-longer-thinking.csv', words='in-new-words.csv', unseen='new-questions.csv', new75='75-new-questions.csv').items()}
for x in R['unseen']: x.update(AI=DS, platform='local')
for x in R['new75']: x.update(desk=FORM if x['way of asking'] == 'order slip' else NEW, program={'yes': 'good', 'no': 'not', '': ''}[x['right numbers in the reply (program)']])
COL = {'A': 'verdict', 'B': 'second judge', 'C': 'program'}; GOOD, MILD, MIS = ('good',), ('good', 'fair'), ('misleading',)
def rows(exam, ai, desk, p=None): return [x for x in R[exam] if x['AI'] == ai and x['desk'] == desk and (p is None or x['platform'] == VEN[p])]
def level(some, j='A', ok=GOOD): v = [x[COL[j]] in ok for x in some if x[COL[j]]]; return 100 * sum(v) / len(v)
def shift(one, other, j='A', ok=GOOD, times=5000):
    """other minus one, in points, with the middle 95 percent"""
    d = defaultdict(lambda: ([], []))
    for side, some in enumerate((other, one)):
        for x in some:
            if x[COL[j]]: d[x['question']][side].append(x[COL[j]] in ok)
    s = np.array([[sum(a), len(a), sum(b), len(b)] for _, (a, b) in sorted(d.items()) if a and b], float)
    w = s[np.random.default_rng(2).integers(0, len(s), (times, len(s)))].sum(1); g = np.sort(100 * (w[:, 0] / w[:, 1] - w[:, 2] / w[:, 3])); t = s.sum(0)
    return [float(100 * (t[0] / t[1] - t[2] / t[3])), float(g[int(.025 * times)]), float(g[int(.975 * times)])]
def always(some):
    d = defaultdict(list)
    for x in some: d[x['question']].append(x['verdict'] == 'good')
    return sum(all(v) for v in d.values())
Z = dict(levels={}, effects={}, always={}, kinds={}, count={k: len(v) for k, v in R.items()})
def lev(name, exam, ai, desk, js='AB'):
    a = rows(exam, ai, desk); Z['levels'][name] = {**{j: level(a, j) for j in js}, **{j + 'L': level(a, j, MILD) for j in js if j != 'C'}, **{j + 'M': level(a, j, MIS) for j in js if j != 'C'}, 'n': len(a)}
    if exam in ('known', 'opus'): Z['levels'][name] |= {j + p: level(rows(exam, ai, desk, p), j) for j in js for p in 'SDF'} | {'AM' + p: level(rows(exam, ai, desk, p), 'A', MIS) for p in 'SDF'}
def eff(name, one, other, js='AB', each=False):
    a, b = rows(*one), rows(*other); Z['effects'][name] = {**{j: shift(a, b, j) for j in js}, **{j + 'L': shift(a, b, j, MILD) for j in js if j != 'C'}, 'AM': shift(a, b, 'A', MIS), **({'BM': shift(a, b, 'B', MIS)} if 'B' in js else {})}
    if each: Z['effects'][name] |= {j + p: shift(rows(*one, p), rows(*other, p), j) for j in js for p in 'SDF'}
k, o, l, w, u, n = 'known', 'opus', 'long', 'words', 'unseen', 'new75'
for a in ((OLD, 'old'), (NEW, 'new'), (FORM, 'form')): lev(f'known {a[1]}', k, DS, a[0]); lev(f'unseen {a[1]}', u, DS, a[0]); Z['always'][a[1]] = {p: always(rows(k, DS, a[0], p)) for p in 'SDF'}
lev('known opus old', k, OP, OLD); lev('known opus new', o, OP, NEW, 'A'); lev('words form', w, DS, FORM); lev('words opus', w, OP, NEW)
for name, x, y in (('desk', OLD, NEW), ('form', NEW, FORM)): Z.setdefault('rest', {})[name] = {j: shift([z for z in rows(k, DS, x) if z['question'] not in END], [z for z in rows(k, DS, y) if z['question'] not in END], j) for j in 'AB'}
Z['three'] = {q: {b: [sum(z['verdict'] == 'good' for z in rows(e, a, d) if z['question'] == q), sum(z['question'] == q for z in rows(e, a, d))] for b, e, a, d in (('old', k, DS, OLD), ('new', k, DS, NEW), ('form', k, DS, FORM), ('opus old', k, OP, OLD), ('opus new', o, OP, NEW))} for q in ('Q094', 'Q001', 'Q063')}
asked = {(x['platform'], x['question']) for x in R['words']}; keep = lambda r: [x for x in r if (x['platform'], x['question']) in asked]
R['oldwords'] = keep(rows(k, DS, FORM)) + keep(rows(o, OP, NEW)); lev('oldwords form', 'oldwords', DS, FORM); lev('oldwords opus', 'oldwords', OP, NEW, 'A')
eff('desk', (k, DS, OLD), (k, DS, NEW), each=True); eff('form', (k, DS, NEW), (k, DS, FORM), each=True); eff('both', (k, DS, OLD), (k, DS, FORM), each=True); eff('form against opus old', (k, OP, OLD), (k, DS, FORM), each=True)
eff('opus desk', (o, OP, OLD), (o, OP, NEW), 'A', True); eff('form against opus new', (o, OP, NEW), (o, DS, FORM), 'A', True)
eff('thinking', (l, DS, OLD), (l, DS, LONG), 'A'); eff('desk after thinking', (l, DS, LONG), (l, DS, NEW), 'A')
eff('unseen desk', (u, DS, OLD), (u, DS, NEW)); eff('unseen form', (u, DS, NEW), (u, DS, FORM)); eff('unseen both', (u, DS, OLD), (u, DS, FORM))
eff('words', ('oldwords', DS, FORM), (w, DS, FORM)); eff('words opus', ('oldwords', OP, NEW), (w, OP, NEW), 'A'); eff('words form against opus', (w, OP, NEW), (w, DS, FORM))
for ai, a in ((DS, 'cheap'), (OP, 'opus')):
    for d, b in ((NEW, 'loop'), (FORM, 'form')): lev(f'75 {a} {b}', n, ai, d, 'ABC'); Z['kinds'][f'{a} {b}'] = {q: [sum(x['verdict'] == 'good' for x in rows(n, ai, d) if x['kind'] == q), sum(x['kind'] == q for x in rows(n, ai, d))] for q in sorted({x['kind'] for x in R[n]})}
for name, x, y in (('75 form against opus loop', (n, OP, NEW), (n, DS, FORM)), ('75 both form', (n, OP, FORM), (n, DS, FORM)), ('75 both loop', (n, OP, NEW), (n, DS, NEW)), ('75 form cheap', (n, DS, NEW), (n, DS, FORM)), ('75 form opus', (n, OP, NEW), (n, OP, FORM))): eff(name, x, y, 'ABC')
Z['count']['questions 75'] = len({x['question'] for x in R[n]}); Z['count']['program 75'] = len({x['question'] for x in R[n] if x['program']}); Z['count']['always 75'] = always(rows(n, DS, FORM)); Z['count']['unseen messages'] = len(rows(u, DS, OLD))
Z['count']['agree'] = {e: [sum((x['verdict'] == 'good') == (x['second judge'] == 'good') for x in R[e] if x['second judge']), sum(bool(x['second judge']) for x in R[e])] for e in (k, w, u, n)}
# ---- test 6: 240 questions whose writers had seen only the tables. Pages and metrics, each original or repaired, two attempts
I6 = rd(A9 / '240-independent-questions.csv'); SETS = {'old': ('original', 'original'), 'pages only': ('repaired', 'original'), 'metrics only': ('original', 'repaired'), 'new': ('repaired', 'repaired')}
for x in I6: x['set'] = next(k for k, v in SETS.items() if v == (x['pages'], x['metrics'])); x['program'] = {'yes': 'good', 'no': 'not', '': ''}[x['right numbers in the reply (program)']]
def crossed(weight, j='A', ok=GOOD, need=None, times=5000):
    """a weighted sum of the four setups, in points, with the range from draws of whole questions"""
    c = defaultdict(lambda: defaultdict(list))
    for x in I6:
        if x[COL[j]] and (need is None or x['needs'] == need): c[x['question']][x['set']].append(x[COL[j]] in ok)
    v = 100 * np.array([sum(w * sum(c[q][s]) / len(c[q][s]) for s, w in weight.items()) for q in sorted(c)]); g = np.sort(v[np.random.default_rng(2).integers(0, len(v), (times, len(v)))].mean(1))
    return [float(v.mean()), float(g[int(.025 * times)]), float(g[int(.975 * times)])]
STEP6 = {'indep desk': {'new': 1, 'old': -1}, 'indep pages': {'pages only': .5, 'new': .5, 'old': -.5, 'metrics only': -.5}, 'indep metrics': {'metrics only': .5, 'new': .5, 'old': -.5, 'pages only': -.5}, 'indep mix': {'new': 1, 'old': 1, 'pages only': -1, 'metrics only': -1}}
MODES = {'A': ('A', GOOD), 'B': ('B', GOOD), 'C': ('C', GOOD), 'AL': ('A', MILD), 'BL': ('B', MILD), 'AM': ('A', MIS), 'BM': ('B', MIS)}
for s in SETS: Z['levels']['indep ' + s] = {m: crossed({s: 1}, *v, times=40)[0] for m, v in MODES.items()} | {'n': sum(x['set'] == s for x in I6)}
for s, w in STEP6.items(): Z['effects'][s] = {m: crossed(w, *v) for m, v in MODES.items()}
Z['needs'] = {k: len({x['question'] for x in I6 if x['needs'] == k}) for k in sorted({x['needs'] for x in I6})}
NEED = {'enough': 'the original metrics suffice', 'added': 'a repaired metric', 'none': 'no ready number in either layer', 'words': 'no number: an explanation, a no or a question back'}
Z['indep split'] = {k: {'n': len({x['question'] for x in I6 if x['needs'] == v}), **{j: dict(old=crossed({'old': 1}, j, GOOD, v, 40)[0], new=crossed({'new': 1}, j, GOOD, v, 40)[0], gain=crossed(STEP6['indep desk'], j, GOOD, v)) for j in 'AB'}} for k, v in NEED.items()}
def gap(j, times=5000):
    """the gain on the 295 messages minus the gain on the 240 questions; both sets are drawn anew, whole conversations and whole questions"""
    d = defaultdict(lambda: [0, 0, 0, 0]); c = defaultdict(lambda: defaultdict(list)); r = np.random.default_rng(2)
    for x in R['unseen']:
        if x['desk'] in (OLD, NEW): i = 0 if x['desk'] == NEW else 2; d[x['question']][i] += x[COL[j]] == 'good'; d[x['question']][i + 1] += 1
    for x in I6:
        if x[COL[j]] and x['set'] in ('old', 'new'): c[x['question']][x['set']].append(x[COL[j]] == 'good')
    s = np.array([d[q] for q in sorted(d)], float); v = np.array([sum(c[q]['new']) / len(c[q]['new']) - sum(c[q]['old']) / len(c[q]['old']) for q in sorted(c)]); f = lambda w: 100 * (w[..., 0] / w[..., 1] - w[..., 2] / w[..., 3])
    g = np.sort(f(s[r.integers(0, len(s), (times, len(s)))].sum(1)) - 100 * v[r.integers(0, len(v), (times, len(v)))].mean(1))
    return [float(f(s.sum(0)) - 100 * v.mean()), float(g[int(.025 * times)]), float(g[int(.975 * times)])]
Z['effects']['indep gap'] = {j: gap(j) for j in 'AB'}
Z['count'] |= {'indep questions': len({x['question'] for x in I6}), 'indep replies': len(I6), 'indep read by B': sum(bool(x['second judge']) for x in I6), 'indep program': len({x['question'] for x in I6 if x['program']})}
Z['count']['agree']['indep'] = [sum((x['verdict'] == 'good') == (x['second judge'] == 'good') for x in I6 if x['second judge']), sum(bool(x['second judge']) for x in I6)]
# ---- the main steps (Section 4 of the paper): the steps of Study 1 on the 240 independent questions, both models, original definitions
I7 = rd(A9 / '240-independent-questions-step-by-step.csv'); BACK = lambda x: {'yes': 'good', 'no': 'not', '': ''}[x['right numbers in the reply (program)']]
for x in I7: x['set'] = ('F ' if x['AI'] == OP else '') + x['setup']; x['program'] = BACK(x); x['day'] = x['depends on the last day of the data'] == 'yes'
def steps7(weight, j='A', ok=GOOD, day=None, times=5000):
    """the same way of counting as crossed(), over the eight setups of the main steps"""
    c = defaultdict(lambda: defaultdict(list))
    for x in I7:
        if x[COL[j]] and (day is None or x['day'] == day): c[x['question']][x['set']].append(x[COL[j]] in ok)
    v = 100 * np.array([sum(w * sum(c[q][s]) / len(c[q][s]) for s, w in weight.items()) for q in sorted(c)]); g = np.sort(v[np.random.default_rng(2).integers(0, len(v), (times, len(v)))].mean(1))
    return [float(v.mean()), float(g[int(.025 * times)]), float(g[int(.975 * times)])]
SETS7 = ('S1', 'S2', 'S4', 'S5', 'S9', 'S9 repaired', 'F S1', 'F S9'); STEP7 = {'prepare': ('S2', 'S1'), 'defs': ('S9', 'S5'), 'star': ('S4', 'S2'), 'layer': ('S5', 'S4'), 'all': ('S9', 'S1'), 'repair': ('S9 repaired', 'S9'), 'F all': ('F S9', 'F S1'), 'F over E': ('F S9', 'S9'), 'F over E raw': ('F S1', 'S1'), 'E over F raw': ('S9', 'F S1')}
for s in SETS7:
    cost = [float(x['US dollars']) for x in I7 if x['set'] == s and x['US dollars']]; sec = sorted(float(x['seconds']) for x in I7 if x['set'] == s and x['seconds'])
    Z['levels']['step ' + s] = {m: steps7({s: 1}, *v, times=40)[0] for m, v in MODES.items()} | {'n': sum(x['set'] == s for x in I7), 'cents': 1e4 * sum(cost) / len(cost) if cost else None, 'middle second': sec[len(sec) // 2] if sec else None}
for s, (a, b) in STEP7.items(): Z['effects']['step ' + s] = {m: steps7({a: 1, b: -1}, *v) for m, v in MODES.items()} | {j + 'R': steps7({a: 1, b: -1}, j, GOOD, False) for j in 'ABC'}
Z['count'] |= {'step replies': len(I7), 'step read by B': sum(bool(x['second judge']) for x in I7), 'step day questions': len({x['question'] for x in I7 if x['day']})}
Z['count']['agree']['steps'] = [sum((x['verdict'] == 'good') == (x['second judge'] == 'good') for x in I7 if x['second judge']), sum(bool(x['second judge']) for x in I7)]
# ---- test 7: 240 questions whose writers had read the repaired definitions, everything else as in test 6. Both sets were judged side by side in the same way
I8 = rd(A9 / '240-informed-and-240-independent-questions.csv')
for x in I8: x['set'] = 'informed' if 'repaired' in x['writers had read'] else 'again'; x['program'] = BACK(x)
def gains8(name, j, ok, need=None):
    c = defaultdict(lambda: defaultdict(list))
    for x in I8:
        if x['set'] == name and x[COL[j]] and (need is None or x['needs'] == need): c[x['question']][x['definitions']].append(x[COL[j]] in ok)
    return np.array([100 * (sum(v['repaired']) / len(v['repaired']) - sum(v['original']) / len(v['original'])) for _, v in sorted(c.items())]), {d: 100 * float(np.mean([sum(v[d]) / len(v[d]) for v in c.values()])) for d in ('original', 'repaired')}
def draw8(v, seed, times=5000): return v[np.random.default_rng(seed).integers(0, len(v), (times, len(v)))].mean(1)
def span8(value, g): g = np.sort(g); return [float(value), float(g[int(.025 * len(g))]), float(g[int(.975 * len(g))])]
for m, (j, ok) in MODES.items():
    (a, la), (b, lb) = gains8('informed', j, ok), gains8('again', j, ok); da, db = draw8(a, 2), draw8(b, 3)
    for s, l in (('informed', la), ('again', lb)):
        for d, w in (('original', 'old'), ('repaired', 'new')): Z['levels'].setdefault(f'{s} {w}', {})[m] = l[d]
    for s, v in (('informed desk', span8(a.mean(), da)), ('again desk', span8(b.mean(), db)), ('informed gap', span8(a.mean() - b.mean(), da - db)), ('free desk', span8(np.concatenate([a, b]).mean(), draw8(np.concatenate([a, b]), 2)))): Z['effects'].setdefault(s, {})[m] = v
Z['needs informed'] = {k: len({x['question'] for x in I8 if x['set'] == 'informed' and x['needs'] == v}) for k, v in NEED.items()}
Z['informed split'] = {k: {j: span8((g := gains8('informed', j, GOOD, v)[0]).mean(), draw8(g, 2, 1000000 if len(g) < 20 else 5000)) for j in 'AB'}      # few questions: 5,000 draws would leave the end of the range to the seed
    for k, v in NEED.items()}
Z['count'] |= {'informed replies': sum(x['set'] == 'informed' for x in I8), 'informed read by B': sum(bool(x['second judge']) for x in I8 if x['set'] == 'informed'), 'informed program': len({x['question'] for x in I8 if x['set'] == 'informed' and x['program']})}
Z['count']['agree']['informed'] = [sum((x['verdict'] == 'good') == (x['second judge'] == 'good') for x in I8 if x['second judge']), sum(bool(x['second judge']) for x in I8)]
def kappa(some):
    s = [(x['verdict'] == 'good', x['second judge'] == 'good') for x in some if x['second judge']]; n = len(s); same = sum(a == b for a, b in s) / n; a, b = sum(x for x, _ in s) / n, sum(y for _, y in s) / n; e = a * b + (1 - a) * (1 - b); return (same - e) / (1 - e)
Z['kappa'] = {'steps': kappa(I7), 'informed': kappa(I8)}
# ---- the conversation of five messages that the step-by-step agent with repaired definitions did not finish (left out of the 295)
# as if it counted: five times no help there; in an earlier judging (order-slip/exam-3) both judges had 4 of 5 good with the original definitions and 5 of 5 with the form-based agent
def with_lost(one, other, a, b, j):
    x = lambda desk, good: rows(u, DS, desk) + [{'question': 'lost', 'verdict': 'good' if i < good else 'useless', 'second judge': 'good' if i < good else 'useless'} for i in range(5)]
    return shift(x(one, a), x(other, b), j)
Z['lost'] = {'desk': {j: with_lost(OLD, NEW, 4, 0, j) for j in 'AB'}, 'form': {j: with_lost(NEW, FORM, 0, 5, j) for j in 'AB'}}
# ---- not in part-9/answers: [number, low, high] or plain, with the file it comes from
Z['fixed'] = {
 'second company (second-company/exam/RESULT.md)': dict(messages=200, orders=99421, loop=90.5, form=90.0, A=[-0.5, -5.4, 4.4], loopB=87.0, formB=84.7, Blow=-6.6, Bhigh=1.8, loopM=5.5, formM=4.0),
 'program C, 31 known questions (final-three/check_c.py)': dict(old=79, new=80, form=72, opusold=89, desk=[0.7, -10.8, 12.9], step=[-7.9, -20.1, 2.5], against=[-17.6, -33.0, -2.5], opusnew=[2.2, -6.5, 11.8], againstnew=[-19.7, -34.1, -7.2]),
 'price in cents for 100 answers, seconds of the middle answer (final-three/RESULT.md)': dict(old=[7.4, 7.7, 6.9], form=[7.5, 7.9, 7.4], opus=[416, 442, 423], formsec=[9, 9, 9], opussec=[10, 11, 10]),
 'the 295 messages by what their keys need (part-9/study-2-material/test-3-full-keys)': dict(n={'original': 101, 'added': 115, 'words': 53, 'none': 26}, gain={'original A': [0.0, -2.7778, 3.0303], 'original B': [0.0, -5.814, 5.3191], 'added A': [12.1739, 1.626, 23.0088], 'added B': [16.5217, 5.5556, 27.8689], 'words A': [13.2075, 1.8868, 24.5283], 'words B': [15.0943, 3.7736, 26.4151], 'none A': [11.5385, -3.8462, 26.9231], 'none B': [11.5385, -3.8462, 26.9231]}),
 'local exam, cents for 100 answers and seconds of the slowest tenth (order-slip/exam-5/RESULT.md)': dict(cents=[13.2, 9.6, 6.6], slow=[64, 35, 22])}
(HERE / 'stats3.json').write_text(json.dumps(Z, indent=1), encoding='utf-8', newline='\n')
# ---- the same as published?
f = lambda v: '{:+.1f} ({:+.1f} to {:+.1f})'.format(*v); E = Z['effects']; bad = 0
WANT = {('desk', 'A'): '+18.2 (+11.6 to +25.3)', ('desk', 'B'): '+15.1 (+8.1 to +22.5)', ('form', 'A'): '+7.9 (+1.3 to +14.6)', ('form', 'B'): '+4.6 (-0.9 to +10.0)', ('form against opus old', 'A'): '-0.8 (-7.3 to +5.7)', ('form against opus old', 'B'): '-4.2 (-10.4 to +2.0)',
 ('opus desk', 'A'): '+6.0 (+2.0 to +10.7)', ('form against opus new', 'A'): '-8.3 (-14.0 to -3.7)', ('form', 'AD'): '+10.3 (+3.7 to +17.0)', ('form', 'AS'): '+5.3 (-2.0 to +12.7)', ('form', 'AF'): '+8.0 (+1.0 to +15.0)', ('thinking', 'A'): '+6.0 (+0.0 to +12.3)', ('desk after thinking', 'A'): '+13.3 (+5.3 to +21.7)',
 ('unseen desk', 'A'): '+8.1 (+3.0 to +13.4)', ('unseen desk', 'B'): '+10.2 (+4.5 to +16.0)', ('unseen form', 'A'): '+2.7 (-1.0 to +6.5)', ('words', 'A'): '+1.6 (-2.0 to +5.5)', ('words', 'B'): '-0.8 (-5.0 to +3.1)', ('words form against opus', 'A'): '-6.4 (-11.4 to -2.3)',
 ('indep desk', 'A'): '+2.1 (-1.2 to +5.4)', ('indep desk', 'B'): '+1.0 (-2.3 to +4.4)', ('indep desk', 'C'): '+2.9 (-0.9 to +6.8)', ('indep pages', 'A'): '-0.3 (-2.9 to +2.2)', ('indep metrics', 'A'): '+2.4 (-0.1 to +5.0)', ('indep metrics', 'C'): '+3.5 (+0.3 to +6.9)', ('indep mix', 'A'): '+5.2 (+0.4 to +10.2)',
 ('75 form against opus loop', 'A'): '-16.7 (-24.3 to -9.5)', ('75 form against opus loop', 'B'): '-9.9 (-16.7 to -3.6)', ('75 both form', 'A'): '-11.3 (-19.4 to -3.2)', ('75 both form', 'B'): '-8.6 (-15.3 to -1.8)'}
for (a, b), want in WANT.items():
    got = f(E[a][b])
    if got != want: bad += 1; print('DIFFERS', a, b, 'now', got, '| published', want)
print(len(WANT), 'effects compared with the published ones, different:', bad)
if '-v' in sys.argv:
    for a, v in Z['levels'].items(): print(a, {x: round(y, 1) for x, y in v.items()})
    for a, v in E.items(): print(a, {x: f(y) for x, y in v.items()})
    print(Z['lost']); print(Z['rest'], Z['three']); print(Z['always'], Z['count']); [print(a, v) for a, v in Z['kinds'].items()]
