# Part 3: a semantic layer of my own

**The question:** what do you gain, and what do you lose, if you write the layer yourself: definitions in a file, and a small engine that turns a request into SQL or says no?

26 new questions, three AI models, 338 answers per line:

| | Fine | Misleading | Useless |
|---|---|---|---|
| The AI writes its own SQL | 235 (70%) | 96 | 7 |
| + check for empty results | 244 (72%) | 88 | 6 |
| Power BI | 240 (71%) | 92 | 6 |
| + check for empty results | 266 (79%) | 65 | 7 |
| Own layer | 160 (47%) | 51 | 127 |
| + calculator | 276 (82%) | 55 | 7 |

The layer knew every definition and could not divide two numbers. Power BI could divide, and nobody told the AI when a result was empty. Each side needed one small repair.

## Files

- `layer/metrics.yml`: what each number means, how it may be split, and why not
- `layer/engine.py`: checks a request, writes the SQL, or refuses with a reason
- `layer2/calculator.py`: one SELECT over the rows that came back
- `second/blank.py`: **the check for empty results.** Part 4 found that its rule is too strict: send a result back when no rows came, or when the value that was asked for is blank, not because of any blank column
- `evidence/part-0-bugs.sql`: how 15.8 percent becomes 9.9 when rows multiply
- `run.py` asks, `packets.py` shuffles the answers for the judges, `tally.py` counts
- `speed.py`: ten requests on one laptop. It says nothing about Power BI in production

## Run it

```
cd layer
python engine.py "{\"metrics\": [\"loss_ratio\"], \"group_by\": [\"year\"]}"
python engine.py --sql "{\"metrics\": [\"loss_ratio\"], \"group_by\": [\"year\"]}"
```

The whole test needs Power BI, a key for OpenRouter and the `claude` command line: `python run.py --check` tells you what is missing. `questions/SEALED.json` holds the 26 questions with the accepted answers. The builder of the layer never saw them.

`layer/test_layer.py` compares every number with Power BI, so it needs the model of Part 2 open in Power BI Desktop, and no other one.

The post: https://sulaimanahmed.dev/blog/build-your-own-semantic-layer
