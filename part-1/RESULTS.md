# Part 1: what an ERD can tell a chatbot

2026-12-23. Ten business questions, three levels of help, two Claude models (Haiku 5.5 and Sonnet 5.6), three runs each. **Quote round 3.** Rounds 1 and 2 are in `RESULTS-rounds-1-and-2.md`.

| Round 3, of 60 answers each | Names only | ERD | ERD + one page of definitions |
|---|---|---|---|
| **Right** | **23 (38%)** | **24 (40%)** | **56 (93%)** |
| Another fair reading | 10 | 10 | 0 |
| Wrong | 18 | 23 | 4 |
| Asked back or gave up | 9 | 3 | 0 |
| Haiku, right of 30 | 10 | 10 | 26 |
| Sonnet, right of 30 | 13 | 14 | 30 |

Right answers in the earlier rounds: 32, 35, 92 percent (round 1) and 35, 40, 83 percent (round 2).

**Why round 3 is the one to quote:** the page was written by a writer who saw only the decisions (`DECISIONS.md`), not the questions, the data or the key. Every level was told which columns are empty.

## Findings, over all three rounds (540 answers)

1. **An ERD shows the path.** "Which agents sold policies with a tornado claim": 1 of 18 right with names, 7 of 18 with the ERD, 18 of 18 with the page.
2. **It does not say what the words mean.** 31 of 32 loss ratios given without the page left expenses out. The agreed definition includes them.
3. **With the ERD, the chatbots asked or gave up less, and were wrong more.** The same in all three rounds. In round 3: 9 to 3, and 18 to 23.
4. **Sonnet told the reader it had left expenses out, every time. Haiku never did.**
5. **No money was counted twice, at any level.** The 9.9 and 8.5 percent bugs of Part 0 never appeared. Our first guess was that the ERD would prevent them. There was nothing to prevent.

## Limits to state in the post

- Ten questions, one synthetic dataset, two models from one company. Say "two Claude models", not "chatbots".
- Names against ERD is too close to call (1 to 3 answers of 60 in each round).
- The definitions were chosen to match the answer key, so the page is an open book on purpose. The point is that somebody had to write it.
- Question 8 cannot be right without the page. Without it: 23, 24 and 52 of 54.
- An AI wrote the page and the scorer. They have not been checked line by line by hand.

Cost at list price: $3.43 for all rounds.
