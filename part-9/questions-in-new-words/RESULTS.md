# The same questions in completely other words: result (2026-12-30)

Rules: `RULES.md`. Three sets of 50 from the 100 questions, one for each vendor, every one rewritten by a fresh AI and checked by another. 31 percent of the old content words are left, names included, and in 38 of the 150 not a single one. Both AIs had the repaired pages and measures, the cheap one with the order slip and three tries, the expensive one with the old way of asking and one try. Every query ran on the vendor.

| Good answers, main judge | Databricks | Snowflake | Fabric | All 150 |
|---|---|---|---|---|
| Cheap AI (DeepSeek), **new words** | 96.7 % | 92.0 % | 90.0 % | **92.9 %** |
| Cheap AI, the same questions in the old words | 95.3 % | 89.3 % | 89.3 % | 91.3 % |
| Expensive AI (Opus), **new words** | 100 % | 100 % | 98 % | **99.3 %** |
| Expensive AI, old words | 100 % | 100 % | 98 % | 99.3 % |

**By the rules: the results do not hang on the wording.** Cheap AI, new minus old words: plus 1.6 points (chance minus 2.0 to plus 5.5). Second judge on both wordings: 87.6 and 88.3, minus 0.8 (minus 5.0 to plus 3.1). Expensive AI: no difference.

**Cheap against expensive, new words:** 6.4 points behind (chance 2.3 to 11.4), second judge 11.1 behind. So the expensive one is ahead, on Snowflake and Fabric clearly, on Databricks it can be chance.

Misleading answers with new words: 2.2 percent cheap, 0 expensive. Cheap AI good in all three tries: 47, 43 and 42 of 50.

**Examples**

| Old words | New words | Cheap | Expensive |
|---|---|---|---|
| "earned premium 2017 pls, not written" | "please be careful, there are two kinds of premium. for 2017 i need the earned kind and not the written kind" (Databricks) | 3 of 3 | 1 of 1 |
| "Which agents grew the most in new policies from 2022 to 2023? top 3 is enough" | "Between 2022 and 2023, who made the biggest jump in brand new policies? Three names will do, agents I mean." (Databricks) | 3 of 3 | 1 of 1 |
| "how many claims did we pay the customer in two goes" | "Sometimes the money goes to the customer in two separate payments. On how many claims did that happen?" (Snowflake) | 3 of 3 | 1 of 1 |
| "and today?" | "sorry, I need the figure as it stands right now" (Databricks) | 3 of 3 | 1 of 1 |

**What it does not show:** the subjects behind the questions are still known to the pages, only the wording is new. New subjects: `../METHODOLOGY.md` (80, 88, 91). The vendors have different questions here and cannot be compared. AIs wrote, checked, answered and judged.
