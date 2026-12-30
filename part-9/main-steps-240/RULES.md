# The steps of Study 1 on the independent questions: rules, fixed on 2026-12-30 before an answer was made

**Why:** the two main results of Study 1 (preparing the tables, definitions in the prompt) rest on the 100 questions of our own bank. The paper shows itself how much a gain can shrink when the writers are independent. And the frontier model was never asked the independent questions.

**Questions:** the 240 of `../independent-questions-240`, frozen there. Nobody who answers or judges sees anything new. The keys stay as they are.

**Setups, all with the original definitions and the loop agent of Study 1:**

| Setup | Name in the paper | Economy model | Frontier model |
|---|---|---|---|
| raw data | S1 | two runs | one run |
| prepared tables | S2 | two runs | |
| star schema with descriptions | S4 | two runs | |
| coded layer, no definitions | S5 | two runs | |
| coded layer, definitions in the prompt | S9 | already there, two runs | one run |

- DeepSeek V4.1 Flash at maximum thinking, as in all of Study 2, and Opus 5.6 at medium effort, as everywhere, only through the Claude plan.
- Everything runs on the local copy of the data in DuckDB. In the instruction for own SQL the word "Snowflake" becomes "DuckDB", as every platform had its own name there. Nothing else is changed.
- No answer after ten minutes counts as no help. If the money does not reach, the raw data gets one run instead of two. Nothing is tuned.

**Judges:** A = Opus 5.6, isolated, all replies to a question side by side under codes, with the two runs of S9 and of S9 with both repairs from `../independent-questions-240` among them. B = Qwen4 35B, each reply alone (its verdicts on the two old setups stay). C = the program, where a key has one to eight numbers.

**Decided before:**

1. Two main numbers for the economy model: **preparing the tables** (S2 minus S1) and **definitions in the prompt** (S9 minus S5). Each is supported if the range of judge A excludes zero and judge B points the same way.
2. Reported beside them by the same rule: S4 minus S2, S5 minus S4, S9 minus S1.
3. For the models: frontier minus economy in S9, frontier in S9 minus frontier on raw data, and economy in S9 minus frontier on raw data. One model counts as ahead only if program C agrees too.
4. The questions whose right reply depends on the day on which the data ends are sorted out by a separate AI before any new answer. The two main numbers are also given without them.
5. The numbers of Study 1 stand beside these only as a comparison in words: other thinking, other database, other questions.
6. The result goes into the paper, the ebook and the test method whatever it says. If a main result of Study 1 does not hold here, the abstract says so.
