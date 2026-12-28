# The numbers behind the ebook

**[From ERD to Ontology: What Each Layer of Data Work Adds to a Chatbot on Company Data](https://sulaimanahmed.dev/ebook/from-erd-to-ontology)** is a free PDF, 51 pages. It puts Parts 0 to 8 into one report.

This folder holds the programs that count its tables and figures from the verdicts in `part-7`, `databricks-100` and `fabric-100`. They need Python 3.13 and nothing else.

```
cd ebook
python check_data.py
python show.py
```

- `check_data.py` compares 72 effects and 216 table cells with the published results of the three platforms. It must end without a wrong one.
- `show.py` writes `tables-and-figures.html`, a page with every table and figure that is counted from the 14,400 answers. It takes about ten seconds.

| File | What it does |
|---|---|
| `data.py` | reads the verdicts, counts shares, effects and their ranges |
| `tables.py` | the tables of the ebook |
| `figures.py` | the figures, as SVG |

Two things are new in the ebook and stand in no post: the averages over the three platforms, and precision and recall. Both were worked out after the results were known.

If a number in the PDF does not match, please open an issue.
