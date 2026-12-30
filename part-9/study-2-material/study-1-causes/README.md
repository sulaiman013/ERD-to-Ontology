# Why 272 answers of Study 1 were not good

`causes-of-272-failed-answers.csv` has one row for each answer. They are the answers of the economy model (DeepSeek V4.1 Flash) in setup S9, the coded layer with the 40 pages in the prompt, that judge A did not call good: 272 of 900, over three platforms with three tries each.

| Column | Meaning |
|---|---|
| `question`, `platform`, `try` | which answer it is. The steps behind it are in the raw answers of `part-7`, `databricks-100` and `fabric-100` |
| `asked`, `said before`, `answer` | the message, what was said before it, and the reply |
| `verdict` | the verdict of judge A in Study 1 |
| `cause` | the group the paper counts |
| `what would have prevented it` | the same in a few more words |
| `first thing that went wrong`, `kind of mistake` | the note of the reader, and the notes put into groups |
| `missing sentence`, `the sentence`, `did it stand in the pages` | the sentence that was missing or unclear, where there was one, and whether the original 40 pages had it. 40 such sentences were written down |
| `reader uncertain` | yes if the reader gave medium or low confidence |

| Cause | Answers |
|---|---|
| a fact in the definitions that was missing, unclear or wrong | 108 |
| a note that a program can write, such as the day for which a number holds | 81 |
| the verdict seemed too strict | 28 |
| a program could have caught an error in the text | 20 |
| the question was misread | 17 |
| a metric was missing | 9 |
| the model asked back without need | 9 |

**How sure:** one AI agent read each answer with its log and noted the first thing that went wrong. There was no second reader and no person checked it. In 107 rows the reader was uncertain, mostly between a fact, a note and a verdict that was too strict. What would have prevented a mistake is a judgement and was not tested answer by answer.
