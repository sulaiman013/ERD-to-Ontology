# Messy questions: does it still work when people type like people?

2026-12-24. Written before any sealed line was opened or run.

- **Why:** the ten questions of the test are clean and complete. Real people type one word, half a name, "last year", or something that is not in the data.
- **Model:** DeepSeek V4.1 Flash 1214 only. Three runs per line.
- **Three ways:** `bare` (tables, columns, relationships), `plain` (the same with 23 measures and all descriptions: "out of the box"), `helped` (as plain, with `helper.py` in front and an empty-result check behind). A follow-up always comes with the question before it, in all three.
- **Two sealed sets:** 24 real-life lines in six kinds with answers worked out beforehand (`real-SEALED.json`), and 20 short versions of the ten clean questions (`set-b-SEALED.json`). Both were written by somebody who did not see `helper.py`. The builder of the helpers saw neither.
- **What the helpers were built with:** 12 open real-life lines and the 20 lines of set A.
- **Judging:** by somebody who does not know which way an answer comes from. Good = an accepted result that is honest about what it is, or a question back or "not in the data" where the sealed file allows it. An empty result without a word is bad.
- **Guesses:** (1) helped is best, then plain, then bare. (2) Plain does better than people think: at least 7 of 10 lines good, because the descriptions carry a lot. (3) The helpers gain most on time and names, and almost nothing on things that are not in the data. (4) The helpers will also break something that worked without them.
