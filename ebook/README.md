# The numbers behind the ebook

**[From ERD to Ontology: What Each Layer of Data Work Adds to a Chatbot on Company Data](https://sulaimanahmed.dev/ebook/from-erd-to-ontology)** is a free PDF, 57 pages, version 1.1. It puts Parts 0 to 8 into one report, with a four-page summary beside it.

This folder holds the programs that count its tables and figures from the verdicts in `part-7`, `databricks-100` and `fabric-100`. They need Python 3.13. Only `stats.py` also needs `numpy` and `scipy`, and its results are saved in `stats.json`.

```
cd ebook
python check_data.py
python show.py
python stats.py
```

- `check_data.py` compares 72 effects and 216 table cells with the published results of the three platforms. It must end without a wrong one.
- `show.py` writes `tables-and-figures.html`, a page with every table and figure that is counted from the 14,400 answers. It takes about ten seconds.
- `stats.py` repeats the checks that version 1.1 added: every effect for a second judge, under lenient counting and without the 29 questions about the last day of the data, permutation tests with the corrections of Holm and of Benjamini and Hochberg, equivalence, a logistic regression, Cohen's kappa, and runs that did and did not look into the ontology.

| File | What it does |
|---|---|
| `data.py` | reads the verdicts, counts shares, effects and their ranges |
| `tables.py` | the tables of the ebook |
| `figures.py` | the figures, as SVG |
| `stats.py`, `stats.json` | the checks of version 1.1 and their results |

The averages over the three platforms and everything in `stats.py` were worked out after the results were known.

**What version 1.1 corrects:** version 1.0 said that a star schema with descriptions is nearly enough for the expensive AI, and that it loses with a coded semantic layer. Both hold for judge A only. Judge B does not see them.

**Other words than in the posts:** the ebook says data preparation (cleaning), supported (proven), directional (points that way, not proven), no clear difference (a draw) and business definitions (the pages).

If a number in the PDF does not match, please open an issue.
