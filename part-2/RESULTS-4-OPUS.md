# Claude Opus 5.6: does the cheap model reach the expensive one?

2026-12-24. 60 answers, one round, two setups (`ROUND-4-OPUS.md`). through the claude command line, not through OpenRouter. Scorer and frozen files unchanged. All five answers that were not right were read by hand. No verdict was changed.

| Right, of 30 | Model only | Model + measures | Cost per answer with the measures |
|---|---|---|---|
| Opus 5.6 (one round) | 25 | **30** | $0.0130 |
| Sonnet 5.6 (rounds 1 and 2) | 19, 20 | 30, 30 | $0.0068 |
| Haiku 5.5 (rounds 1 and 2) | 15, 17 | 29, 30 | $0.00059 |
| **DeepSeek V4.1 Flash (rounds 1 and 2)** | 17, 16 | **29, 29** | **$0.00025** |

Claude at list price, DeepSeek as charged by OpenRouter.

## Findings

1. **With the measures the cheap model is on par with the expensive one:** 29 of 30 twice, against 30 of 30. That is inside our line for a draw. Opus costs about 52 times as much per answer.
2. **With the measures, DeepSeek got more right than Opus without them:** 29 against 25. Read this with finding 3.
3. **Opus is different without a definition. It did not leave the expenses out.** The other three did in all 52 loss answers that gave a number. Opus counted all four amounts, or showed the loss with and without expenses and said which is which. All five of its wrong answers are of that kind: several rows where one number was asked for. The scorer counts that as wrong, by the same rule as for the others, but a reader would not be misled.
4. **So the expensive model notices that a word is unclear, and the cheap one does not. The measure takes that problem away from both.** This is a reading, from 30 answers.
5. Own sums: 23 of 30 without the measures, 0 of 30 with them. No money counted twice.

## The guesses

(1) Opus 58 to 60 of 60 with the measures, so DeepSeek on par: right, on half the answers (30 of 30). (2) Opus also leaves expenses out and stays under 45 of 60: **wrong.** It kept them in, and 25 of 30 is above that line.

## Limits

One round, two of the four setups, ten questions that are too easy to rank the top. "On par" is about these questions, not about the models in general.

Cost: $0.92 at list price. All of Part 2 so far: about $3.
