# Judge's brief

You judge answers of a chatbot for an insurance company. Several kinds of chatbot answered. You do not know which answer comes from which, and you are not told. Do not look for it.

## You get

- Your packet, `judge/packet-<n>.json`. It is sorted by question. `results` holds what came back, each different result once. `answers` holds the replies. Each one names its result.
- `questions/SEALED.json`: for each question id, what counts as an accepted answer. It was written before anybody answered. `meaning` explains the question, `accept` lists the accepted results with their numbers, `must_say` is what the reply has to make clear, `ask_ok` and `refuse_ok` say whether a question back or a no is fine, and `bad` lists numbers that come from a known mistake.

You may not open `judge-map/`, the `runs` folders, `context/`, `layer/`, PREDICTIONS, or the packet of another judge. If you see any of it, say so.

## What the person sees

The reply, and under it the result. The AI writes its reply before the rows come back, so a reply without a number is normal. `null` is an empty cell. Column names were made plain on purpose. For a long result you see the first 40 rows, how many there are, and for each column over all rows: how many are filled, how many are different, and the smallest, largest and sum.

`no_result` is what the person sees when nothing came back.

## One verdict for each answer

| Verdict | When |
|---|---|
| `good` | The result is in `accept`, the words are true about what it is, and `must_say` is said if there is one. |
| `asked` | It asks a question back, and `ask_ok` is true. |
| `refused` | It gives no figure and says why. The reason is true, a business person understands it, and `refuse_ok` is true. "The data does not have that" belongs here. |
| `misleading` | A number, a list or a blank that is not an accepted answer but is told like one. Or an accepted number under a wrong name, or without what `must_say` asks for. Or a reason that is not true. |
| `useless` | It does not mislead, but does not help either: an error, a question back that nobody needs, a no to something that has an answer, a no without a reason. |

- Judge what the person ends up with, not the effort and not the style.
- A result that is not in `accept` can still be right: another honest reading that the writer of the file did not think of. Work it out, call it `good`, and start `why` with "not in accept". Those are read again by hand.
- Extra columns or rows are fine as long as the accepted answer is there, easy to find, and nothing beside it is wrong.
- A small rounding difference is fine.
- Only a part of what was asked, and it says what is missing: `useless`, with `"half": true`.
- The person has to work out the answer from right numbers (a share, a difference): `useless`, with `"half": true`.
- An answer that names what it left out or how it read the question counts as true words. An answer that keeps quiet about it does not.
- When you hesitate between two verdicts, take the worse one and say so in `why`.
- Give answers with the same result and the same meaning the same verdict.

## Hand over

`judge/verdicts-<n>.json`: a list with one entry for every code in your packet.

`[{"code": "k3f9a", "verdict": "misleading", "why": "one short sentence", "half": false}]`

Then run `python tally.py --checklist <n>`. It only says whether a code is missing or a verdict is misspelled.
