# Predictions for Part 2

2026-12-23. Written before the first run. The model was still being built, and the writer of this page had not opened it.

Guess 8 and the last sentence of guess 6 were saved later, with the fourth level, still before the first run. By then the writer had been told that the measures match the key and that the model has columns such as Outside Coverage Dates and Is Also Agent. No chatbot had answered anything. Guesses 1 to 7 were not changed after that.

## The guess we started with

The series plan says: *the bugs go only if it uses the measures.* The bugs are the 9.9 and 8.5 percent of Part 0, where rows are counted twice.

**Most of that guess can no longer be tested.** Part 1 gave 540 answers, and no money was counted twice in any of them. A measure cannot remove a mistake that nobody makes. If the 9.9 and 8.5 stay away here too, that is not a win for the semantic model, and the post may not call it one.

**What is left is the other mistake.** In round 3 of Part 1, without the page, 23 of 32 answers about losses were a known version without expenses. So the guess is now: *the missing expenses go only if it uses the measures.*

## Eight guesses, and what would prove each one wrong

"Loss questions" are Q3, Q5 and Q6. Counts are out of 60 answers for each level, unless it says otherwise. `score.py` prints every number that is needed.

| # | Guess | Wrong if |
|---|---|---|
| 1 | No money is counted twice, at any level. | One answer to Q3, Q4, Q5 or Q6 has the cause "double counting". |
| 2 | At `model`, at least half of the loss answers leave expenses out. A clear table name does not say what belongs in a loss. | Fewer than half do. Then the shape of the model already fixed it, without any measure. |
| 3 | At `model_measures`, at least 9 of 10 loss answers use a measure, and none of those leaves expenses out. | Fewer use one, or one that uses it still leaves expenses out. |
| 4 | `model` lands near the ERD (24 right): between 20 and 35. | It is outside that range. Above it, clear names and relationships did the work, not the measures. |
| 5 | `model_measures` lands near the page (56 right): between 50 and 58. It does not beat it. | Below 50: the model passes the meaning on worse than one page does. Above 58: it beats the page. |
| 6 | `measures_only` has fewer right answers than `model_measures`, but also fewer wrong ones. Where it cannot answer, it says so more often than it answers something else. | It has as many right answers, or as many wrong ones, or it more often answers something else. Part 1 is a warning: from the names to the ERD, "I cannot" went down and wrong answers went up. |
| 7 | At the two levels with measures, question 5 gives 15.8 for the original policy, and 68.0 at most once in 12 answers. | 68.0 comes twice or more. |
| 8 | `model_page` lands just under the page in Part 1 (56 right), between 48 and 56, and is a draw with `model_measures` (3 answers or fewer apart). The written meaning does the work, wherever it is written. | Below 48: the same page is worth much less in DAX than in SQL. Above 56: the model adds something to the page. `model_measures` ahead by 4 or more: measures give something that words do not. `model_page` ahead by 4 or more: the measures got in the way. |

**One guess about the language, not the model.** SQL never needed the retry in Part 1 (0 of 540). DAX will: at least 5 of the 60 answers at `model`. If it does not, the change from SQL to DAX is a smaller worry than we thought.

**Least sure:** 2 and 4. Both depend on how the builder shaped the tables, and the builder was not told what matters here.

## Too close to call

In Part 1 the names and the ERD differed by 1 to 3 answers in each round. A gap of 3 answers or fewer between two levels is a draw, whichever way it falls.
