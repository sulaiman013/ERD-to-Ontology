# Notes: the calculator on top of the layer

1. **What it adds.** A request can have one more part, `then`: one SELECT on a table called `result`, which holds the rows the layer returned. So shares, changes between years and counting rows no longer need a metric of their own.
2. **How.** `calculator.py` asks the frozen `../layer/` first and runs `then` afterwards, in an empty database in memory. That database has no files, no network and locked settings. The SELECT gets 5 seconds, 200 MB and at most 10,000 rows.
3. **What did not change.** Without `then` the answer is the same as before. What the layer refuses stays refused, and `then` is not looked at.
4. **Things that do not add up.** The answer carries a `note`. It adds up the rows, asks the layer for the real total and names every metric where the two differ, with the right number. `adds_up` in the file is not used for this, because it is too strict: policies by state do add up, policies by year do not.
5. **A cut list.** The note also says when `result` holds only some of the rows, because of a limit or a filter on a metric.
6. **Risk: the note is advice, not a refusal.** It looks at the rows, not at the SELECT. So it can also appear when nothing was added up, or when a part of the rows adds up correctly.
7. **Risk: meaning ends at `result`.** The SELECT can name a column `loss_ratio` that is none, group people by first name again, or use a typed number, such as a premium from another answer. Nothing checks that. `sql`, `layer_rows` and `then` come back with every answer, so a person can.
8. **Risk: rows that are not there.** With a filter on claim details, groups without such a claim are missing, so an average leaves them out. Only the page for the AI warns about it.
9. **Still missing.** Two separate requests in one calculation, "or" between fields, and comparing two dimensions before adding up.
10. **Checks, 2026-12-24.** `test_layer2.py`: all good. The note costs one or two more requests to the layer, and only when there is a `then`.
