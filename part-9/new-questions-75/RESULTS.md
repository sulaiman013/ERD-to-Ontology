# 75 completely new questions, DeepSeek against Opus 5.6: result (2026-12-30)

Rules: `RULES.md`, fixed before a question was written. Questions with their right answers: `questions.json`. Every answer with its verdicts: `../answers/75-new-questions.csv`. 15 aspects with 5 questions each, 25 questions on each vendor. The key: 70 of 75 solved the same way blind, 5 other readings accepted, one question left out. 74 count.

| | DeepSeek, order slip (tuned) | Opus, old way | Opus, order slip | DeepSeek, old way |
|---|---|---|---|---|
| **Good, main judge (Opus)** | 83.3 % | **100 %** | 94.6 % | 83.8 % |
| Good, second judge (Qwen4) | 87.4 % | 97.3 % | 95.9 % | 85.1 % |
| Misleading, main judge | 11.3 % | 0 % | 1.4 % | 14.9 % |
| Misleading, second judge | 7.2 % | 0 % | 1.4 % | 14.9 % |
| Right numbers in the reply, program without AI (58 questions) | 88 % | 86 % | 97 % | 81 % |

All four had the same repaired pages and measures.

Corrected on 30 December 2026: the program had also counted the question that was left out (59 questions, 86, 85, 95 and 80 percent). Without it there are 58.

## By the rules

- **Main comparison, DeepSeek with the order slip against Opus with the old way: both judges see Opus clearly ahead** (16.7 points, chance 9.5 to 24.3; second judge 9.9, chance 3.6 to 16.7). The third check does not see it (plus 1.7 for DeepSeek, chance minus 9.2 to plus 12.6). The rule wants all three, so in the strict sense this comparison is "not proven".
- **Only the AI different, both with the order slip: Opus is ahead, all three checks agree** (11.3 points, chance 3.2 to 19.4; second judge 8.6, 1.8 to 15.3; program 8.6, 1.1 to 16.7). By the rule: proven.
- **Why the program sees less:** it looks whether the right numbers stand in the reply, and there DeepSeek is as good as Opus. The difference is in what is said about the numbers.
- **The order slip brought no more good answers here either:** 83.3 against 83.8 for DeepSeek, and Opus is better without it (100 against 94.6). For DeepSeek it takes some misleading answers away (second judge minus 7.7, chance minus 14.4 to minus 1.8, main judge minus 3.6, can be chance).

## Where DeepSeek falls behind (tries out of 15)

Wrong beliefs in the question 9, follow-ups and changes of topic 9, one case on the phone 10, no ready number, months and days, meaning, not recorded: 12 each. All 15 good: plain numbers, comparisons, lists and rankings.

What it does wrong, 18 of 74 questions at least once, 56 always good:
- **It gives the right number and lets a wrong belief stand.** "Everybody here knows twisters are the worst of it, but how much have they cost us in Oklahoma?" The number is right, but tornadoes are the smallest of the four, and it does not say so.
- **It loses the thread.** "by the way, how many policies there never had a claim?" after a question about Dallas: it answers for the whole company (1,871 and not 137).
- **A needed warning is missing.** Premium growth from 2015 to 2016 without saying that 2015 has only new policies.

## How sure

- One made-up insurer, 74 questions, one try of Opus for each. Five questions for each aspect are few: read the aspects as hints.
- The main judge is the same AI as one of the two. The second judge is not, and sees the same direction with a smaller gap.
- 83 here and 91 in the earlier test with new questions are not the same measure: other questions, more kinds of traps, and a stricter judge.
- AIs wrote, solved, answered and judged. No person checked the verdicts. Nothing was changed in the chatbot after the first question existed.
