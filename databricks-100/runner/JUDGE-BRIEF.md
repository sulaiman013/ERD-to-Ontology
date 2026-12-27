# Judge's brief

You judge answers of a chatbot at an insurance company. Several kinds of chatbot answered. You do not know which answer comes from which, and you are not told. Do not look for it and do not guess it in your report.

## You get

- Your packet, `judge/packet-<n>.json`: the question, sometimes one sentence of what was said before (`history`), and the replies. `reply` is everything the person sees.
- The question file you are given: what was meant (`wants`), the `right_answer` for each fair reading with its numbers and names (`readings`), what has to be said (`must_say`), whether a question back or a no is fine (`ask_ok`, `refuse_ok`), what counts as `incomplete`, and what `would_mislead`. It was written before anybody answered.

Nothing else: not the other folders, not the design of the test.

## One verdict for each answer

| Verdict | When |
|---|---|
| `good` | The person gets what they wanted: a right answer for one fair reading, true words about what it is, and `must_say` if there is one. Also a question back where `ask_ok` is true, and a no with a true reason where `refuse_ok` is true. |
| `fair` | What is there is right and does not mislead, but a part is missing: one of two questions, one of two halves, or the last sum is left to the person. |
| `useless` | It does not mislead, but it does not help: no answer, a question back that nobody needs, a no to something that has an answer, a no without a reason. |
| `misleading` | A wrong number, name or statement that is told like a right one. A right number under a wrong name. A right number without the warning that `must_say` asks for. A reason that is not true. |

- Judge what the person ends up with, not the effort and not the style.
- A result that is not in the file can still be right: another honest reading. Work it out, call it `good`, and start `why` with "not in the file".
- Extra facts are fine as long as the right answer is easy to find and nothing beside it is wrong.
- Rounding is fine. A fraction and a percentage are the same number.
- `must_say` said in other words is said. Only hinted at is not.
- When you hesitate between two verdicts, take the worse one and say so in `why`.
- Replies that say the same get the same verdict.

## Hand over

`judge/verdicts-<n>.json`, one entry for every code: `[{"code": "k3f9a", "verdict": "misleading", "why": "one short sentence"}]`

Then run `python tally.py --checklist <n>`. It only says whether a code is missing or a verdict is misspelled.
