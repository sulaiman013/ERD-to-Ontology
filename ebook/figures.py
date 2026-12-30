"""All figures as SVG, drawn from data.py. One place for colours, so grey printing and colour blindness are covered by shape as well."""
import json
from data import *
from html import escape as X
W = 582                                   # width of the text column in px (154 mm)
INK, MUT, SUB, GRID, SURF = '#1c2a1a', '#55634f', '#7d8a77', '#dfe6d8', '#fdfefb'
PC = {'S': '#2563c9', 'D': '#e8871e', 'F': '#12805c'}
VC = {'good': '#2f8f2a', 'fair': '#a9d59b', 'useless': '#c9cfc4', 'misleading': '#c8472f'}
LEAF = '#2f8f2a'
SHORT = {'raw': 'Raw data', 'clean': 'Prepared tables', 'star': 'Star schema', 'star_described': 'Described star schema', 'layer': 'Coded layer',
         'raw_ontology': 'Raw data + ontology', 'star_ontology': 'Described star + ontology', 'layer_ontology': 'Coded layer + ontology',
         'layer_text': 'Coded layer + prompt text', 'view_from': 'Native model', 'view_from_extras': 'Native model + extras', 'view_from_ontology': 'Native + extras + ontology'}
SID = {s: f'S{i + 1}' for i, s in enumerate(SET)}
MODEL = {'D': 'DeepSeek V4.1 Flash', 'O': 'Claude Opus 5.6'}

K = 1.2                                  # one dial for the size of all text in figures
def T(x, y, s, size=9, fill=INK, anchor='start', weight=400, style='', rot=None):
    r = f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size * K:.2f}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {style}{r}>{X(str(s))}</text>'
def tw(s, size): return len(s) * size * K * .53      # rough width of a text, for legends
def L(x1, y1, x2, y2, c=GRID, w=1, d=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else '') + '/>'
def R(x, y, w, h, c, r=0, s='none', sw=1): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{h:.1f}" rx="{r}" fill="{c}" stroke="{s}" stroke-width="{sw}"/>'
def M(p, x, y, r=4.3):
    """A mark for a platform: circle, square or triangle, with a ring in the colour of the page."""
    a = f'fill="{PC[p]}" stroke="{SURF}" stroke-width="1.4"'
    if p == 'S': return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" {a}/>'
    if p == 'D': return f'<rect x="{x - r * .9:.1f}" y="{y - r * .9:.1f}" width="{r * 1.8:.1f}" height="{r * 1.8:.1f}" {a}/>'
    return f'<path d="M{x:.1f} {y - r * 1.15:.1f} L{x + r * 1.1:.1f} {y + r * .85:.1f} L{x - r * 1.1:.1f} {y + r * .85:.1f} Z" {a}/>'
def svg(h, body, alt): return f'<svg viewBox="-1 0 {W + 2} {h}" width="100%" role="img" aria-label="{X(alt)}" font-family="\'Plus Jakarta Sans\', sans-serif">{body}</svg>'
def legend_p(x, y):
    o = ''
    for p in 'SDF': o += M(p, x, y - 3) + T(x + 9, y, NAME[p], 8.5, MUT); x += 22 + tw(NAME[p], 8.5)
    return o
def arrow(x1, y1, x2, y2, c=SUB): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.3" marker-end="url(#a)"/>'
DEFS = f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L8 4 L0 8 Z" fill="{SUB}"/></marker></defs>'
def lines(x, y, txt, size=8.2, fill=MUT, lh=11, anchor='start', weight=400): return ''.join(T(x, y + i * lh, t, size, fill, anchor, weight) for i, t in enumerate(txt))

def overview():
    o = DEFS; bw, g = 134, 15.3
    o += T(0, 11, 'PHASE I  Local studies, one new step at a time', 8.5, LEAF, weight=700)
    for i, (h, t) in enumerate([('ERD', ['Names, keys, one page', '10 questions', '540 answers']), ('Semantic model', ['Power BI, measures', 'the same 10', '780 answers']),
                                ('Coded layer', ['Own layer in code', '26 questions', '1,398 answers']), ('Ontology', ['Sentences and rules', '28 questions', '1,260 answers'])]):
        x = i * (bw + g); o += R(x, 20, bw, 66, '#f1f7ec', 6, '#c7dabb') + T(x + 10, 38, h, 10, INK, weight=700) + lines(x + 10, 53, t, lh=12)
        if i < 3: o += arrow(x + bw + 2, 51, x + bw + g - 2, 51)
    o += T(0, 112, 'PHASE II  Controlled comparison of twelve setups', 8.5, LEAF, weight=700)
    o += R(0, 121, W, 84, '#ffffff', 6, '#c7dabb')
    for x, big, t in ((14, '100', ['questions, frozen', 'before the run', '58 unseen']), (130, '12', ['setups, from raw', 'tables to a', 'native model']), (246, '2', ['language models:', 'economy (3 runs),', 'frontier (1 run)']), (358, '3', ['platforms:', 'Snowflake, Fabric,', 'Databricks']), (474, '3', ['checks: judge A,', 'judge B, and a', 'program'])):
        o += T(x, 152, big, 21, INK, weight=700) + lines(x, 169, t, 8.2, MUT, 12)
    o += T(W / 2, 223, '14,400 answers in the main round, and 3,600 in a follow-up that adds one sentence', 9, MUT, 'middle', 600)
    o += T(0, 252, 'PHASE III  The best setup of the economy model, repaired and tested again', 8.5, LEAF, weight=700); bw = 88; g = (W - 6 * bw) / 5
    for i, (h, t) in enumerate([('Known', ['100 questions,', 'three platforms']), ('Other words', ['150 rewritten,', 'three platforms']), ('New', ['295 messages,', 'local copy']), ('Second firm', ['200 messages,', 'marketplace']), ('New, both', ['74 questions,', 'both models']), ('Independent', ['240 questions,', 'local copy'])]):
        x = i * (bw + g); o += R(x, 261, bw, 52, '#f1f7ec', 6, '#c7dabb') + T(x + 9, 279, h, 10, INK, weight=700) + lines(x + 9, 293, t, lh=12)
    return svg(317, o, 'Overview of the three phases of the study')

def pipeline():
    o = DEFS
    def box(x, y, w, h, title, t, c='#f1f7ec', s='#c7dabb'): return R(x, y, w, h, c, 6, s) + T(x + 9, y + 15, title, 9, INK, weight=700) + lines(x + 9, y + 28, t, 8, lh=11.5)
    o += T(0, 10, 'ANSWERING', 8, LEAF, weight=700) + T(300, 10, 'JUDGING', 8, LEAF, weight=700)
    o += box(0, 18, 112, 52, 'Question', ['as typed, with typos,', 'fresh conversation']) + box(0, 84, 112, 64, 'Setup S1 to S12', ['what the model reads', 'and the tool it may', 'call, nothing else'])
    o += box(142, 44, 122, 80, 'Agent loop', ['at most 8 steps:', 'query, or search the', 'ontology, then answer,', 'ask back or refuse'], '#ffffff')
    o += arrow(113, 46, 140, 66) + arrow(113, 114, 140, 100)
    o += box(300, 18, 118, 58, 'Style removed', ['bold and bullets out,', 'a code instead of', 'the setup'], '#ffffff')
    o += box(300, 90, 118, 58, 'Answer key', ['fixed beforehand,', 'each number from', 'two queries'])
    o += arrow(265, 74, 298, 50)
    for i, (h, t) in enumerate([('Judge A: Opus 5.6', 'main count, 4 verdicts'), ('Judge B: DeepSeek', 'the same brief, alone'), ('Program C: no AI', 'confirms 31 questions')]):
        y = 18 + i * 45; o += R(450, y, 132, 38, '#ffffff', 6, '#c7dabb') + T(459, y + 15, h, 9, INK, weight=700) + T(459, y + 28, t, 8, MUT) + arrow(434, y + 19, 448, y + 19)
    o += L(434, 37, 434, 127, SUB, 1.3) + L(419, 47, 434, 47, SUB, 1.3) + L(419, 119, 434, 119, SUB, 1.3)
    return svg(156, o, 'How an answer is made and judged')

def main_dots():
    lab, rh, top = 172, 20, 48; pw = W - lab - 12; h = top + rh * 12 + 30; f = lambda v: lab + pw * (v - 35) / 65; o = ''
    o += legend_p(lab + 4, 11) + L(lab + 252, 3, lab + 252, 13, INK, 2) + T(lab + 259, 11, 'mean', 8.5, MUT)
    o += T(f(56), 34, MODEL['D'], 9.5, INK, 'middle', 700) + T(f(89), 34, MODEL['O'], 9.5, INK, 'middle', 700)
    for v in range(40, 101, 10): o += L(f(v), top - 4, f(v), top + rh * 12, GRID) + T(f(v), top + rh * 12 + 13, v, 8.2, SUB, 'middle')
    for i, s in enumerate(SET):
        y = top + rh * i + rh / 2; o += T(lab - 8, y + 3, SHORT[s], 8.8, INK, 'end')
        for a in 'DO':
            vs = {p: share(sel(p, a, s)) for p in 'SDF'}; m = sum(vs.values()) / 3
            o += L(f(min(vs.values())), y, f(max(vs.values())), y, '#b9c4b1', 1.5) + L(f(m), y - 8, f(m), y + 8, INK, 2)
            for p, d in zip('SDF', (-3.6, 0, 3.6)): o += M(p, f(vs[p]), y + d, 3.9)
    for i in (5, 9): o += L(0, top + rh * i, W, top + rh * i, '#c3cfba', .8)
    o += T(lab + pw / 2, h - 3, 'Good answers, percent of 100 questions (the axis starts at 35)', 8.5, MUT, 'middle')
    return svg(h, o, 'Good answers for twelve setups, two models and three platforms')

def p3agents():
    """The two agents of Phase III, one above the other."""
    o = DEFS
    def box(x, y, w, h, title, t, c='#ffffff', s='#c7dabb'): return R(x, y, w, h, c, 6, s) + T(x + 9, y + 16, title, 9, INK, weight=700) + lines(x + 9, y + 30, t, 8, lh=11.5)
    AIC = '#f1f7ec'
    o += T(0, 10, 'STEP-BY-STEP AGENT (Phase II)', 8, LEAF, weight=700) + R(W - 196, 2, 12, 10, AIC, 2, '#8fbf7f') + T(W - 180, 11, 'language model', 8, MUT) + R(W - 86, 2, 12, 10, '#ffffff', 2, '#c7dabb') + T(W - 70, 11, 'program', 8, MUT)
    o += box(0, 20, 168, 56, 'Writes a request', ['and decides after each result', 'what to do next'], AIC, '#8fbf7f') + box(207, 20, 168, 56, 'Runs it', ['and returns the rows', 'or an error']) + box(414, 20, 168, 56, 'Writes the answer', ['adds, compares and words it', 'in its head'], AIC, '#8fbf7f')
    o += arrow(170, 38, 205, 38) + arrow(205, 58, 170, 58) + T(187.5, 88, 'up to 8 steps', 8, MUT, 'middle') + arrow(377, 48, 412, 48)
    o += T(0, 122, 'FORM-BASED AGENT (Phase III)', 8, LEAF, weight=700)
    o += box(0, 132, 168, 70, 'Fills in one form', ['metrics, split, filters,', 'period, comparison,', 'ranking'], AIC, '#8fbf7f') + box(207, 132, 168, 70, 'Checks and calculates', ['names, ties and sums;', 'writes notes on what', 'each number covers']) + box(414, 132, 168, 70, 'Words the answer', ['one to four sentences', 'from the numbers and', 'the notes'], AIC, '#8fbf7f')
    o += arrow(170, 167, 205, 167) + arrow(377, 167, 412, 167)
    return svg(208, o, 'The step-by-step agent of Phase II and the form-based agent of Phase III')

def _z3(): return json.loads((Path(__file__).resolve().parent / 'stats3.json').read_text(encoding='utf-8'))
def p3steps():
    """Left the known questions, a line for each platform. Right the new ones, a line for each judge."""
    Z = _z3()['levels']; top, ph = 40, 168; h = top + ph + 40; lo, hi = 60, 100; y = lambda v: top + ph * (hi - v) / (hi - lo); o = ''
    xl = [62, 172, 282]; xr = [402, 474, 546]; st = [('Original', 'definitions'), ('Repaired', 'definitions'), ('plus form-', 'based agent')]
    o += T(30, 14, 'The 100 known questions, three platforms', 9.5, INK, weight=700) + T(380, 14, '295 new questions', 9.5, INK, weight=700)
    for v in (60, 70, 80, 90, 100): o += L(30, y(v), 330, y(v)) + L(380, y(v), W, y(v)) + T(24, y(v) + 3, v, 8.2, SUB, 'end') + T(374, y(v) + 3, v, 8.2, SUB, 'end')
    for xs in (xl, xr):
        for x, t in zip(xs, st): o += lines(x, top + ph + 16, t, 8.2, MUT, 11, 'middle')
    for p in 'SDF':
        a = [Z[n]['A' + p] for n in ('known old', 'known new', 'known form')]; f = [Z[n]['A' + p] for n in ('known opus old', 'known opus new')]; off = {'S': -5, 'D': 0, 'F': 5}[p]
        o += ''.join(L(xl[i] + off, y(a[i]), xl[i + 1] + off, y(a[i + 1]), PC[p], 1.8) for i in (0, 1)) + L(xl[0] + off, y(f[0]), xl[1] + off, y(f[1]), PC[p], 1.6, '4 3') + ''.join(M(p, xl[i] + off, y(v), 4.4) for i, v in enumerate(a)) + ''.join(M(p, xl[i] + off, y(v), 4.4) for i, v in enumerate(f))
    o += T(xl[1] + 16, y(97.2), 'frontier model', 8.4, INK, weight=600) + T(xl[0] + 20, y(66) + 12, 'economy model', 8.4, INK, weight=600)
    for j, d, c in (('A', '', LEAF), ('B', '4 3', MUT)):
        a = [Z[n][j] for n in ('unseen old', 'unseen new', 'unseen form')]
        o += ''.join(L(xr[i], y(a[i]), xr[i + 1], y(a[i + 1]), c, 1.8, d) for i in (0, 1)) + ''.join(f'<circle cx="{xr[i]}" cy="{y(v):.1f}" r="4.6" fill="{c if j == "A" else SURF}" stroke="{SURF if j == "A" else c}" stroke-width="{1.4 if j == "A" else 2}"/>' + T(xr[i], y(v) + (-9 if j == 'A' else 17), f'{v:.0f}', 8.6, INK, 'middle', 600) for i, v in enumerate(a))
    o += T(xr[0] + 14, y(80.3) - 22, 'judge A', 8.2, MUT, 'end') + T(xr[0] + 14, y(74.2) + 30, 'judge B', 8.2, MUT, 'end')
    return svg(h, o + ''.join(M(p, 116 + i * 74, 27, 4) + T(124 + i * 74, 30, NAME[p], 8.4, MUT) for i, p in enumerate('SDF')), 'Good answers after each change, on known and on new questions')

def p3holds():
    Z = _z3(); E = Z['effects']; s = next(v for k, v in Z['fixed'].items() if k.startswith('second company')); pc = next(v for k, v in Z['fixed'].items() if k.startswith('program C')); E['desk']['C'] = pc['desk']; E['form']['C'] = pc['step']; E['form against opus new']['C'] = pc['againstnew']; E['shop'] = dict(A=s['A'], B=[s['formB'] - s['loopB'], s['Blow'], s['Bhigh']])
    G = [('Repaired definitions, same agent', [('100 known questions', 'desk'), ('295 new, given mix', 'unseen desk'), ('240 independent questions', 'indep desk'), ('240, writers knew the repair', 'informed desk')]), ('Form-based agent, same definitions', [('100 known questions', 'form'), ('295 new questions', 'unseen form'), ('200 at a second company', 'shop'), ('74 new questions', '75 form cheap')]), ('Economy minus frontier model, same definitions', [('100 known questions', 'form against opus new'), ('150 in other words', 'words form against opus'), ('74 new questions', '75 form against opus loop')])]
    lab, pw, rh, top = 190, W - 190 - 14, 28, 30; lo, hi = -35, 28; f = lambda v: lab + pw * (v - lo) / (hi - lo); y = top; o = ''; body = ''
    for g, rs in G:
        body += T(0, y + 15, g, 9.6, INK, weight=700); y += 21
        for n, k in rs:
            c = y + rh / 2; body += T(lab - 12, c + 3.5, n, 9, INK, 'end'); m = [j for j in 'ABC' if j in E[k]]
            for i, j in enumerate(m):
                e = E[k][j]; cy = c + (i - (len(m) - 1) / 2) * 8.8; col = PC['D'] if j == 'C' else LEAF; body += L(f(max(e[1], lo)), cy, f(min(e[2], hi)), cy, col, 2)
                body += f'<circle cx="{f(e[0]):.1f}" cy="{cy:.1f}" r="4.8" fill="{LEAF}" stroke="{SURF}" stroke-width="1.2"/>' if j == 'A' else f'<circle cx="{f(e[0]):.1f}" cy="{cy:.1f}" r="4" fill="{SURF}" stroke="{LEAF}" stroke-width="2"/>' if j == 'B' else f'<rect x="{f(e[0]) - 4:.1f}" y="{cy - 4:.1f}" width="8" height="8" fill="{col}" stroke="{SURF}" stroke-width="1"/>'
            y += rh
        y += 5; body += L(0, y - 2, W, y - 3, '#e4eadd', .8)
    o += R(f(-5), top - 6, f(5) - f(-5), y - top, '#eef3e9')
    for v in (-30, -20, -10, 0, 10, 20): o += L(f(v), top - 6, f(v), y - 6, MUT if v == 0 else GRID) + T(f(v), y + 9, f'{v:+d}'.replace('-', '−') if v else '0', 8.4, SUB, 'middle')
    o += f'<circle cx="{lab + 6}" cy="9" r="5" fill="{LEAF}"/>' + T(lab + 16, 12.5, 'judge A', 8.8, INK) + f'<circle cx="{lab + 80}" cy="9" r="4.3" fill="{SURF}" stroke="{LEAF}" stroke-width="2"/>' + T(lab + 90, 12.5, 'judge B', 8.8, INK) + R(lab + 150, 5, 8, 8, PC['D']) + T(lab + 164, 12.5, 'program without AI', 8.8, INK)
    return svg(y + 30, o + body + T(lab + pw / 2, y + 26, 'Difference in good answers, percentage points', 8.8, MUT, 'middle'), 'What carries over from known to new and independent questions')

def p3ladder():
    """Test 7: good answers on the 240 independent questions at every step, with the mean of Study 1 (Phase II) as a grey line beside them."""
    Z = _z3(); L1 = json.loads((Path(__file__).resolve().parent / 'stats.json').read_text(encoding='utf-8'))['levels']; V = Z['levels']; mean = lambda k: sum(L1[k]['A'][p] for p in 'SDF') / 3
    G = [('Economy model', [('Raw data', 'step S1', 'D raw'), ('Prepared tables', 'step S2', 'D clean'), ('Star schema, described', 'step S4', 'D star_described'), ('Coded layer', 'step S5', 'D layer'), ('Coded layer + definitions', 'step S9', 'D layer_text')]), ('Frontier model', [('Raw data', 'step F S1', 'O raw'), ('Coded layer + definitions', 'step F S9', 'O layer_text')])]
    lab, pw, rh, top = 168, W - 168 - 14, 31, 30; f = lambda v: lab + pw * (v - 30) / 70; y = top; o = body = ''
    for g, rs in G:
        body += T(0, y + 15, g, 9.6, INK, weight=700); y += 20
        for n, k, k1 in rs:
            c = y + rh / 2; v = V[k]; x1 = f(mean(k1)); body += T(lab - 12, c + 3.5, n, 9, INK, 'end') + L(x1, c - 11, x1, c + 11, SUB, 2.4)
            body += f'<circle cx="{f(v["A"]):.1f}" cy="{c - 8.8:.1f}" r="4.8" fill="{LEAF}" stroke="{SURF}" stroke-width="1.2"/><circle cx="{f(v["B"]):.1f}" cy="{c:.1f}" r="4" fill="{SURF}" stroke="{LEAF}" stroke-width="2"/>' + R(f(v['C']) - 4, c + 4.8, 8, 8, PC['D'], s=SURF); y += rh; body += L(lab, y, W - 14, y, '#eef1ea', .8)
        y += 6
    for v in range(30, 101, 10): o += L(f(v), top - 4, f(v), y - 6, GRID) + T(f(v), y + 8, str(v), 8.4, SUB, 'middle')
    a = lab + 4; o += f'<circle cx="{a}" cy="9" r="5" fill="{LEAF}"/>' + T(a + 10, 12.5, 'judge A', 8.8, INK) + f'<circle cx="{a + 66}" cy="9" r="4.3" fill="{SURF}" stroke="{LEAF}" stroke-width="2"/>' + T(a + 76, 12.5, 'judge B', 8.8, INK) + R(a + 128, 5, 8, 8, PC['D']) + T(a + 142, 12.5, 'program, 170 of them', 8.8, INK) + L(a + 256, 2, a + 256, 16, SUB, 2.2) + T(a + 264, 12.5, 'Study 1, judge A', 8.8, INK)
    return svg(y + 28, o + body + T(lab + pw / 2, y + 24, 'Good answers in percent of 240 independent questions', 8.8, MUT, 'middle'), 'Good answers of both models at each step on the independent questions')

KEYS = [('Data preparation', 'raw', 'clean'), ('Star schema with keys', 'clean', 'star'), ('Descriptions', 'star', 'star_described'), ('Coded layer, not the star', 'star_described', 'layer'), ('One sentence added', 'layer', 'note'),
        ('Ontology on raw data', 'raw', 'raw_ontology'), ('Ontology on coded layer', 'layer', 'layer_ontology'), ('Definitions in the prompt', 'layer', 'layer_text')]
def keyfig(names=('Economy model', 'Frontier model')):
    Z = json.loads((Path(__file__).resolve().parent / 'stats.json').read_text(encoding='utf-8')); lab, pw, gap, rh, top = 168, 192, 22, 36, 52; h = top + rh * len(KEYS) + 34; lo, hi = -20, 28; o = ''
    a0 = lab + 2; o += f'<circle cx="{a0}" cy="8" r="5" fill="{LEAF}"/>' + T(a0 + 10, 11.5, 'judge A', 8.8, INK) + f'<circle cx="{a0 + 72}" cy="8" r="4.3" fill="{SURF}" stroke="{LEAF}" stroke-width="2"/>' + T(a0 + 82, 11.5, 'judge B', 8.8, INK) + f'<path d="M{a0 + 140} 8 l5.5 -5.5 l5.5 5.5 l-5.5 5.5 Z" fill="{PC["D"]}"/>' + T(a0 + 156, 11.5, 'judge A, without the 29 date questions', 8.8, INK)
    for k, a in enumerate('DO'):
        x0 = lab + k * (pw + gap); f = lambda v: x0 + pw * (v - lo) / (hi - lo)
        o += T(x0, 38, names[k], 10, INK, weight=700) + R(f(-5), top - 4, f(5) - f(-5), rh * len(KEYS) + 4, '#eef3e9')
        for v in (-20, -10, 0, 10, 20): o += L(f(v), top - 4, f(v), top + rh * len(KEYS), MUT if v == 0 else GRID) + T(f(v), top + rh * len(KEYS) + 14, f'{v:+d}'.replace('-', '−') if v else '0', 8.4, SUB, 'middle')
        for i, (n, b, c) in enumerate(KEYS):
            y = top + rh * i + rh / 2
            if k == 0: o += T(lab - 10, y + 3.5, n, 9.2, INK, 'end', 600)
            e = [(Z['note'][f'{a} layer A']['mean'], 'a'), (Z['note'][f'{a} layer B']['mean'], 'b'), (Z['note'][f'{a} layer A']['rest'], 'r')] if c == 'note' else [(Z['effects'][f'{a} {b} {c}'][v], m) for v, m in (('A', 'a'), ('B', 'b'), ('AR', 'r'))]
            for q, (g, m) in enumerate(e):
                cy = y + (q - (len(e) - 1) / 2) * 10; col = PC['D'] if m == 'r' else LEAF; u = f(g[0]); o += L(f(max(g[1], lo)), cy, f(min(g[2], hi)), cy, col, 2)
                o += f'<circle cx="{u:.1f}" cy="{cy:.1f}" r="4.8" fill="{LEAF}" stroke="{SURF}" stroke-width="1.2"/>' if m == 'a' else f'<circle cx="{u:.1f}" cy="{cy:.1f}" r="4" fill="{SURF}" stroke="{LEAF}" stroke-width="2"/>' if m == 'b' else f'<path d="M{u - 5.2:.1f} {cy:.1f} l5.2 -5.2 l5.2 5.2 l-5.2 5.2 Z" fill="{col}" stroke="{SURF}" stroke-width="1"/>'
    for i in range(1, len(KEYS)): o += L(0, top + rh * i, W, top + rh * i, '#e4eadd', .8)
    o += T(lab + pw + gap / 2, h - 4, 'Change in good answers, percentage points, mean of three platforms', 8.8, MUT, 'middle')
    return svg(h, o, 'The main effects by judge and without the date questions')

def forest():
    lab, pw, gap, rh, top = 184, 187, 22, 22, 46; h = top + rh * 11 + 32; o = ''; lo, hi = -20, 30
    o += legend_p(lab + 4, 11) + f'<path d="M{lab + 252} 8 l5 -5 l5 5 l-5 5 Z" fill="{INK}"/>' + T(lab + 266, 11, 'mean, 95% interval', 8.5, MUT)
    for k, a in enumerate('DO'):
        x0 = lab + k * (pw + gap); f = lambda v: x0 + pw * (v - lo) / (hi - lo)
        o += T(x0, 32, MODEL[a], 9.5, INK, weight=700) + R(f(-5), top - 4, f(5) - f(-5), rh * 11 + 4, '#eef3e9')
        for v in (-20, -10, 0, 10, 20, 30): o += L(f(v), top - 4, f(v), top + rh * 11, MUT if v == 0 else GRID, 1) + (T(f(v), top + rh * 11 + 14, f'{v:+d}'.replace('-', '−') if v else '0', 8.2, SUB, 'middle') if abs(v) < 30 else '')
        for i, (n, b, c) in enumerate(STEPS):
            y = top + rh * i + rh / 2
            if k == 0: o += T(lab - 8, y + 3, n, 8.8, INK, 'end')
            for j, p in enumerate('SDF'): o += M(p, f(step(p, a, b, c)[0]), y - 4, 3.7)
            g = pooled(a, b, c); cy = y + 5
            o += L(f(g[1]), cy, f(g[2]), cy, INK, 1.4) + f'<path d="M{f(g[0]) - 4:.1f} {cy:.1f} l4 -4 l4 4 l-4 4 Z" fill="{INK}" stroke="{SURF}" stroke-width="1"/>'
    for i in range(1, 11): o += L(0, top + rh * i, W, top + rh * i, '#edf1e8', .7)
    o += T(lab + pw + gap / 2, h - 2, 'Change in good answers, percentage points', 8.5, MUT, 'middle')
    return svg(h, o, 'Effect of every piece on the share of good answers')

def verdicts():
    lab, gap, rh, top = 168, 12, 16.4, 46; pw = (W - lab - 2 * gap) / 3; h = top + rh * 12 + 26; o = ''; x = lab
    for v, n in (('good', 'Good'), ('fair', 'Right but incomplete'), ('useless', 'No help'), ('misleading', 'Misleading')): o += R(x, 3, 9, 9, VC[v], 2) + T(x + 13, 11, n, 8.5, MUT); x += 28 + tw(n, 8.5)
    for k, p in enumerate('SDF'):
        x0 = lab + k * (pw + gap); o += T(x0, 32, NAME[p], 9.5, INK, weight=700)
        for v in (0, 50, 100): o += T(x0 + pw * v / 100, top + rh * 12 + 12, v, 8.2, SUB, 'start' if v == 0 else 'end' if v == 100 else 'middle')
        for i, s in enumerate(SET):
            y = top + rh * i
            if k == 0: o += T(lab - 8, y + 10, SHORT[s], 8.8, INK, 'end')
            x = x0
            for v in ('good', 'fair', 'useless', 'misleading'):
                w = pw * share(sel(p, 'D', s), (v,)) / 100
                o += R(x, y + 1.5, max(w - 1.2, .3), 11, VC[v]); 
                if v in ('good', 'misleading') and w > 15: o += T(x + w / 2 - .6, y + 10, f'{share(sel(p, "D", s), (v,)):.0f}', 8, '#ffffff', 'middle', 600)
                x += w
    o += T(lab + (W - lab) / 2, h - 2, 'Percent of 300 answers', 8.5, MUT, 'middle')
    return svg(h, o, 'Verdicts for the economy model, by setup and platform')

def end_of_data():
    lab, pw, gap, rh, top = 168, 190, 24, 17, 46; h = top + rh * 12 + 32; o = ''
    o += f'<circle cx="{lab + 5}" cy="8" r="4.3" fill="#c8472f"/>' + T(lab + 14, 11, 'the 29 questions about the last day', 8.5, MUT) + f'<circle cx="{lab + 225}" cy="8" r="4.3" fill="{LEAF}"/>' + T(lab + 235, 11, 'the other 71', 8.5, MUT)
    for k, a in enumerate('DO'):
        x0 = lab + k * (pw + gap); f = lambda v: x0 + pw * v / 100
        o += T(x0, 32, MODEL[a], 9.5, INK, weight=700)
        for v in (0, 25, 50, 75, 100): o += L(f(v), top - 4, f(v), top + rh * 12, GRID) + T(f(v), top + rh * 12 + 14, v, 8.2, SUB, 'start' if v == 0 else 'end' if v == 100 else 'middle')
        for i, s in enumerate(SET):
            y = top + rh * i + rh / 2
            u = sum(share(sel(p, a, s, lambda x: x['question_id'] in END)) for p in 'SDF') / 3; v = sum(share(sel(p, a, s, lambda x: x['question_id'] not in END)) for p in 'SDF') / 3
            if k == 0: o += T(lab - 8, y + 3, SHORT[s], 8.8, INK, 'end')
            o += L(f(u), y, f(v), y, '#b9c4b1', 1.6) + f'<circle cx="{f(u):.1f}" cy="{y:.1f}" r="4.3" fill="#c8472f" stroke="{SURF}" stroke-width="1.4"/><circle cx="{f(v):.1f}" cy="{y:.1f}" r="4.3" fill="{LEAF}" stroke="{SURF}" stroke-width="1.4"/>'
    o += T(lab + pw + gap / 2, h - 3, 'Good answers, percent, mean of three platforms', 8.5, MUT, 'middle')
    return svg(h, o, 'Questions that need the last day of the data against all others')

def cost():
    import math
    x0, x1, y0, y1 = 44, W - 12, 262, 24; lo, hi = math.log10(.05), math.log10(20)
    f = lambda c: x0 + (x1 - x0) * (math.log10(c) - lo) / (hi - lo); g = lambda v: y0 - (y0 - y1) * (v - 35) / 65; o = ''
    for v in (40, 50, 60, 70, 80, 90, 100): o += L(x0, g(v), x1, g(v)) + T(x0 - 7, g(v) + 3, v, 8.2, SUB, 'end')
    for c in (.05, .1, .2, .5, 1, 2, 5, 10, 20): o += L(f(c), y0, f(c), y0 + 4, SUB) + T(f(c), y0 + 15, f'{c:g}', 8.2, SUB, 'middle')
    place = {('D', 'raw'): (8, 3, 'start'), ('D', 'raw_ontology'): (8, 3, 'start'), ('D', 'layer_text'): (-6, -9, 'start'), ('D', 'star_ontology'): (8, -1, 'start'), ('D', 'layer'): (-6, 15, 'start'), ('D', 'clean'): (9, 10, 'start'),
             ('O', 'raw'): (8, 12, 'middle'), ('O', 'raw_ontology'): (37, -9, 'end'), ('O', 'layer'): (-8, 12, 'end'), ('O', 'star_ontology'): (0, -9, 'middle'), ('O', 'star_described'): (-9, 3, 'end')}
    for a in 'DO':
        for s in SET:
            c = sum(100 * sum(float(x['cost_usd'] or 0) for x in sel(p, a, s)) / len(sel(p, a, s)) for p in 'SDF') / 3; v = sum(share(sel(p, a, s)) for p in 'SDF') / 3
            col = LEAF if a == 'D' else '#2563c9'
            o += (f'<circle cx="{f(c):.1f}" cy="{g(v):.1f}" r="4.6" fill="{col}" stroke="{SURF}" stroke-width="1.4"/>' if a == 'D' else f'<rect x="{f(c) - 4.2:.1f}" y="{g(v) - 4.2:.1f}" width="8.4" height="8.4" fill="{col}" stroke="{SURF}" stroke-width="1.4"/>')
            if (a, s) in place: dx, dy, an = place[a, s]; o += T(f(c) + dx, g(v) + dy, SHORT[s], 8.2, INK, an)
    o += f'<circle cx="{x0 + 6}" cy="8" r="4.6" fill="{LEAF}"/>' + T(x0 + 15, 11, MODEL['D'] + ', as billed', 8.5, MUT) + R(x0 + 204, 3.6, 8.6, 8.6, '#2563c9') + T(x0 + 219, 11, MODEL['O'] + ', at list price', 8.5, MUT)
    o += T((x0 + x1) / 2, y0 + 31, 'Cost of one answer, US cents, logarithmic scale', 8.5, MUT, 'middle') + T(11, (y0 + y1) / 2, 'Good answers, percent', 8.5, MUT, 'middle', rot=-90)
    return svg(298, o, 'Cost of an answer against the share of good answers')

def headroom_of(p, s):
    q = defaultdict(int)
    for x in sel(p, 'D', s): q[x['question_id']] += x['verdict'] == 'good'
    return dict(one=share(sel(p, 'D', s)), any=sum(v >= 1 for v in q.values()), maj=sum(v >= 2 for v in q.values()), all=sum(v == 3 for v in q.values()))
def headroom():
    lab, rh, top = 172, 18, 32; pw = W - lab - 20; h = top + rh * 12 + 30; f = lambda v: lab + pw * (v - 20) / 80; o = ''
    o += R(lab, 4, 22, 6, '#cfe3c6', 3) + T(lab + 27, 11, 'right in all three runs to right in at least one', 8.5, MUT) + f'<circle cx="{lab + 292}" cy="8" r="4.3" fill="{LEAF}"/>' + T(lab + 302, 11, 'single run', 8.5, MUT)
    for v in (20, 40, 60, 80, 100): o += L(f(v), top - 4, f(v), top + rh * 12) + T(f(v), top + rh * 12 + 13, v, 8.2, SUB, 'middle')
    for i, s in enumerate(SET):
        y = top + rh * i + rh / 2; m = {k: sum(headroom_of(p, s)[k] for p in 'SDF') / 3 for k in ('one', 'any', 'all')}
        o += T(lab - 8, y + 3, SHORT[s], 8.8, INK, 'end') + R(f(m['all']), y - 3.5, f(m['any']) - f(m['all']), 7, '#cfe3c6', 3.5) + f'<circle cx="{f(m["one"]):.1f}" cy="{y:.1f}" r="4.5" fill="{LEAF}" stroke="{SURF}" stroke-width="1.4"/>' + T(f(m['any']) + 6, y + 3, f"{m['any']:.0f}", 8.2, INK) + T(f(m['all']) - 6, y + 3, f"{m['all']:.0f}", 8.2, INK, 'end')
    o += T(lab + pw / 2, h - 3, 'Questions of 100, DeepSeek V4.1 Flash, mean of three platforms', 8.5, MUT, 'middle')
    return svg(h, o, 'How stable the economy model is over three runs')

def phase1():
    cols = [('Study 1: ERD', 'right answers, %', [('Names only', 38), ('ERD', 40), ('ERD + one page', 93)]),
            ('Study 2: semantic model', 'right answers, %', [('Model only', 59), ('Model + one page', 95), ('Model + measures', 99), ('Measures only', 95)]),
            ('Study 3: coded layer', 'fine, %, after repairs', [('Own SQL', 72), ('Power BI', 79), ('Coded layer', 82)]),
            ('Study 4: ontology', 'fine answers, %', [('Page + own SQL', 75), ('Power BI', 73), ('Ontology', 71), ('Graph + page', 67), ('Graph alone', 36)])]
    o = ''; cw = (W - 24) / 2; pos = [(0, 0), (cw + 24, 0), (0, 108), (cw + 24, 108)]
    for (x, y), (t, u, rows) in zip(pos, cols):
        o += T(x, y + 12, t, 9.8, INK, weight=700) + T(x + cw, y + 12, u, 8, SUB, 'end')
        for i, (n, v) in enumerate(rows):
            yy = y + 21 + i * 16; bx = x + 108; bw = (cw - 108 - 28) * v / 100
            o += T(bx - 7, yy + 9, n, 8.6, INK, 'end') + f'<path d="M{bx} {yy} h{bw - 3:.1f} a3 3 0 0 1 3 3 v5 a3 3 0 0 1 -3 3 h-{bw - 3:.1f} Z" fill="{LEAF if v >= 60 else "#a9bfa0"}"/>' + T(bx + bw + 5, yy + 9, v, 8.6, INK, weight=600)
    return svg(212, o, 'Results of the four local studies')

def ontology_map():
    o = DEFS; bx = {}
    def node(k, x, y, w, sub): bx[k] = (x, y, w, 34); return R(x, y, w, 34, '#f1f7ec', 6, '#9fc48f') + T(x + w / 2, y + 14.5, k, 9.2, INK, 'middle', 700) + T(x + w / 2, y + 26.5, sub, 7.6, MUT, 'middle')
    o += node('Person', 0, 74, 104, 'one real person') + node('Policy', 182, 74, 104, 'renewals included') + node('Coverage Year', 352, 74, 104, 'premium and limit') + node('Place', 182, 158, 104, 'city or address') + node('Claim', 352, 158, 104, 'one request to pay') + node('Catastrophe', 182, 220, 104, 'one kind of disaster')
    for i, n in enumerate(('Loss Payment', 'Loss Reserve', 'Expense Payment', 'Expense Reserve')): o += node(n, 474, 96 + i * 42, 108, ('paid, damage', 'set aside, damage', 'paid, handling', 'set aside, handling')[i]) + arrow(473, 113 + i * 42, 458, 166 + i * 6)
    o += arrow(181, 84, 106, 84) + T(143, 78, 'policy holder', 7.8, MUT, 'middle') + arrow(181, 98, 106, 98) + T(143, 111, 'was sold by', 7.8, MUT, 'middle')
    o += arrow(351, 91, 288, 91) + T(319, 85, 'belongs to', 7.8, MUT, 'middle') + arrow(234, 109, 234, 156) + T(240, 136, 'insures', 7.8, MUT) + arrow(404, 157, 404, 110) + T(398, 136, 'recorded against', 7.8, MUT, 'end')
    o += f'<path d="M404 193 V237 H289" fill="none" stroke="{SUB}" stroke-width="1.3" marker-end="url(#a)"/>' + T(398, 230, 'is linked to', 7.8, MUT, 'end')
    o += R(0, 6, W, 46, '#ffffff', 6, '#c7dabb') + T(10, 22, '27 rules in plain sentences, each linked to the things it is about', 9.2, INK, weight=700) + T(10, 38, '"2024 is not final"   "Person with two roles"   "Zero, none and not known"   "Which year is meant"   ...', 8.2, MUT)
    return svg(268, o, 'The ontology in Microsoft Fabric: ten entity types and ten relationships')

FIG = dict(overview=overview, keyfig=keyfig, pipeline=pipeline, main=main_dots, forest=forest, verdicts=verdicts, end=end_of_data, cost=cost, headroom=headroom, phase1=phase1, map=ontology_map, p3agents=p3agents, p3steps=p3steps, p3holds=p3holds, p3ladder=p3ladder)
if __name__ == '__main__':
    import sys
    out = Path(sys.argv[1]); css = "<link href='https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap' rel='stylesheet'>"
    (out / 'figs.html').write_text(f"<meta charset=utf-8>{css}<body style='background:{SURF};width:{W}px;margin:20px'>" + ''.join(f'<p style="font:11px sans-serif;margin:18px 0 6px">{k}</p>{f()}' for k, f in FIG.items()), encoding='utf-8')
