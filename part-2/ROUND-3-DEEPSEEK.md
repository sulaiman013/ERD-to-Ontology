# A third model: DeepSeek V4.1 Flash 1214

2026-12-24. Written before its first real answer. This is a cheap model that people really use.

- **Why:** both models so far come from one company, and the post names that as a limit.
- **Nothing else changes:** the same Power BI model, contexts, prompts, ten questions, retry and scorer. `openrouter.py` only takes the place of the call to Claude. Three runs per question and setup, twice: 2 x 120 answers.
- **The rule:** both rounds are reported, whatever they say. The figures of the post keep the two Claude models. If a finding does not hold for DeepSeek, the post says so.
- **Guesses:** (1) the big step repeats: with the model only it gets clearly fewer right than with the page or the measures. (2) With the model only it leaves the expenses out in most loss answers. (3) With the page it writes its own sums, with the measures almost never. (4) The page and the measures stay within 3 answers of each other per 30. This is the one I am least sure of.
- **Budget:** 0.20 dollars for both rounds.
