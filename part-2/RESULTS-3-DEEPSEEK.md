# DeepSeek V4.1 Flash 1214: the same test with a model from another company

2026-12-24. 240 answers in two rounds, rules in `ROUND-3-DEEPSEEK.md`. The frozen files and the scorer are unchanged. Every answer that was not right at the three higher setups was read by hand (14). No verdict was changed.

| Right, of 30 | Model only | Model + one page | Model + measures | Measures only |
|---|---|---|---|---|
| Round 1 | 17 | 25 | 29 | 28 |
| Round 2 | 16 | 26 | 29 | 29 |

## All three models, both rounds, right of 60

| | Model only | Model + one page | Model + measures | Measures only |
|---|---|---|---|---|
| Sonnet 5.6 | 39 | 60 | 60 | 60 |
| Haiku 5.5 | 32 | 54 | 59 | 54 |
| DeepSeek V4.1 Flash | 33 | 51 | 58 | 57 |

## What held

1. **The big step repeats.** Without a definition 33 of 60, with one 51 to 58.
2. **Expenses:** with the model only, all 17 loss answers left them out. At the other three setups 0 of 54.
3. **Own sums:** with the page 45 of 60, with the measures 2 of 60.
4. **No money was counted twice.** 0 of 240, and 0 of 1,260 over both parts.

## What did not hold: the draw

**For DeepSeek the measures beat the page, 58 to 51.** By 4 answers in round 1 and by 3 in round 2, 7 over both. So "a draw" is only true for the two Claude models together, and there it is Sonnet that makes it one: Haiku alone is 54 to 59.

What went wrong with the page (9 answers):
- **Loss ratio per policy, 4 of 6 wrong.** Three times it put every policy next to every agent: 180,000 rows instead of 3,000. Once its formula ignored the policy: a loss ratio of 74,678 percent for the policy that has 15.8. With the measures: 6 of 6 right.
- **Two Bobs added together, 5 of 6.** With the measures: 4 right, 1 asked "which Bob?", 1 added together.

**A reading, not a proof:** the measures help the models most that make mistakes when they write DAX themselves. Sonnet makes none here, so it gains nothing.

## The guesses

(1) right. (2) right. (3) right. (4) "within 3 answers per 30": wrong in round 1 (4), right in round 2 (3).

## Limits

Sixty answers per setup, ten questions, the same made-up dataset. DeepSeek ran through OpenRouter with its default settings.
