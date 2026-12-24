# Part 4: an ontology

**The question:** the same knowledge as a page of text, as a Power BI model and as an ontology. Does the form matter?

I had bet in public that the ontology would win. 28 new questions, three AI models, 252 answers per line:

| | Fine | Misleading |
|---|---|---|
| Two pages of text, the AI writes its own SQL | 189 (75%) | 45 |
| Power BI model | 185 (73%) | 37 |
| Ontology | 180 (71%) | 36 |
| The bare graph + the two pages of text | 168 (67%) | 43 |
| The bare graph, without the meaning | 90 (36%) | 110 |

The first three are a draw. What made the difference was that the sentences were written down at all.

## Files

- `context/extra.md`: the second page of meaning. The first one is in `part-1/context/independent.md`
- `ontology/insurance.ttl`: **the ontology.** `plain.ttl` is the bare version, `rules.ttl` the three rules that a claim must keep, `by_hand.sparql` what OWL could not say
- `ontology/build.py` makes the graph, `engine.py` asks it
- `model/Insurance Part 4.pbip`: the same knowledge as a Power BI model
- `evidence/birth-date.py`: a small test in which a reasoner merges two people who were born 15 years apart
- `extra-run/`: the test that takes the ontology away and keeps its sentences
- `runner.py` asks, `packets.py` shuffles the answers for the judges, `tally.py` counts, `final.md` and `final.csv` hold every verdict

## Run it

```
cd ontology
python build.py both
python test_ontology.py
```

```
python runner.py --check
python runner.py --freeze
python runner.py --models haiku --round 1 --runs 2
```

`questions/SEALED.json` holds the 28 questions with the accepted answers.

The post: https://sulaimanahmed.dev/blog/what-an-ontology-adds
