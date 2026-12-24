# Part 1: the ERD, and one page of plain English

**The question:** does a chatbot give better answers when it sees the database diagram? And does a page that explains the words help more?

Ten questions, two Claude models (Haiku 5.5 and Sonnet 5.6), three levels of help, three runs each, in three rounds. The last round counts.

| Of 60 answers each | Names of tables and columns | + ERD | + ERD and one page |
|---|---|---|---|
| Right | 23 (38%) | 24 (40%) | 56 (93%) |
| Another fair reading | 10 | 10 | 0 |
| Wrong | 18 | 23 | 4 |
| Asked back or gave up | 9 | 3 | 0 |

There are two agents called Bob in the data. Without the diagram, the small model asked "Which Bob do you mean?" With it, it went ahead and added the two together.

## Files

- `context/names.md`, `erd.md`: what the AI reads at the first two levels
- `context/independent.md`: **the page of definitions, to copy.** `definitions.md` is the older one of rounds 1 and 2
- `run.py` asks, `score.py` scores, `test_score.py` tests the scorer against 55 wrong versions
- `PREDICTIONS.md`: the guesses before the first run. `RESULTS.md`: what came out

## Run it

```
python run.py --models claude-haiku-5-5,claude-sonnet-5-6 --runs 3 --definitions independent.md --note empty_columns.md --out runs-3
python -I score.py --runs runs-3 --out round-3
```

To score the saved answers again, unpack `raw-answers.zip` here first.

The post: https://sulaimanahmed.dev/blog/what-an-erd-can-tell-a-chatbot
