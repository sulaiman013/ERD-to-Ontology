"""Every table and every figure of the ebook that is counted from the answers, on one page:   python show.py"""
from pathlib import Path
import data as d, figures as F, tables as T
HERE = Path(__file__).resolve().parent
FIGS = [('main', 'Good answers for twelve setups'), ('forest', 'Effect of each piece'), ('end', 'The 29 questions that need the last day of the data, against the other 71'), ('verdicts', "What the economy model's answers consist of"),
        ('cost', 'Cost of an answer against quality'), ('headroom', 'Stability of the economy model')]
TABS = [('main', (), 'Good answers in percent, and after the plus sign those that are right but incomplete'), ('sentence', (), 'Without and with the one sentence'), ('precision', (), 'Recall, precision and F, adapted from SimpleQA'), ('limits', (), 'The 27 questions whose right reply is a refusal, a warning or a question back'),
        ('kinds', (), 'Good answers by kind of question'), ('cost', (), 'Cost, steps, input tokens and time'), ('effects', ('D',), 'All effects, economy model'), ('effects', ('O',), 'All effects, frontier model'), ('askb', (), 'Judge A / judge B'), ('seen', (), 'Known / unseen questions')]
css = '''body{font:14px/1.5 "Plus Jakarta Sans",system-ui,sans-serif;color:#1c2a1a;background:#fdfefb;max-width:820px;margin:32px auto;padding:0 20px}h2{font-size:16px;margin:40px 0 10px}table{border-collapse:collapse;font-size:12px;width:100%}td,th{padding:4px 7px;border-bottom:1px solid #dfe6d8;text-align:left;vertical-align:top}
.c{text-align:center}.g{border-bottom:1px solid #7d8a77}.k{display:inline-block;width:8px;height:8px;border-radius:50%;border:1px solid #2f8f2a}.k.e{background:#2f8f2a}.k.d{background:linear-gradient(90deg,#2f8f2a 50%,transparent 50%)}.k.n{border-color:#7d8a77}'''
body = ''.join(f'<h2>{t}</h2>{F.FIG[k]()}' for k, t in FIGS) + ''.join(f'<h2>{t}</h2>{T.TAB[k](*a)}' for k, a, t in TABS)
(HERE / 'tables-and-figures.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>From ERD to Ontology: tables and figures</title><style>{css}</style><h1>From ERD to Ontology: tables and figures</h1><p>S1 to S12 are the twelve setups, S, D and F the platforms Snowflake, Databricks and Fabric. A filled mark means established, a half one directional, an empty one a draw.</p>{body}</html>', encoding='utf-8')
print('written: tables-and-figures.html,', sum(len(r) for r in d.ROWS.values()), 'answers counted')
