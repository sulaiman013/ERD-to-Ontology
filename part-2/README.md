# Part 2: a Power BI semantic model

**The question:** the same ten questions, now on a semantic model. What do named measures and descriptions add, and can a cheap AI keep up with an expensive one?

Right answers out of 30, one number for each round:

| | Model only | Model + one page | Model + measures | Measures only | Cost of 1,000 answers |
|---|---|---|---|---|---|
| Opus 5.6 | 25 | | 30 | | $12.99 |
| Sonnet 5.6 | 19, 20 | 30, 30 | 30, 30 | 30, 30 | $6.82 |
| Haiku 5.5 | 15, 17 | 27, 27 | 29, 30 | 28, 26 | $0.59 |
| DeepSeek V4.1 Flash | 17, 16 | 25, 26 | 29, 29 | 28, 29 | $0.25 |

## Files

- `model/Insurance.pbip`: the model, 8 tables of data and 23 measures, everything described. Open it in Power BI Desktop
- `context/`: the text that the AI reads at each level. `build_context.py` makes it from the model
- `run.py` asks, `engine.py` sends DAX to Power BI Desktop, `translate.py` turns a choice from the list into DAX, `score.py` scores
- `openrouter.py`: the same test with DeepSeek
- `messy/`: 44 lines typed the way people type ("losses", "LR 22", half a name), and `helper.py`, the small program that takes care of names and dates
- `chat/`: the chat window of the recordings
- `MODEL-NOTES.md`, `TEST-DESIGN.md`, `PREDICTIONS.md`, `RESULTS*.md`

## Run it

Set up Power BI as described in the [main README](../README.md), then:

```
python run.py --freeze
python run.py --models claude-haiku-5-5 --runs 3
python score.py
```

`test_pipeline.py` checks the whole chain without Power BI and without an AI model.

The post: https://sulaimanahmed.dev/blog/what-a-semantic-model-adds
