# The earlier test: 209 messages, an earlier version of the form agent

The first test of the form agent on unseen messages. This version could not calculate on its own yet when the coded layer had no number. With the economy model it had 79.4 percent good answers according to judge A, although it used the repaired definitions. The loop agent with the original definitions had 85.6. The difference can be chance (minus 6.2 points, range minus 13.4 to plus 0.5).

| File | What it holds |
|---|---|
| `questions.json` | 210 messages with their full keys, one of them left out with its reason. The fields are explained in [test-3-full-keys](../test-3-full-keys/README.md). `another wording of` names the known question that a message says in other words |
| `replies.csv` | 1,254 replies of DeepSeek V4.1 Flash, three tries with each agent, with verdicts, reasons, price and seconds. Judge A read the first try, judge B all three |
| `requests-of-the-loop-agent.zip` | every request of the loop agent with DeepSeek, and what came back |
| [RULES.md](RULES.md) | the rules, fixed before a question was written |

## To know

- **30 of the 209 messages (`kind` is `reworded`) are known questions of the bank of 100 in other words.** The other 179 are new.
- The writers had read the repaired definitions.
- The repaired pages and metrics are the same as in the later tests, only the program of the form agent was changed afterwards.
- Four other cheap models also answered some of these messages, among them Qwen4 35B, which is judge B. The paper does not use those replies, and they are not here.
- The test also held 30 known questions in their old words, to see the drop from known to new. They are left out here.
- Not here: the program of the form agent, its instruction and the forms it filled in. In the keys the readings stand in words instead.
- Other agents solved the messages without the key, 207 of 210 the same way. No person checked the questions, the keys or the verdicts.
