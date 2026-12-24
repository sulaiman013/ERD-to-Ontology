# The second run: the layer gets a calculator

2026-12-24, written before the second version answered anything.

**Why.** In the first run our layer left 127 of 338 answers without a use, and 96 of those were halves: right numbers, last sum missing. The obvious reply is "then let it calculate".

**What changes.** One thing. A request may carry a `then`: one SELECT on a table called `result`, which holds the rows that the layer has just returned. The AI may do its own sums, but only on numbers that the layer has already worked out. It never touches the data. Definitions, engine, refusals: the frozen files of the first run.

**What stays.** The same 26 sealed questions, the same models, the same number of runs, the same judge brief.

**What is not as clean as the first run, and must be said in the post.**
- I had seen the results when I ordered this. The builder had not: they know only that shares, comparing two periods and counting rows with a condition are missing, which their own notes already said.
- The questions were chosen before, so they are not new to me.

**The note.** The calculator adds a note when numbers in `result` do not add up. In this test nobody sees it: the AI sends its request once, as in all setups, and the person reads only the answer. Otherwise the layer would get a second look that the others do not get. Afterwards we count how often the note would have caught a real mistake.

**Judging.** The new answers are mixed with old ones from the three setups, so a judge does not know that something new is in there. The old ones get their second verdict this way, and that shows whether the judges of today are as strict as those of the first run.

## Guesses, before the run

| # | Guess | Wrong if |
|---|---|---|
| A | Fine answers go from 47 percent to at least 65 | under 65 |
| B | On hard questions the gap to Power BI shrinks from 69 points to under 20 | 20 or more |
| C | It misleads more often than the first version did (51 of 338): a sum is one more thing to get wrong | 51 or fewer |
| D | It still misleads less often than Power BI (92 of 338) | 92 or more |
| E | T6 and T10 still mislead everybody. A calculator does not know what nobody wrote down | one of them is fine more than 3 times of 13 |

---

# The third run: Power BI and own SQL get a repair too

Written on 2026-12-24 after the second run was judged and before this one answered anything.

**Why.** The second run turned the order around: 82 percent for our layer with the calculator, 71 for Power BI, 70 for own SQL. But I had improved one of the three and left the other two alone. That is not a fair race. And the biggest part of the lead is one habit of the layer: when a year is not in the data, it says so. Power BI returns a blank.

**What changes.** One thing, for both: when the result is empty, or has an empty column, the program sends it back to the AI once, with the first and the last value of every date and year in the data. The words at the end are those that the layer uses after a refusal: send another query, ask, or say that you cannot and why. The list of dates is read by a script from the model or the database, not written by hand.

**How it is run.** Only answers that came back empty can change: 31 in Power BI, 15 with own SQL. So only those 46 get their second look, starting from the very answer they gave in the first run. All the others stay as they are.

**What it cannot catch.** A zero is not empty. Own SQL counts to 0 where Power BI gives a blank.

| # | Guess | Wrong if |
|---|---|---|
| F | At least 20 of the 31 blanks in Power BI end well, so Power BI comes to 77 percent or more | fewer than 20 |
| G | Own SQL gains less than Power BI, because most of its empty questions come back as a zero | it gains as much or more |
| H | Our layer with the calculator stays ahead of both, but by less than 8 points over Power BI | behind, or 8 points or more |
