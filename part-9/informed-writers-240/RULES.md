# The test with informed writers: rules, fixed on 2026-12-30 before a question was written

**Why:** the repair of the definitions brought 8 to 10 points on 295 messages and 1 to 2 on the 240 independent questions. We think this is because the writers of the 295 had read the repaired definitions. No test has changed only that. This one does.

**Question:** does the same repair look better when the writers of the questions have read the repaired definitions, and everything else stays as in `../independent-questions-240`?

**The one change:** the four new writers get the same instructions, word for word, the same groups of people and the same list of tables, and in addition the repaired handbook (the 41 repaired pages and the repaired `metrics.yml`), which they read before they write. The two half sentences that forbid this knowledge are taken out ("the test is only worth something if the writers know the tables and nothing about how the company defines its terms", "and do not worry how the company may define them"). They are not told that anything was repaired, what is new, or what the test is for.

**Everything else as in `../independent-questions-240`:** 4 x 60 questions, typed by GPT-6 Luna, four key makers with both handbooks under neutral names, four blind solvers with the tables alone, four arbiters, the sorting by what a key needs before any answer, the same loop agent, DeepSeek V4.1 Flash at maximum thinking, two runs, ten minutes.

**Setups:** two, nothing repaired and both repaired.

**Judges:** A = Opus 5.6, isolated. It reads the four replies to a question side by side. So that both sets are judged alike, it reads the same four replies to each of the 240 independent questions again in the same way, the two sets mixed, and does not learn which set a question belongs to. B = Qwen4 35B, each reply alone (its verdicts on the independent set stay). C = the program.

**Decided before:**

1. Main number: the gain (both repairs minus none, good answers) on the informed set minus the gain on the independent set. Range of chance from separate draws of whole questions in both sets.
2. **The explanation is supported** if the range of judge A for this difference excludes zero and judge B points the same way. If not, the paper says that the test did not support it, and takes the claim back.
3. The gain on the informed set alone is reported by the usual rule (range of A without zero, B the same way).
4. How many questions of each set need a repaired metric is reported, as sorted by the key makers before any answer.
5. The result goes into the paper, the ebook and the test method whatever it says.
6. I read no question before both setups have answered.
