# The earlier test: the rules, fixed on 2026-12-29 before a question was written

A shorter copy. Taken out: notes about money, and file names and fingerprints of programs that are not public. "Old bot" is the loop agent with the original definitions, "new bot" an earlier version of the form agent with the repaired ones.

**Question:** does a cheap AI give people better answers with the new bot than with the old one, on questions nobody has seen?

- **Old bot:** the best setup of the series (own layer, all pages in the prompt): the AI writes its own requests in up to 8 steps and writes the answer itself. In a conversation it gets the whole chat.
- **New bot:** the whole chat goes along, the AI fills in the form, a program calculates and writes numbers and notes.
- **Material, 240 messages:** 30 old questions said in other words, 40 new combinations of known parts, 25 on metrics that no example uses, 15 that need a number the layer does not have, 20 on meaning and limits, 20 unclear ones or look-alikes, 12 conversations of 5 messages (60), and 30 of the old 100 as they were, to see the drop from known to new.
- **Who writes:** five AI agents make wish, key and must-say. DeepSeek and GPT-6 Luna type the messages. Other agents solve them blind, an arbiter decides disputes. Whoever builds the bots reads no question before both have answered. The new bot is frozen before.
- **Runs:** DeepSeek and Luna three times with the new bot. The old bot: DeepSeek three times, Luna once. Qwen4, Inkling and Hy4.1 once with each bot.
- **Judges:** every answer gets one of four verdicts: good, fair (right but incomplete), useless, misleading. **Main judge:** fresh agents of the model Claude Opus, each with a mixed packet under codes, without knowing which bot wrote what. **Second judge:** Qwen4, on all answers. No person checks the verdicts.

**Decided before:**

1. The main number is the share of good answers of DeepSeek, new bot against old bot, on the 210 new messages, by the main judge. A gain counts as shown if the range of chance (drawn by whole questions and conversations) stays above zero and the second judge sees the same direction.
2. Next to it always: the share of misleading answers. A bot that is good more often but misleads more often has not won.
3. The idea has failed if the new bot is not better than the old one on average over the five models (second judge).
4. The drop from known to new is reported as it is.

**Fixed before any answer was read:** the main judge reads run 1 of DeepSeek with both bots, in six mixed packets. Both answers to a question lie in the same packet under different codes. The second judge reads every answer of every model and run. Both bots get the same models, hosts and thinking levels.

**Not in the rules:** one message was only the word "yes" with nothing before it. The arbiter left it out, so 209 count.
