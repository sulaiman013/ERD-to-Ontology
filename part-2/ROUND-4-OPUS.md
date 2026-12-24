# A frontier model: Claude Opus 5.6

2026-12-24. Written before its first real answer.

- **Why:** people rarely run a chatbot on a frontier model, they use a cheap one such as DeepSeek Flash. "On par with a frontier model" can only be said if one was in the test. Sonnet 5.6 is strong, but not the top model.
- **Nothing else changes:** the same Power BI model, contexts, prompts, ten questions, three runs, retry and scorer, called through `run.py` like the other Claude models. Two rounds if the budget allows, otherwise one, and the post says which.
- **The rule:** reported whatever it says. "On par" means a gap of 3 answers or fewer of 60, the same line as before.
- **Guesses:** (1) with the measures Opus gets 58 to 60 of 60, so DeepSeek with the measures is on par. (2) With the model only Opus also leaves expenses out: no model can know a definition that nobody wrote down. So it stays under 45 of 60.
- **Budget:** 5 dollars at list price for all of Part 2, everything so far included.

## After four trial answers, before the rest

About 4 cents per answer at list price. The full test does not fit the budget, so Opus gets one round of two setups: `model` and `model_measures`, 60 answers, the four trial answers included. Those two answer the question: what does the expensive model do without the definitions, and what does it do with them?
