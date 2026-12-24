# Part 1 pilot: what an ERD can tell a chatbot

2026-12-23. Ten questions, three levels of help, two models (Claude Haiku 5.5 and Sonnet 5.6), three runs each, two rounds: 360 answers. List price $2.31, taken from a Claude plan.

| Of 60 answers each | Names only | ERD | ERD + one page of definitions |
|---|---|---|---|
| Round 1, right | 19 (32%) | 21 (35%) | 55 (92%) |
| **Round 2, right** | **21 (35%)** | **24 (40%)** | **50 (83%)** |
| Round 2, right or another fair reading | 33 | 35 | 50 |
| Round 2, wrong | 18 | 22 | 10 |
| Round 2, asked back or gave up | 9 | 3 | 0 |

Round 2 is the fairer one: every level was also told which columns are empty (`ROUND-2.md`). Quote round 2, and mention round 1.

## The three guesses

1. **The ERD stops double counting: not shown.** No answer at any level counted the same money twice, so there was nothing to stop. The 9.9 and 8.5 percent bugs of Part 0 did not appear.
2. **The ERD cannot choose a definition: held, in a different way.** All 22 loss ratios given without the page (both rounds) left expenses out. None used the agreed definition. But they did not disagree about the premium, as we had guessed.
3. **The page helps more than the ERD: held.** Round 2: 3 more right answers from the ERD, 26 more from the page.

## What else it shows

- **What the ERD does fix is the path.** "Which agents sold policies with a tornado claim": 0 of 12 right with names, 6 of 12 with the ERD, 12 of 12 with the page.
- **With the ERD, the chatbots asked or gave up less and were wrong more**, in both rounds (8 to 3 and 25 to 31, then 9 to 3 and 18 to 22).
- **The ERD does not explain codes.** With the ERD, three times a chatbot asked which role code means the agent.
- **The models differ in honesty, not only in score.** Sonnet said that expenses were left out in every such answer. Haiku never did.
- **The page is not magic.** Haiku still used the wrong date for the coverage question in 5 of 6 runs, although the page says which date counts.

## Do not claim more than this

- Ten questions, one synthetic dataset, one company's models. The gap between names and ERD (3 of 60) is too small to call.
- The page and the answer key have the same author. Someone else should write the page for the real test.
- Question 8 can only be right with the page. Without it, round 2 is 21, 24 and 45 of 54.
- Scoring is strict about extra rows.
