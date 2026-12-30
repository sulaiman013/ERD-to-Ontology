# Test 3: the rules

A shorter copy of the rules that were written down on 2026-12-29. Taken out: notes about money already spent, file names and fingerprints of programs that are not public, and results of earlier rounds. "Old bot" is the loop agent with the original definitions, "new bot" the form agent with the repaired ones.

The 300 messages come from two exams that compared these two. The third setup, the loop agent with the repaired definitions, was added afterwards. That is the test in the paper.

## First exam, 200 messages. Fixed before a question was written

- **Material:** 50 new combinations, 25 rare metrics, 15 look-alikes, 10 unclear ones, 15 whose number the layer does not have, 25 on meaning and limits, 12 conversations of 5 messages. New writers, typed by DeepSeek and GPT-6 Luna, solved blind by others, an arbiter decides disputes. Whoever builds the agents reads no question before both have answered. The new bot is frozen before the run.
- **Judges:** main judge: fresh agents of the model Claude Opus, each with a mixed packet under codes, without knowing which bot wrote what. Second judge: Qwen4, on all answers.
- **Decided before:** the new bot is better if it has more good answers than the old one with DeepSeek by the main judge, the range of chance stays above zero, and the second judge sees the same direction. If the range includes zero, it is a draw.
- **Added before the new bot saw a question:** 191 of 200 messages were solved as in the key, 9 were disputed. The arbiter added a second fair answer for 2 and left none out. All 17 numbers that the layer does not have were worked out by two agents with the same result.

## Second exam, 100 messages. Fixed before a question was written

- **Material:** the same mix at half size: 25 new combinations, 12 rare metrics, 8 look-alikes, 5 unclear, 8 whose number is missing, 12 on meaning and limits, 6 conversations of 5 messages. Written, typed, solved and decided as above.
- **Bots:** DeepSeek at maximum thinking, one run each. The same judges.
- Reported whatever comes out: good and misleading answers with the range of chance, by kind, both judges.
- Nothing is changed in the bot between the writing and the count.

## The test in the paper: what made the lead? Fixed before the third setup answered a question

**Question:** at the insurer the new bot was ahead. At the second company, where both had the same metrics and pages, it was a draw. So what made the lead at the insurer: the better definitions or the new agent?

- **Three setups, the same model (DeepSeek, maximum thinking, same host):**
  - **old:** the loop agent with the original metrics and pages (answers exist).
  - **third:** the loop agent, word for word, with the repaired metrics and pages. Put together from frozen parts by a program, nothing is tuned.
  - **new:** the form agent with the repaired metrics and pages (answers exist, from two versions with the same metrics and pages).
- **Questions:** the 300 of the two exams. They are known by now, but the third setup has no part that was changed after they were written.
- **One run each.** For old and new, run 1.
- **Main judge:** fresh agents judge all answers again, the three answers to a message in the same packet, mixed under codes. The old verdicts are not used, so that all three are measured by the same judge.
- **Second judge:** Qwen4, for the third setup. For old and new its verdicts of run 1 exist.

**Decided before:**

1. Step A, the definitions = third minus old. Step B, the agent = new minus third. Both with the range of chance by whole questions and conversations.
2. A step counts as proven if the main judge sees it with a range above zero and the second judge sees the same direction.
3. Only A proven: the definitions made the lead. Only B proven: the agent made it. Both: both, with their sizes. None: it cannot be separated, and the text says exactly that.
4. Misleading answers, price and speed are reported beside it, also when they say something else.

**Not in the rules:** the third setup did not finish one conversation within ten minutes and was stopped. It is left out for all three, so 295 messages count. The split of Table 5 was made after the results were known.
