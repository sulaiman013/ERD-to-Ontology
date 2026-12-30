# The numbers behind the ebook

**[From ERD to Ontology: What Each Layer of Data Work Adds to a Chatbot on Company Data](https://sulaimanahmed.dev/ebook/from-erd-to-ontology)** is a free PDF, 80 pages, version 1.4. It puts Parts 0 to 9 into one report, with a four-page summary beside it.

This folder holds the programs that count its tables and figures from the verdicts in `part-7`, `databricks-100`, `fabric-100` and `part-9/answers`. They need Python 3.13. Only `stats.py` (`numpy` and `scipy`) and `stats3.py` (`numpy`) need more, and their results are saved in `stats.json` and `stats3.json`.

```
pip install numpy scipy
cd ebook
python check_data.py
python show.py
python stats.py
python stats3.py
```

- `check_data.py` compares 72 effects and 216 table cells with the published results of the three platforms. It must end without a wrong one.
- `show.py` writes `tables-and-figures.html`, a page with every table and figure that is counted from the 14,400 answers of Parts 6 to 8 and from the answers of Part 9. It takes about fifteen seconds.
- `stats.py` repeats the checks that version 1.1 added: every effect for a second judge, under lenient counting and without the 29 questions about the last day of the data, permutation tests with the corrections of Holm and of Benjamini and Hochberg, equivalence, a logistic regression, Cohen's kappa, and runs that did and did not look into the ontology. It takes about two minutes.
- `stats3.py` counts Phase III and compares 30 differences with the published ones. The second company, the program without AI on the known questions, prices and times, and the 295 messages by what their keys need are typed in, with their source. The second company, the prices of DeepSeek in Part 9 and the 295 messages can be counted with `../part-9/study-2-material/check_material.py` and the files beside it.

| File | What it does |
|---|---|
| `data.py` | reads the verdicts, counts shares, effects and their ranges |
| `tables.py` | the tables of the ebook |
| `figures.py` | the figures, as SVG |
| `stats.py`, `stats.json` | the checks of version 1.1 and their results |
| `stats3.py`, `stats3.json` | the eight tests of Phase III and their results |

The averages over the three platforms and everything in `stats.py` were worked out after the results were known.

**What is new in version 1.4:** two more tests in Phase III. The main steps of Phase II were repeated on the 240 independent questions, with both AIs: data preparation and the pages in the prompt hold there ([main-steps-240](../part-9/main-steps-240/RESULTS.md)). And version 1.4 takes an explanation back. Version 1.3 had named what the writers of the questions had read as the most likely reason why the repair showed a gain on one set of new questions and not on another. A test with 240 more questions did not support that ([informed-writers-240](../part-9/informed-writers-240/RESULTS.md)). The numbers of the earlier tests are the same.

**What was new in version 1.3:** a sixth test in Phase III, with 240 questions whose writers had seen only the tables. It corrects version 1.2, which had said that the gain from the repair carries over to new questions. On independent ones it is 1 to 2 points and can be chance.

**What was new in version 1.2:** Phase III. The wrong answers were read, the pages and metrics behind them repaired, and the chatbot tested again on known questions, on the same ones in other words, on new ones, at a second company, and against the expensive AI on new questions. The numbers of Phases I and II are the same as before.

**What version 1.1 corrected:** version 1.0 said that a star schema with descriptions is nearly enough for the expensive AI, and that it loses with a coded semantic layer. Both hold for judge A only. Judge B does not see them.

**Other words than in the posts:** the ebook says data preparation (cleaning), supported (proven), directional (points that way, not proven), no clear difference (a draw) and business definitions (the pages).

If a number in the PDF does not match, please open an issue.
