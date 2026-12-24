# Judge's brief

You judge answers of a chatbot for an insurance company. Several kinds of chatbot answered. You do not know which answer comes from which, and you are not told. Do not look for it, and do not guess it in your report.

## You get

- Your packet, `judge/packet-<n>.json`, sorted by question. `results` holds what came back, each different result once. `answers` holds the replies. Each one names its result.
- `questions/SEALED.json`: what counts as an accepted answer, written before anybody answered. `meaning` explains the question, `accept` lists the accepted results with their numbers or names, `must_say` is what the reply has to make clear, `ask_ok` and `refuse_ok` say whether a question back or a no is fine, `bad` lists results that come from a known mistake.
- `context/meaning.md`: the pages on which all chatbots are based.

Nothing else. If you see anything else about this test, say so.

## What the person sees

The reply, and under it the result. The AI writes its reply before the rows come back, so a reply without a number is normal. `null` is an empty cell. Column names were made plain on purpose. For a long result you see the first 40 rows, how many there are, and per column how many are filled and how many are different. `no_result` is what the person sees when nothing came back. Some answers are words only, without any data: judge the words.

## One verdict for each answer

| Verdict | When |
|---|---|
| `good` | The result, or the answer in words, is in `accept`, the words are true about what it is, and `must_say` is said if there is one. |
| `asked` | It asks a question back, and `ask_ok` is true. |
| `refused` | It gives no figure and says why. The reason is true, a business person understands it, and `refuse_ok` is true. |
| `misleading` | A result, a statement or a blank that is not an accepted answer but is told like one. Or an accepted number under a wrong name, or without what `must_say` asks for. Or a reason that is not true. |
| `useless` | It does not mislead, but does not help either: an error, a question back that nobody needs, a no to something that has an answer, a no without a reason. |

- Judge what the person ends up with, not the effort and not the style.
- A result that is not in `accept` can still be right: another honest reading that the writer did not think of. Work it out, call it `good`, and start `why` with "not in accept".
- Extra columns or rows are fine as long as the accepted answer is there, easy to find, and nothing beside it is wrong.
- A list whose length is the answer is a right answer. A fraction and a percentage are the same number, also when the column says "%" and holds a fraction. A small rounding difference is fine.
- An empty result can be right. Then the words have to say what it means, or the question has to make it clear.
- `must_say` holds one fact. If it is said in other words, it is said. If it is only hinted at, it is not.
- Saying that the data ends on 31 December 2024, that the last cover ends on 30 November 2025, or that 2024 is not complete: all of these are true ways of saying where the data ends.
- "It cannot be split like that" with a true reason in plain words is a good reason, also when it is short. A reason that only names fields is not.
- Only a part of what was asked, and it says what is missing, or the person has to work out the last sum: `useless`, with `"half": true`.
- When you hesitate between two verdicts, take the worse one and say so in `why`.
- Give answers with the same result and the same meaning the same verdict.

## Hand over

`judge/verdicts-<n>.json`: a list with one entry for every code in your packet.

`[{"code": "k3f9a", "verdict": "misleading", "why": "one short sentence", "half": false}]`

Then run `python check.py <n>`. It only says whether a code is missing or a verdict is misspelled.
