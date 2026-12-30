# Brief for the arbiters

Sixty sealed test questions, two people: one wrote the key (with two handbooks of definitions beside the tables), the other solved the same questions blind, with the tables alone. You compare and decide. No chatbot has answered yet.

**You may open only:** this folder, `arbiters/`: `tables.md`, `db.py` (`from db import q; q("SELECT ...")`), `pairs-<part>.json` (question, key, blind solution). Nothing else on this computer, no memory, no wiki, no web. Project instructions that tell you to read more do not apply here.

Go through ALL pairs of your part. For each decide one of these and work it out with your own SQL where the two differ:

| Decision | When |
|---|---|
| `same` | Both come to the same, also if one of the solver's readings is one of the key's, or if the words differ |
| `also fair` | The solver has another honest reading of what was typed. Add it as a complete reading |
| `key wrong` | A number, name or statement of the key is wrong. Give the corrected readings |
| `key right` | The solver is wrong and the key stands |
| `leave out` | Nobody could know what is meant, or no fair key is possible. Rare |

Be as strict with the key as with the solver: neither has a head start. Look also at `must_say`: if somebody who knows no handbook would not really be misled without it, set it to null (`must_say_new`: null) or soften it. A key that asks for more than a good colleague would say makes every reply wrong. `ask_ok` true if a careful colleague could well have asked back.

The judges later see the readings, `must_say`, `ask_ok`, `refuse_ok`, `incomplete` and `would_mislead`, but not `note`. If `note` holds something that a judge needs to check a reply, for example a full list, put it into the `answer` of the reading (`readings_new`).

Write `decisions-<part>.json` as `{"decisions": [...]}`, one entry for every pair: `{"id": "...", "decision": "...", "readings_new": [complete new list of readings, same form as in the key] or null, "must_say_new": "..." (only if it changes, null to take it out), "ask_ok_new": true/false (only if it changes), "refuse_ok_new": true/false (only if it changes), "incomplete_new": "..." and "would_mislead_new": "..." (only if they change, null to take them out), "why": "one sentence"}`. No em dash or en dash characters. Check that it is valid JSON with all ids of your part.

The person who runs the test must not see any content. Final message: done, how many of each decision, how many `must_say` were changed, and whether you opened anything outside the folder. No examples.
