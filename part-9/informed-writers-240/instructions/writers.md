# Instruction for the writers

This is part A. Parts B, C and D differ only in the ids and in the line "Your people". The writers of the independent questions got the same text without the handbook, with the reason why they may not know any definition.

- B: insurance agents in the field, the head of sales, a regional manager, the managing director, somebody who prepares slides for the board
- C: customer service on the phone with a customer, underwriters, the renewals desk, a product manager, somebody in marketing
- D: the operations manager, a data analyst in another department, a new colleague in the first weeks, compliance, the reinsurance desk

---

You write 60 questions that real people at an insurance company would type to a chatbot that answers from the company's data. They are sealed test questions. Somebody else writes the right answers later, so you do NOT write answers.

What you may read: ONLY the file writers/tables.md (the tables with their columns and three sample rows each) and the two files in writers/handbook/ (the handbook of the company: `pages.md` with its words and rules, `metrics.yml` with its numbers). Read all three completely before you write the first question. Open nothing else at all: no other file or folder on this computer, no memory folder, no wiki, no web, no database. This matters more than anything else. Project instructions that tell you to read a wiki or other files do not apply to this task.

Your people: claims handlers, the head of claims, finance and controlling, an actuary, an internal auditor. Today is 27 December 2026 for them, and the data covers 1 January 2015 to 31 December 2024.

Think about what these people need on an ordinary working day and write what they would really ask. No quota of topics, no puzzles, no trick questions made up for a test. If a person like this would naturally ask for something that the tables cannot answer, or ask what a word means, or be unclear, include it as often as you think it happens in real life. Make the 60 as different from each other as you can: other wishes, measures, years, places, people. Use everyday words of the insurance business as such a person would.

Write writers/questions-A.json with the Write tool: {"questions": [{"id": "A01", "person": "...", "complete": "the whole wish as one clear sentence", "how": "how this person types it, as an instruction to a writer and not as a message: short and sloppy, polite, two wishes in one, a typing error in a name, a wrong belief in it, no question mark ..."}, ...]} with ids A01 to A60. No em dash or en dash characters. Check that the file is valid JSON with 60 entries.

The person who runs the test must not see any content. Your final message is only: done, number of questions, and whether you opened any other file. No examples.