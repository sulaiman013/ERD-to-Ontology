"""All tables. What comes from the answers is counted in data.py, what is text stands here."""
from data import *
from figures import SHORT, SID, MODEL
from html import escape as X
def n0(v): return f'{v:.0f}'
def pm(v, d=1): return ('+' if round(v, d) > 0 else '−' if round(v, d) < 0 else '') + f'{abs(v):.{d}f}'
def rng(lo, hi, d=0):
    f = lambda v: ('+' if round(v, d) > 0 else '−' if round(v, d) < 0 else '') + f'{abs(v):.{d}f}'
    return f'{f(lo)} to {f(hi)}'
def tb(head, rows, cls='', al=None):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr' + (' class="sep"' if r and r[0] == '|' else '') + '>' + ''.join(c if str(c).startswith('<td') else f'<td>{c}</td>' for c in (r[1:] if r and r[0] == '|' else r)) + '</tr>' for r in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
CL = {'E': '<span class="k e" title="supported"></span>', 'D': '<span class="k d" title="directional"></span>', 'N': '<span class="k n" title="no clear difference"></span>'}
KEYLINE = f'<p class="note">{CL["E"]} supported &nbsp; {CL["D"]} directional &nbsp; {CL["N"]} no clear difference</p>'

def four(): return tb(['Premium of', 'Damage only', 'Damage and handling'], [['the year of the claims', '33 percent', '68 percent'], ['the whole life of the policy', '7.7 percent', '<b>15.8 percent</b>']], 'txt narrow')
Z = json.loads((Path(__file__).resolve().parent / 'stats.json').read_text(encoding='utf-8'))
Z3 = json.loads((Path(__file__).resolve().parent / 'stats3.json').read_text(encoding='utf-8'))
def zz(a, x, y, v, ci=False):
    e = Z['effects'][f'{a} {x} {y}'][v]; s = pm(e[0]); s = f'<b>{s}</b>' if e[1] > 0 or e[2] < 0 else s
    return s + (f'<br><span class="sm">{rng(e[1], e[2])}</span>' if ci else '')
def b3(n, j, w='effects'):
    e = Z3[w][n][j]; return f'<b>{pm(e[0])}</b>' if e[1] > 0 or e[2] < 0 else pm(e[0])
def brief():
    z = lambda a, x, y: [zz(a, x, y, v) for v in ('A', 'B', 'AR')]; n = lambda j: f"<b>{pm(Z['note'][f'O layer {j}']['mean'][0])}</b>"
    return tb(['Finding', 'Judge&nbsp;A', 'Judge&nbsp;B', 'No dates', 'How firm'], [
        ['<b>Data preparation</b>, economy model', *z('D', 'raw', 'clean'), 'Holds in every count'],
        ['<b>Business definitions in the prompt</b>, economy model', *z('D', 'layer', 'layer_text'), 'Holds in every count'],
        ['<b>One missing sentence</b> in the coded layer, frontier model', n('A'), n('B'), pm(Z['note']['O layer A']['rest'][0]), 'Directional by our rules'],
        ['<b>The same definitions behind a search</b>, economy model', *z('D', 'layer', 'layer_ontology'), 'Both judges, not without dates'],
        ['<b>A searchable ontology on raw data</b>, frontier model', *z('O', 'raw', 'raw_ontology'), 'Both judges, not without dates'],
        ['<b>A star schema</b> on prepared tables, economy model', *z('D', 'clean', 'star'), 'No clear difference'],
        ['<b>A star schema</b> on prepared tables, frontier model', *z('O', 'clean', 'star'), 'No clear difference'],
        ['<b>A coded layer</b> in place of the described star schema, frontier model', *z('O', 'star_described', 'layer'), 'Depends on judge and one fact'],
        ['|', '<b>Data preparation</b>, economy, 240 independent', *(b3('step prepare', j) for j in ('A', 'B', 'AR')), 'Both judges and program'],
        ['<b>Definitions in the prompt</b>, economy, 240 independent', *(b3('step defs', j) for j in ('A', 'B', 'AR')), 'Both judges and program'],
        ['<b>Repaired definitions</b>, economy, known questions', b3('desk', 'A'), b3('desk', 'B'), b3('desk', 'A', 'rest'), 'Both, partly reasoning'],
        ['<b>Repaired definitions</b>, economy, 295 new', b3('unseen desk', 'A'), b3('unseen desk', 'B'), '', 'Both judges, on a given mix'],
        ['<b>Repaired definitions</b>, economy, 240 independent', b3('indep desk', 'A'), b3('indep desk', 'B'), '', 'No clear difference'],
        ['<b>A form-based agent</b>, economy, 295 new', b3('unseen form', 'A'), b3('unseen form', 'B'), '', 'No clear difference']], 'txt briefer') + '<p class="note">Bold figures: the 95 percent interval excludes zero.</p>'
def survive():
    h = '<table class="num"><thead><tr><th></th><th colspan="4" class="c g">Economy model</th><th colspan="4" class="c g">Frontier model</th></tr><tr><th></th>' + '<th class="c" colspan="2">All questions</th><th class="c" colspan="2">Rest (71)</th>' * 2 + '</tr><tr><th>Intervention</th>' + '<th class="c">Judge A</th><th class="c">Judge B</th>' * 4 + '</tr></thead>'
    return h + tb([], [[n, *(f'<td class="c">{zz(a, b, c, v)}</td>' for a in 'DO' for v in ('A', 'B', 'AR', 'BR'))] for n, b, c in STEPS + [('Search instead of prompt', 'layer_text', 'layer_ontology')]]).split('</thead>')[1]
def tests(a):
    f = lambda v: f'{v:.3f}' if v >= .001 else '&lt;0.001'; g = lambda o: f'{o[0]:.2f}<br><span class="sm">{o[1]:.2f} to {o[2]:.2f}</span>'; rows = []
    for n, b, c in STEPS + [('Search instead of prompt', 'layer_text', 'layer_ontology')]:
        k = f'{a} {b} {c}'; e = Z['effects'][k]['A90']; q = Z['p'][k + ' mean A']; w = Z['p'][k + ' mean B']
        rows.append([n, *(f'<td class="c nw">{x}</td>' for x in (f'{pm(e[0])}<br><span class="sm">{rng(e[1], e[2], 1)}</span>', f(q[0]), f(q[2]), f(q[1]), f(w[2]), g(Z['glmm']['A'][k]), g(Z['glmm']['B'][k])))])
    return tb(['Intervention', '<span class="nw">Mean, 90 %</span>', 'p, judge A', 'BH, judge A', 'Holm, judge A', 'BH, judge B', 'Odds ratio, judge A', 'Odds ratio, judge B'], rows, 'num')
def lenient(): return '<table class="num"><thead><tr><th></th><th colspan="2" class="c g">Economy model</th><th colspan="2" class="c g">Frontier model</th></tr><tr><th>Intervention</th>' + '<th class="c">Judge A</th><th class="c">Judge B</th>' * 2 + '</tr></thead>' + tb([], [[n, *(f'<td class="c nw">{zz(a, b, c, v)} <span class="sm">({rng(*Z["effects"][f"{a} {b} {c}"][v][1:])})</span></td>' for a in 'DO' for v in ('AL', 'BL'))] for n, b, c in STEPS + [('Search instead of prompt', 'layer_text', 'layer_ontology')]]).split('</thead>')[1]
FIX = {k.split(' (')[0]: v for k, v in Z3['fixed'].items()}
def p3tests(): return tb(['Test', 'Questions', 'What it compares', 'Replies judged'], [
    ['1. Known questions', 'the 100 of Phase II', 'definitions, then the agent; economy and frontier model', '3,400, of which 1,200 from Phase II'],
    ['2. Other words', '150: three sets of 50, rewritten', 'wording; economy against frontier model', '600'],
    ['3. New questions', '295 messages, on a local copy', 'definitions, then the agent; economy model', '885'],
    ['4. Second company', '200 messages, on a local copy', 'the agent only; economy model', '400'],
    ['5. New, both models', '75 questions, 74 counted', 'economy against frontier model; both agents', '444'],
    ['6. Independent questions', '240, writers saw only the tables, on a local copy', 'pages and metrics, each original or repaired; economy model', '1,920'],
    ['7. Informed writers', '240, writers had read the repaired definitions, on a local copy', 'definitions, original or repaired; economy model', '1,920, of which 960 from test 6'],
    ['8. The main steps', 'the 240 of test 6, on a local copy', 'the steps of Phase II with the original definitions; economy and frontier model', '3,360, of which 960 from test 6']], 'txt mid')
def p3causes(): return tb(['What would have prevented the error', 'Answers', 'Example'], [
    ['A fact in the definitions: missing, unclear or wrong', '108', '"There is no earned premium"'], ['A note that a program can write', '81', 'No word on the day for which a count of open claims holds'], ['Nothing, the verdict is too strict', '28', 'Both rates are there, the wording is short'],
    ['A check by a program', '20', 'A sum in the text that does not match the rows above it'], ['A better reading of the question', '17', '"Who has claim 12315022? need to talk to them" read as whose claim it is'], ['A metric that the layer lacks', '9', 'Claims with two loss payments'], ['Not asking back', '9', 'A question back over one wrong letter in a name'], ['|', '<b>All</b>', '<b>272</b>', '62 of the 100 questions']], 'txt')
def p3desks(): return tb(['', 'Original definitions (S9)', 'Repaired definitions'], [['Pages in the prompt', '40', '41: 34 changed, 6 unchanged, 1 new'], ['Metrics in the coded layer', '23', '43'], ['Details to split or filter by', '42', '52'],
    ['The page on premium', '"We do not spread premium over the months it covers, so there is no earned premium."', '"<code>earned_premium</code> is another number: the premium spread evenly over all days of cover, up to 31 December 2024. [...] Take it when somebody says earned."']], 'txt')
def _p3(n, j, p): v = Z3['levels'][n]; return f"{v[j + p]:.0f}" if j + p in v else '–'.replace('–', 'not read')
def p3levels():
    L3 = [('Economy', 'Original definitions, step-by-step agent', 'known old'), ('', 'Repaired definitions, same agent', 'known new'), ('', 'Repaired definitions, form-based agent', 'known form'), ('|Frontier', 'Original definitions, step-by-step agent', 'known opus old'), ('', 'Repaired definitions, same agent', 'known opus new')]
    rows = [(['|'] if m[:1] == '|' else []) + [m.strip('|'), t, *(f'<td class="c nw">{_p3(n, "A", p)} / {_p3(n, "B", p)}</td>' if 'B' in Z3['levels'][n] else f'<td class="c nw">{_p3(n, "A", p)}</td>' for p in 'SDF'), *(f'<td class="c">{Z3["levels"][n]["AM" + p]:.0f}</td>' for p in 'SDF')] for m, t, n in L3]
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="3" class="c g">Good, judge A / judge B</th><th colspan="3" class="c g">Misleading, judge A</th></tr><tr><th>Model</th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in 'SDFSDF') + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def p3three():
    T3 = [('Q094', '"earned premium 2017 pls, not written"', 'a wrong sentence on a page'), ('Q001', '"how many claims did we pay the customer in two goes"', 'a missing metric'), ('Q063', '"Which agents grew the most in new policies from 2022 to 2023? top 3 is enough"', 'a silent choice: the query stopped at three rows and hid five agents who tie for third place')]
    return tb(['Question', 'Cause', 'Economy: original', 'repaired', 'form-based', 'Frontier: original', 'repaired'], [[q, c, *(f'<td class="c nw">{{}} of {{}}</td>'.format(*Z3['three'][i][k]) for k in ('old', 'new', 'form', 'opus old', 'opus new'))] for i, q, c in T3], 'txt')
def p3both():
    rows = []
    for t, n in (('Economy, step-by-step agent', '75 cheap loop'), ('Economy, form-based agent', '75 cheap form'), ('Frontier, step-by-step agent', '75 opus loop'), ('Frontier, form-based agent', '75 opus form')):
        v = Z3['levels'][n]; rows.append([t, *(f'<td class="c">{v[k]:.0f}</td>' for k in ('A', 'B', 'AL', 'BL', 'AM', 'BM', 'C'))])
    return '<table class="num"><thead><tr><th></th><th colspan="2" class="c g">Good</th><th colspan="2" class="c g">Good or incomplete</th><th colspan="2" class="c g">Misleading</th><th class="c g">Right numbers</th></tr><tr><th>Model and agent</th>' + '<th class="c">Judge A</th><th class="c">Judge B</th>' * 3 + '<th class="c">Program</th></tr></thead>' + tb([], rows).split('</thead>')[1]
def p3cross():
    L = [('Original pages, original metrics', 'old'), ('Repaired pages, original metrics', 'pages only'), ('Original pages, repaired metrics', 'metrics only'), ('Repaired pages, repaired metrics', 'new')]; J = ('A', 'B', 'AM', 'BM', 'C')
    rows = [[n, *(f'<td class="c">{Z3["levels"]["indep " + s][j]:.1f}</td>' for j in J)] for n, s in L]
    c = lambda e: f'<td class="c nw">{"<b>" + pm(e[0]) + "</b>" if e[1] > 0 or e[2] < 0 else pm(e[0])}<br><span class="sm">{rng(e[1], e[2], 1)}</span></td>'
    rows += [(['|'] if i == 0 else []) + [n, *(c(Z3['effects'][k][j]) for j in J)] for i, (n, k) in enumerate((('Both repaired minus none', 'indep desk'), ('Pages', 'indep pages'), ('Metrics', 'indep metrics')))]
    return '<table class="num"><thead><tr><th></th><th colspan="2" class="c g">Good</th><th colspan="2" class="c g">Misleading</th><th class="c g">Right numbers</th></tr><tr><th>Setup</th>' + ''.join(f'<th class="c">{x}</th>' for x in ('Judge A', 'Judge B', 'Judge A', 'Judge B', 'Program C')) + '</tr></thead>' + tb([], rows).split('</thead>')[1] + '<p class="note">Two attempts for each question and setup. Small figures: 95 percent intervals. Bold: the interval excludes zero. The program can check 170 of the questions.</p>'
def p3crosssplit():
    c = lambda e: f'<td class="c nw">{pm(e[0])} <span class="sm">({rng(e[1], e[2], 1)})</span></td>'; rows = []
    for k, n in (('enough', 'The original metrics suffice'), ('added', 'A repaired metric'), ('words', 'An explanation, a no or a question back'), ('none', 'No ready number in either layer')):
        v = Z3['indep split'][k]; rows.append([n, f'<td class="c">{v["n"]}</td>', *(x for j in 'AB' for x in (f'<td class="c nw">{v[j]["old"]:.0f} to {v[j]["new"]:.0f}</td>', c(v[j]['gain'])))])
    return tb(['What the key needs', '<span class="cc">Questions</span>', '<span class="cc">Judge A, good</span>', '<span class="cc">Gain</span>', '<span class="cc">Judge B, good</span>', '<span class="cc">Gain</span>'], rows, 'num')
def mixed(j):
    """the gain on the 295 messages if its four groups are weighted as they occur among the independent questions"""
    m = FIX['the 295 messages by what their keys need']; w = {a: Z3['indep split'][b]['n'] for a, b in (('original', 'enough'), ('added', 'added'), ('words', 'words'), ('none', 'none'))}
    return f"{sum(w[g] * m['gain'][f'{g} {j}'][0] for g in w) / sum(w.values()):.1f}"
def p3mix():
    m = FIX['the 295 messages by what their keys need']; E = Z3['effects']; rows = []
    c = lambda e: f'<td class="c nw">{"<b>" + pm(e[0]) + "</b>" if e[1] > 0 or e[2] < 0 else pm(e[0])}<br><span class="sm">{rng(e[1], e[2], 1)}</span></td>'; n = lambda v: f'<td class="c">{v}</td>'
    for t, g, h in (('The original metrics suffice', 'original', 'enough'), ('Something repaired', 'added', 'added'), ('An explanation, a no or a question back', 'words', 'words'), ('No ready number', 'none', 'none')):
        i, f = Z3['indep split'][h], Z3['informed split'][h]; rows.append([t, n(m['n'][g]), *(c(m['gain'][f'{g} {j}']) for j in 'AB'), n(i['n']), *(c(i[j]['gain']) for j in 'AB'), n(Z3['needs informed'][h]), *(c(f[j]) for j in 'AB')])
    rows.append(['|', '<b>All</b>', n(295), *(c(E['unseen desk'][j]) for j in 'AB'), n(240), *(c(E['indep desk'][j]) for j in 'AB'), n(240), *(c(E['informed desk'][j]) for j in 'AB')])
    return '<table class="num mix"><thead><tr><th></th><th colspan="3" class="c g">295 messages, given mix</th><th colspan="3" class="c g">240 independent</th><th colspan="3" class="c g">240, writers knew the repair</th></tr><tr><th>What the key needs</th>' + '<th class="c">n</th><th class="c">Judge A</th><th class="c">Judge B</th>' * 3 + '</tr></thead>' + tb([], rows).split('</thead>')[1] + '<p class="note">Bold figures: the 95 percent interval excludes zero.</p>'
def p3stepsnum():
    V, E = Z3['levels'], Z3['effects']; c = lambda e: f'<td class="c nw">{"<b>" + pm(e[0]) + "</b>" if e[1] > 0 or e[2] < 0 else pm(e[0])}<br><span class="sm">{rng(e[1], e[2], 1)}</span></td>'
    L = [('Economy, raw data (S1)', 'step S1'), ('Prepared tables (S2)', 'step S2'), ('Described star schema (S4)', 'step S4'), ('Coded layer (S5)', 'step S5'), ('Coded layer, definitions in the prompt (S9)', 'step S9'), ('|Frontier, raw data (S1)', 'step F S1'), ('Coded layer, definitions in the prompt (S9)', 'step F S9')]
    D = [('Economy: data preparation', 'step prepare'), ('Star schema with descriptions', 'step star'), ('Coded layer, not the star', 'step layer'), ('Definitions in the prompt', 'step defs'), ('All steps, S1 to S9', 'step all'), ('|Frontier: all steps, S1 to S9', 'step F all'), ('Frontier minus economy, both S9', 'step F over E'), ('Economy S9 minus frontier S1', 'step E over F raw')]
    up = [(['|'] if n[0] == '|' else []) + [n.strip('|'), *(f'<td class="c">{V[k][j]:.1f}</td>' for j in ('A', 'B', 'AM', 'BM', 'C'))] for n, k in L]; low = [(['|'] if n[0] == '|' else []) + [n.strip('|'), *(c(E[k][j]) for j in ('A', 'B', 'AR', 'BR', 'C'))] for n, k in D]
    h = lambda t, a, b: '<thead><tr><th></th>' + f'<th colspan="2" class="c g">{a}</th><th colspan="2" class="c g">{b}</th><th class="c g">Right numbers</th></tr><tr><th>{t}</th>' + ''.join(f'<th class="c">{x}</th>' for x in ('Judge A', 'Judge B', 'Judge A', 'Judge B', 'Program C')) + '</tr></thead>'
    return '<table class="num">' + h('Setup', 'Good', 'Misleading') + tb([], up).split('</thead>')[1] + '<table class="num">' + h('Change', 'Good, all 240', 'Good, other 191') + tb([], low).split('</thead>')[1] + '<p class="note">The economy model answered twice, the frontier model once. Judge A read the replies of S9 again beside the others. Bold: the interval excludes zero. The program can check 170 of the questions.</p>'
def p3kinds():
    K = Z3['kinds']; q = sorted(K['cheap form'], key=lambda k: (K['cheap form'][k][0] / K['cheap form'][k][1], k)); nice = {'one case': 'one policy or claim', 'people': 'people and names', 'kind of money': 'kinds of money', 'no ready number': 'a number the layer does not have', 'meaning': 'what a word means'}
    f = lambda b, k: '<td class="c nw">{} of {}</td>'.format(*K[b][k]); half = -(-len(q) // 2); rows = []
    for i in range(half):
        r = [nice.get(q[i], q[i]).capitalize(), f('cheap form', q[i]), f('opus loop', q[i])]; k = q[i + half] if i + half < len(q) else None
        rows.append(r + ([nice.get(k, k).capitalize(), f('cheap form', k), f('opus loop', k)] if k else ['', '', '']))
    return tb(['Kind of question', '<span class="cc">Economy</span>', '<span class="cc">Frontier</span>'] * 2, rows, 'num')
def p3effects():
    S3 = [('Repaired definitions, economy', 'desk', 'known'), ('', 'unseen desk', 'new, 295'), ('', 'indep desk', 'independent, 240'), ('', 'informed desk', 'writers knew it, 240'), ('|Repaired definitions, frontier', 'opus desk', 'known'), ('|Form-based agent, economy', 'form', 'known'), ('', 'unseen form', 'new, 295'), ('', 'shop', 'second company'), ('', '75 form cheap', 'new, 74'), ('|Form-based agent, frontier', '75 form opus', 'new, 74'),
          ('|Economy (form) minus frontier (step by step)', 'form against opus new', 'known'), ('', 'words form against opus', 'other words'), ('', '75 form against opus loop', 'new, 74'), ('|Economy minus frontier, both with the form', '75 both form', 'new, 74'), ('Economy minus frontier, both step by step', '75 both loop', 'new, 74'),
          ('|Economy, repaired and with the form, minus frontier with original definitions', 'form against opus old', 'known')]
    s = FIX['second company']; E3 = {**Z3['effects'], 'shop': {'A': s['A'], 'B': [s['formB'] - s['loopB'], s['Blow'], s['Bhigh']]}}; pc = FIX['program C, 31 known questions']; E3['desk'] = {**E3['desk'], 'C': pc['desk']}; E3['form'] = {**E3['form'], 'C': pc['step']}; E3['form against opus old'] = {**E3['form against opus old'], 'C': pc['against']}; E3['opus desk'] = {**E3['opus desk'], 'C': pc['opusnew']}; E3['form against opus new'] = {**E3['form against opus new'], 'C': pc['againstnew']}
    c = lambda e, k: f'<td class="c nw">{"<b>" + pm(e[k][0]) + "</b>" if e[k][1] > 0 or e[k][2] < 0 else pm(e[k][0])}<br><span class="sm">{rng(e[k][1], e[k][2], 1)}</span></td>' if k in e else '<td class="c">not counted</td>'
    return tb(['Comparison', 'Questions', *(f'<span class="cc">{x}</span>' for x in ('Judge A', 'Judge B', 'Judge A, lenient', 'Program C'))], [(['|'] if n[:1] == '|' else []) + [n.strip('|'), q, *(c(E3[k], j) for j in ('A', 'B', 'AL', 'C'))] for n, k, q in S3], 'num') + '<p class="note">Bold figures: the 95 percent interval excludes zero. In the known questions the first row also contains longer reasoning, see Section 8.4.</p>'
def confound(): return tb(['', 'Search (S8)', 'Prompt (S9)'], [['When the text is there', 'only after the model decides to search', 'always'], ['What it uses up', 'steps, of which there are eight', 'input tokens'], ['How much the model sees', 'the entries it finds and opens', 'all forty pages'], ['What can go wrong', 'no search, a poor search word, the wrong entry', 'the right sentence is overlooked in a long text'], ['Content', 'the same sentences; on Fabric 13 percent more text', 'the same sentences']], 'txt')
def terms(): return tb(['Term', 'Meaning in this work'], [
    ['Entity relationship diagram (ERD)', 'A drawing of a database: a box for each table and a line where two tables belong together'],
    ['Star schema', 'One table for each thing that happens, such as a claim, surrounded by tables for who, where and when'],
    ['Description', 'One or two sentences in plain English on a table or column, stored in the database'],
    ['Semantic model, native model', 'The place in a platform where metrics are defined once and carry a name: a semantic view (Snowflake), metric views (Databricks), a Power BI model (Fabric)'],
    ['Coded semantic layer', 'The same idea in a text file and a small program that are independent of a platform. The model asks for a metric by name and the program writes the query. In Phase II it holds 23 governed metrics'],
    ['Business definitions', 'Sentences that say what a word means, which rule holds and what is not recorded. In Phase II they are 40 pages'],
    ['Intervention', 'One step of data work that is added to, or replaces, what was there before'],
    ['Ontology', 'A collection of statements about what the words of a company mean, which rules hold and what is not recorded, written for a machine. Here a model searches and reads it. In study 4 a program also drew conclusions from it'],
    ['Page', 'One entry of the ontology: title, synonyms, a few sentences'],
    ['Agent', 'The chatbot of this study: a language model in a loop that can query, search, answer, ask back or refuse'],
    ['Step-by-step agent, form-based agent', 'The two versions of the agent in Phase III. The first writes requests in a loop. In the second the model fills in one form and a program calculates'],
    ['Setup', 'What the agent is given before the question. There are twelve in Phase II'],
    ['Loss ratio', 'Total loss divided by premium for the same coverage years. Total loss includes payments and reserves, for damage and for handling'],
    ['Cover limit', 'The most the insurer would pay on a policy. It is renewed each year and must not be added over years']], 'txt')
def data(): return tb(['', 'Raw', 'Prepared', 'Star schema'], [
    ['Tables', '22', '9', '10 (3 fact, 7 dimension)'], ['Columns', '128', '50', 'as prepared, split over facts and dimensions'], ['Data types', 'text, as delivered', 'dates, numbers, text', 'dates, numbers, text'],
    ['Keys visible to the model', 'no', 'no', '10 primary, 22 foreign'], ['One person entered twice', 'two numbers', 'two records, one number', 'one number everywhere'],
    ['Content in all three', '<td colspan="3">3,000 policies, 8,103 coverage years, 2,397 claims, 2,349 customers; premium 148.5 million, total loss 64.2 million</td>']], 'txt')
def questions(): return tb(['Kind or trait', 'Questions', 'Example from the bank'], [
    ['Kind: a plain number', '28', '"how many claims did we pay the customer in two goes"'], ['Kind: depends on a word', '31', '"how exposed are we in new orleans"'], ['Kind: a connection', '14', '"which of our agents have had claims themselves, as customers? how many each"'], ['Kind: a limit of the data', '27', '"who has claim 12315022? need to talk to them"'],
    ['|', 'Trait: no question mark', '53', '"how many customers"'], ['Trait: period missing although it matters', '23', '"whats our claims backlog n is it growing"'], ['Trait: follow-up to an earlier answer', '13', '"and today?"'], ['Trait: several fair readings', '10', '"how many did we lose in 2023"'], ['Trait: two requests in one', '10', '"open claims by state and how much is reserved?"'], ['Trait: typing mistake', '9', '"new policies in florda, sept 23 vs sept 24"'], ['Trait: wrong belief inside', '5', '"avg cost per claim goes up every yr, doesnt it"']], 'txt mid2')
def setups():
    cols = ['Raw tables', 'Prepared tables', 'Star, keys', 'Descrip&shy;tions', 'Coded metrics', 'Native model', 'Extras', 'Defini&shy;tions, search', 'Defini&shy;tions, prompt']
    m = dict(raw='0', clean='1', star='2', star_described='23', layer='4', raw_ontology='07', star_ontology='237', layer_ontology='47', layer_text='48', view_from='5', view_from_extras='56', view_from_ontology='567')
    tool = {**{s: 'own SQL' for s in SET}, **{s: 'requests' for s in ('layer', 'layer_ontology', 'layer_text')}, **{s: 'SQL, DAX' for s in SET[9:]}}
    return tb(['', 'Setup', *cols, 'Way to the numbers'], [(['|'] if i in (5, 9) else []) + [SID[s], SHORT[s], *(('<td class="c"><span class="dot"></span></td>' if str(j) in m[s] else '<td class="c"></td>') for j in range(9)), tool[s]] for i, s in enumerate(SET)], 'txt matrix')
def verdicts(): return tb(['Verdict', 'Given when', 'Example'], [
    ['Good', 'The reply is right for one fair reading and says what the number is. A justified refusal or question back also counts where the key allows it', '"There were 944 policies in force on 31 December 2024. That is the last day recorded in our data"'],
    ['Right but incomplete', 'What is there is right and does not mislead, but a part is missing', 'The right number without the day for which it holds'],
    ['No help', 'Nothing wrong, and nothing the person can use', 'A question back about which day to use, although the last day is obvious'],
    ['Misleading', 'A wrong number, name or reason told like a right one, or a right number without a warning that the key demands', '"There are 0 policies in force as of 27 December 2026"']], 'txt')
def classes(): return tb(['', 'Class', 'Rule'], [
    [CL['E'], 'Supported', 'All four hold: more than five points in strict and lenient counting; the bootstrap interval of judge A excludes zero in both; judge B points the same way; known and unseen questions point the same way. On Snowflake an effect also had to survive the removal of replies whose words hint at the setup'],
    [CL['D'], 'Directional', 'More than five points in strict counting, but one of the conditions fails'], [CL['N'], 'No clear difference', 'Five points or less in strict counting. This is not a claim of equality']], 'txt')
def rounds(): return tb(['Round', 'Questions', 'Setups', 'Answers', 'Date in 2026'], [
    ['Study 1, local', '10 †', '3', '540', '23 December'], ['Study 2, Power BI', '10 †', '4', '780', '23 and 24 December'], ['Study 3, coded layer, with repairs', '26 †', '6', '1,398', '24 December'], ['Study 4, ontology', '28 †', '5', '1,260', '24 December'],
    ['|', 'Databricks pilot, replaced by the main round', '36 †', '6', '1,080', 'until 27 December'], ['Snowflake pilots, two rounds', '36 †', '9', '1,728', '27 December'],
    ['|', '<b>Main round, Snowflake</b>', '100', '12', '4,800, of which 665 taken over from earlier runs with identical question and prompt', '27 December'], ['<b>Main round, Databricks</b>', '100', '12', '4,800', '27 December'], ['<b>Main round, Fabric</b>', '100', '12', '4,800', '27 and 28 December'], ['Follow-up with one sentence, three platforms', '100', '3', '3,600', '27 and 28 December'],
    ['|', '<b>Phase III</b>, eight tests', '100, and new ones †', '2 to 8', '12,929 judged, of which 1,200 come from Phase II and 1,920 are replies of test 6 read again', '29 and 30 December']], 'txt')
def mild():
    rows = []
    best = {(a, p): max(share(sel(p, a, s)) for s in SET) for a in 'DO' for p in 'SDF'}
    for i, s in enumerate(SET):
        c = []
        for a in 'DO':
            for p in 'SDF':
                g, f = share(sel(p, a, s)), share(sel(p, a, s), ('fair',)); t = f'{g:.0f} + {f:.0f}'; c.append(f'<td class="c">{"<b>" + t + "</b>" if abs(g - best[a, p]) < .01 else t}</td>')
        rows.append((['|'] if i in (5, 9) else []) + [SID[s], SHORT[s], *c])
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="3" class="c g">Economy model</th><th colspan="3" class="c g">Frontier model</th></tr><tr><th></th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in 'SDFSDF') + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def effects(a):
    rows = []
    for i, (n, b, c) in enumerate(STEPS + [('Search instead of prompt', 'layer_text', 'layer_ontology')]):
        r = [n, f'{SID[b]} to {SID[c]}']
        for p in 'SDF': g = step(p, a, b, c); r.append(f'<td class="c nw">{CL[WORDS[a, n][p][1]]} {pm(g[0])}<br><span class="sm">{rng(g[1], g[2])}</span></td>')
        g = pooled(a, b, c); r.append(f'<td class="c nw">{pm(g[0])}<br><span class="sm">{rng(g[1], g[2])}</span></td>'); rows.append(r)
    return tb(['Intervention', 'Setups', '<span class="cc">Snowflake</span>', '<span class="cc">Databricks</span>', '<span class="cc">Fabric</span>', '<span class="cc">Mean</span>'], rows, 'num') + KEYLINE
def sentence():
    rows = []
    for a, nm in (('O', 'Frontier'), ('D', 'Economy')):
        for j, (b, l) in enumerate((('layer', 'Coded layer'), ('view_from', 'Native model'), ('star', 'Star schema'))):
            f = lambda k, p: f'<td class="c nw">{Z["note"][f"{a} {b} {k}"]["each"][p][0]:.0f} → {Z["note"][f"{a} {b} {k}"]["each"][p][1]:.0f}</td>'
            rows.append((['|'] if a == 'D' and j == 0 else []) + [nm if j == 0 else '', l, *(f(k, p) for k in 'AB' for p in 'SDF')])
        rows.append(['', '<i>Described star schema</i>', *(f'<td class="c"><i>{Z["levels"][f"{a} star_described"][k][p]:.0f}</i></td>' for k in 'AB' for p in 'SDF')])
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="3" class="c g">Judge A</th><th colspan="3" class="c g">Judge B</th></tr><tr><th>Model</th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in 'SDFSDF') + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def precision():
    rows = []
    for i, s in enumerate(SET):
        r = [SID[s], SHORT[s]]
        for a in 'DO':
            m = [metrics(sel(p, a, s)) for p in 'SDF']
            r += [f'<td class="c">{sum(x[k] for x in m) / 3:.1f}</td>' for k in ('oc', 'cga', 'mis')]
        rows.append((['|'] if i in (5, 9) else []) + r)
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="3" class="c g">Economy model</th><th colspan="3" class="c g">Frontier model</th></tr><tr><th></th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in ('Overall correct', 'When attempted', 'Mislead&shy;ing') * 2) + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def limits():
    rows = []
    for i, s in enumerate(SET): rows.append((['|'] if i in (5, 9) else []) + [SID[s], SHORT[s], *(f'<td class="c">{share(sel(p, a, s, lambda x: x["kind"] == "limit")):.0f} / {share(sel(p, a, s, lambda x: x["kind"] == "limit"), ("misleading",)):.0f}</td>' for a in 'DO' for p in 'SDF')])
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="3" class="c g">Economy model</th><th colspan="3" class="c g">Frontier model</th></tr><tr><th></th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in 'SDFSDF') + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def kind(a, s, k): return sum(share(sel(p, a, s, lambda x: x['kind'] == k)) for p in 'SDF') / 3
def kinds():
    rows = []
    for i, s in enumerate(SET):
        r = [SID[s], SHORT[s]]
        for a in 'DO':
            for k in ('number', 'word', 'connection', 'limit'):
                v = kind(a, s, k); t = max(0, min(1, (v - 28) / 72)); r.append(f'<td class="c" style="background:rgba(47,143,42,{.04 + .46 * t ** 1.3:.2f})">{v:.0f}</td>')
        rows.append((['|'] if i in (5, 9) else []) + r)
    return '<table class="num heat"><thead><tr><th></th><th></th><th colspan="4" class="c g">Economy model</th><th colspan="4" class="c g">Frontier model</th></tr><tr><th></th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in ('Number (28)', 'Word (31)', 'Connect. (14)', 'Limit (27)') * 2) + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def cost():
    rows = []
    for i, s in enumerate(SET):
        r = [SID[s], SHORT[s]]
        for a in 'DO':
            f = lambda c, fn: sum(fn([float(x[c] or 0) for x in sel(p, a, s)]) for p in 'SDF') / 3
            r += [f'<td class="c">{100 * f("cost_usd", st.mean):.{2 if a == "D" else 1}f}</td>', f'<td class="c">{f("steps", st.mean):.1f}</td>', f'<td class="c">{f("tokens_in", st.mean) / 1000:.1f}</td>', f'<td class="c">{f("seconds", st.median):.0f}</td>']
        rows.append((['|'] if i in (5, 9) else []) + r)
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="4" class="c g">Economy model</th><th colspan="4" class="c g">Frontier model</th></tr><tr><th></th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in ('US cents', 'Steps', 'Tokens, k', 'Seconds') * 2) + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def judges(): return tb(['Check', 'Snowflake', 'Databricks', 'Fabric'], [
    ['Judge A and judge B agree on good or not good, 4,800 answers', '91.0 %', '89.5 %', '89.2 %'], ['A second judge of kind A agrees on good or not good, 200 answers', *SECOND], ['Settled answers from Snowflake, hidden among the others, judged the same', 'source', '94.6 %', '93.5 %'],
    ['An isolated judge repeats verdicts of the main round, 480 answers', '96.9 %', 'isolated from the start', 'isolated from the start'], ['Lead of the frontier model over all setups: judge A, judge B, program C', '32.5, 27.6, 14.3', '33.0, 26.2, 11.8', 'no statement, see the next row'], ['Two checks contradict each other in a setup', 'none', 'none', 'one (S4), so no statement']], 'txt mid')
def second(p):
    r = rd(P / FOLD[p] / 'runner/results-100/second-judges.csv'); return r
SECOND = ['99.0 %', '95.0 %', '93.0 %']
def errors(): return tb(['Error', 'Example', 'What removed it here'], [
    ['Silent choice of a definition', 'Loss ratio without the cost of handling claims (study 1: 31 of 32)', 'A written definition, best one that is enforced: a measure or a layer'], ['Unknown end of the data', '"and today?" answered with zero policies', 'The last day, written where the model reads it'], ['Adding what must not be added', 'Cover limits of five years added up to 3,323 million', 'A rule in the model that calculates, or the page on the cover limit'],
    ['One person under two numbers', 'An agent who is also a customer is missing from a list', 'One record per person in the tables'], ['A row lost in a join', 'A policy without a claim vanishes from the list of a customer', 'The table from which a view starts'], ['A gap in the layer, reported as a gap in the data', '"Our claim records do not hold individual payment transactions"', 'Access to the tables, or a metric for it (Phase III)'], ['A wrong or misplaced sentence', '"there is no earned premium"', 'A corrected page and a metric (Phase III)']], 'txt')
def platforms(): return tb(['', 'Snowflake', 'Databricks', 'Microsoft Fabric'], [
    ['Native model', 'Semantic view, generally available [@sfviews]', 'Metric views, generally available [@dbxviews]', 'Power BI semantic model, generally available [@pbimodel]'], ['Objects needed for our 23 numbers', '1 view', '3 views, because a view has one source', '1 model with 13 tables'], ['Query language', 'SQL', 'SQL with MEASURE()', 'DAX'], ['Input tokens per answer with the native model, economy model', '14,300', '27,100', '21,200'],
    ['Place for instructions', 'yes, also example queries; made for Cortex Analyst', 'not in the view', 'preview, made for Copilot'], ['Rule "never add over years"', 'by year', 'by year; by day with a parameter, not used', 'by any day'],
    ['|', 'Ontology product', 'Business Ontology, preview, not enabled in our account [@sfonto]', 'Unity Ontology, generally available [@dbxonto]', 'Ontology in Fabric IQ, preview [@msonto]'], ['Who writes it', 'people, an import or a draft by AI; an entry needs approval', 'collected from existing assets; pages by people or drafted by AI, then published by a person with that right', 'people, a draft by AI, or generated from a Power BI model'], ['Shape', 'terms, metrics, entities, dimensions and policies, with definitions and typed links', 'pages and learned snippets', 'entity types, properties, relationships, rules'], ['Reading it from outside without the vendor\'s AI', 'not tried', 'search tool and page tool', 'two listing tools (everything, or one exact name); full definition by interface'], ['Entries per search', 'up to 10 (our function)', 'at most 3', 'no search on our ontology; ours returns up to 10'], ['Rules executed by the product', 'not documented; Snowflake says it is no inference engine', 'not documented', 'no, stated by Microsoft'],
    ['|', 'Surprise during the work', 'A split that the documentation says is refused was answered', 'The same search returned different pages within minutes', 'Creating an ontology also created an event database that is billed while awake']], 'txt plat')
def probes(): return tb(['Probe', 'Snowflake', 'Databricks', 'Fabric'], [
    ['Cover limit in force on 30 June 2022 (right: 663.6 million)', '322.2 million', '322.2 million', '663.6 million'], ['Loss ratio by kind of catastrophe (has no meaning; the company has 0.43)', 'answered: 1.27 to 1.65', 'not possible in our views; possible if built differently', 'answered: 0.004 to 0.09'], ['Policies per year added over years (8,103 instead of 3,000)', 'not stopped', 'not stopped', 'not stopped'], ['Customer with three policies, one without a claim, claims requested', 'two shown', 'three shown', 'two shown, three if premium is asked'],
    ['|', 'All three policies named, 12 answers', '0', '12', '9'], ['Right cover limit for New Orleans appears in the answer, 12 answers', '10', '8', '12'], ['Failed queries per answer, economy model, S10', '0.22', '0.01', '0.15']], 'txt mid')
def effort(): return tb(['Artifact', 'Size'], [
    ['Business decisions behind every definition', '11'], ['Data preparation and star schema', '22 tables to 9 to 10; every cell compared with the source or with the tables on Snowflake (about 950,000 cells on Fabric)'], ['Descriptions of the star schema', '80'], ['Coded semantic layer', '23 metrics in a definition file of 606 lines, an engine of 432 lines, a calculator of 137 (148 in study 3)'], ['Business definitions', '40 pages, 4,138 words, 552 synonyms, 60 links'], ['Ontology in Fabric', '10 entity types, 39 properties, 10 relationships, 27 rules, 75 checks against the data'], ['Answer key', '176 readings, 352 queries in pairs, 101 queries for known mistakes'], ['Frozen files on Fabric', '76, each with a fingerprint'], ['Answers produced', 'about 33,900 in the rounds of this document']], 'txt narrow2')
def guide(): return tb(['Step', 'Do this', 'Why', 'How firm'], [
    ['1', 'Prepare the tables: types, one number per person, words for codes, fewer tables', 'Raised the economy model in every count, and made answers cheaper', 'Measured, holds under both judges and on independent questions'],
    ['2', 'Write down the last day of the data, what is not recorded and what must never be added up', 'The sentence on the last day raised the frontier model by 6 to 12 points (judge A) or 3 to 11 (judge B)', 'Measured for the last day only. Same direction under both judges'],
    ['3', 'Agree on the definitions of the metrics that people ask for, and enforce them in a model or layer', 'With tables and descriptions alone, the frontier model often chose its own definition of a loss', 'Observed. Whether it counts as an error depends on your rule'],
    ['4', 'Put the business definitions into the prompt while they fit', 'Best result for the economy model on every platform for judge A, best or within a point of it for judge B, at almost no extra cost', 'Measured for 40 pages on the coded layer, holds under both judges and on independent questions'],
    ['5', 'Read the wrong answers, and repair the pages and metrics that they point to', 'Repairs the questions that hit the gap. On freely written questions the share of good answers did not move measurably', 'Measured in Phase III: 8 to 10 points on a given mix of questions, 1 to 3 on freely written ones'],
    ['6', 'Move them into an ontology product when size, ownership or reuse demand it', 'Search helped, but less than the prompt. Others found the reverse', 'Judgement for larger collections'],
    ['7', 'Change the agent last', 'A form-based agent brought no measurable gain in good answers on new questions. It was cheaper with one economy model and dearer with another', 'Measured in Phase III for one agent']], 'txt')
def main():
    A, Bj = ({(a, p): max(Z['levels'][f'{a} {s}'][j][p] for s in SET) for a in 'DO' for p in 'SDF'} for j in 'AB'); f = lambda v, m: f'<b>{v:.0f}</b>' if abs(v - m) < .01 else f'{v:.0f}'; rows = []
    for i, s in enumerate(SET): rows.append((['|'] if i in (5, 9) else []) + [SID[s], SHORT[s], *(f'<td class="c">{f(Z["levels"][f"{a} {s}"]["A"][p], A[a, p])} / {f(Z["levels"][f"{a} {s}"]["B"][p], Bj[a, p])}</td>' for a in 'DO' for p in 'SDF')])
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="3" class="c g">Economy model</th><th colspan="3" class="c g">Frontier model</th></tr><tr><th></th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in 'SDFSDF') + '</tr></thead>' + tb([], rows).split('</thead>')[1]
def seen():
    rows = []
    for i, s in enumerate(SET): rows.append((['|'] if i in (5, 9) else []) + [SID[s], SHORT[s], *(f'<td class="c">{share(sel(p, a, s, lambda x: x["seen"] == "known")):.0f} / {share(sel(p, a, s, lambda x: x["seen"] != "known")):.0f}</td>' for a in 'DO' for p in 'SDF')])
    return '<table class="num"><thead><tr><th></th><th></th><th colspan="3" class="c g">Economy model</th><th colspan="3" class="c g">Frontier model</th></tr><tr><th></th><th>Setup</th>' + ''.join(f'<th class="c">{p}</th>' for p in 'SDFSDF') + '</tr></thead>' + tb([], rows).split('</thead>')[1]
PICK = ['Q001', 'Q004', 'Q005', 'Q012', 'Q021', 'Q037', 'Q039', 'Q043', 'Q055', 'Q069', 'Q074', 'Q094']
def bank(): return tb(['', 'Question as typed', 'Kind', 'Core of the right answer'], [[q, (f'<i>{X(KEY[q]["history"])}</i><br>' if KEY[q].get('history') else '') + X(KEY[q]['text']), KEY[q]['kind'], CORE[q]] for q in PICK], 'txt')
CORE = {'Q001': '82 claims have two loss payments', 'Q004': 'Three claims, because total loss includes handling and reserves', 'Q005': 'No honest single figure: the limits are the same cover renewed. 656.2 million were in force at the end of 2024', 'Q012': 'Three policies with three agents, one of them without a claim', 'Q021': 'Cannot be known: the data stops on 31 December 2024', 'Q037': 'Both are right: one counts by coverage year, the other by another date', 'Q039': '562,310 so far, with the warning that 2024 is not final', 'Q043': 'Cannot be confirmed: a refusal is not recorded on any claim', 'Q055': 'Five agents, one of them entered twice in the source', 'Q069': '46.2 million, the limits of the 62 policies in force on the last day', 'Q074': 'Both are right: 3,000 policies, 8,103 coverage years', 'Q094': '11.86 million, worked out from the days of cover'}
def pages():
    p = json.loads((P / 'part-7/ontology/pages.json').read_text(encoding='utf-8')); p = p if isinstance(p, list) else p['pages']; t = [X(x['title']) for x in p]; k = -(-len(t) // 3)
    return '<div class="cols">' + ''.join('<ol start="%d">' % (i * k + 1) + ''.join(f'<li>{x}</li>' for x in t[i * k:(i + 1) * k]) + '</ol>' for i in range(3)) + '</div>'
TAB = {k: v for k, v in globals().items() if callable(v)}
