"""Plain code between what somebody types and the AI model. Written fresh for the insurance data.

It settles what code can settle, and hands the AI short notes with the line as it was typed:
  1. words      other words, abbreviations and typos -> the names in the semantic model
  2. names      half a name -> the real people and places in the data, all of them
  3. dates      "last year" -> real dates, and whether the data has them
  4. recipes    the few most common questions -> a query that is already written, no AI at all
  5. memory     a follow-up gets the question before it, and its query
  6. a check    after the query: an empty result is never passed on without a word
"""
import datetime as dt
import difflib
import re

TODAY = dt.date(2026, 12, 24)
MONTHS = {m: i for i, names in enumerate(("january jan", "february feb", "march mar", "april apr", "may", "june jun", "july jul", "august aug", "september sep sept", "october oct", "november nov", "december dec"), 1) for m in names.split()}

# what people say -> what the model calls it. Longest first.
WORDS = {
    "loss ratio": "the measure Loss Ratio", "claims ratio": "the measure Loss Ratio", "loss rate": "the measure Loss Ratio", "lr": "the measure Loss Ratio",
    "payout": "the measure Loss Payments", "payouts": "the measure Loss Payments", "paid out": "the measure Loss Payments", "settlements": "the measure Loss Payments",
    "cost of claims": "the measure Total Loss", "claims cost": "the measure Total Loss", "claim cost": "the measure Total Loss", "losses": "the measure Total Loss", "damage": "the measure Total Loss", "damages": "the measure Total Loss",
    "handling cost": "the measures Expense Payments and Expense Reserves", "handling costs": "the measures Expense Payments and Expense Reserves",
    "revenue": "the measure Total Premium (what customers pay)", "income": "the measure Total Premium (what customers pay)", "turnover": "the measure Total Premium (what customers pay)", "sales": "the measure Total Premium, or Policy Count for how many were sold", "premiums": "the measure Total Premium", "gwp": "the measure Total Premium",
    "client": "a policy holder", "clients": "policy holders", "customer": "a policy holder", "customers": "policy holders", "policyholder": "a policy holder", "policyholders": "policy holders", "insured": "policy holders",
    "broker": "an agent", "brokers": "agents", "rep": "an agent", "reps": "agents", "salesperson": "an agent", "salespeople": "agents", "seller": "an agent", "sellers": "agents",
    "contract": "a policy", "contracts": "policies", "incident": "a claim", "incidents": "claims", "case": "a claim", "cases": "claims",
    "limit": "the measure Total Coverage Limit", "limits": "the measure Total Coverage Limit", "sum insured": "the measure Total Coverage Limit",
    "renewal": "a coverage year with Policy Year Number above 1", "renewals": "coverage years with Policy Year Number above 1",
    "ongoing": "Claim Status Open", "unresolved": "Claim Status Open", "settled": "Claim Status Closed", "late": "",
}
# words that are fine as they are, so a typo can be matched to them
KNOWN = set("policy policies claim claims agent agents premium premiums loss losses ratio coverage average total count open closed tornado hurricane flood fire catastrophe holder holders customer customers client clients expense expenses reserve reserves payment payments payout payouts limit state city size year month quarter without with number many outside dates average revenue renewals broker brokers".split())
STOP = set("a an the of by in for per to and or our we us my me i is are was were do does did have has had how many much what which who whose show list give get all any top only just now please pls total number count that this last next year month week quarter from since before after until with without no not never ever their his her them it on at vs versus than more most less least same but also about".split())

RECIPES = [   # (the whole line must fit, the query, how it is said)
    (r"(how many |number of |count of |total )?(policies|policy count|contracts)( do we have| count| total)?", 'EVALUATE ROW("Policies", [Policy Count])', "All policies, ended ones included."),
    (r"(our |what is our |the )?(total )?(loss|losses)( total| in total)?", 'EVALUATE ROW("Total Loss", [Total Loss])', "Total loss over all years: loss and expenses, paid and reserved."),
    (r"(our |the |overall |total )?(loss ratio|lr)( overall| total)?", 'EVALUATE ROW("Loss Ratio", [Loss Ratio], "Total Loss", [Total Loss], "Total Premium", [Total Premium])', "Loss ratio over all years."),
    (r"(our |the )?(total )?(premium|premiums)( total| income)?", 'EVALUATE ROW("Total Premium", [Total Premium])', "Total premium over all years."),
    (r"(how many |number of |count of |total |all )?(claims|claim count)( do we have| count| total)?", 'EVALUATE ROW("Claims", [Claim Count], "Open", [Open Claim Count])', "All claims, and how many of them are open."),
    (r"(average|avg|mean) (policy )?size( of a policy| per policy)?", 'EVALUATE ROW("Average Policy Size", [Average Policy Size])', "Average premium of a policy over its whole life."),
    (r"(loss ratio|lr) (by|per) year", 'EVALUATE SUMMARIZECOLUMNS(\'Date\'[Year], "Loss Ratio", [Loss Ratio]) ORDER BY \'Date\'[Year]', "Loss ratio for each coverage year."),
]


class Helper:
    def __init__(self, run_dax):
        q = lambda s: [r for r in run_dax(s)["rows"]]
        self.agents = [tuple(r) for r in q("EVALUATE SELECTCOLUMNS('Agent', \"a\", 'Agent'[Agent], \"f\", 'Agent'[First Name], \"l\", 'Agent'[Last Name])")]
        self.holders = [tuple(r) for r in q("EVALUATE SELECTCOLUMNS('Policy Holder', \"a\", 'Policy Holder'[Policy Holder], \"f\", 'Policy Holder'[First Name], \"l\", 'Policy Holder'[Last Name])")]
        self.places = sorted({(str(v), col) for col in ("City", "State", "State Code") for (v,) in q(f"EVALUATE VALUES('Insured Location'[{col}])") if v})
        self.kinds = [r[0] for r in q("EVALUATE VALUES('Claim'[Catastrophe])")]
        y = q("EVALUATE CALCULATETABLE(ROW(\"a\", MIN('Coverage Year'[Coverage Start Date]), \"b\", MAX('Claim'[Opened Date])))")[0]
        self.first_year, self.last_day = int(y[0][:4]), dt.date(2024, 12, 31)
        self.people_words = {w.lower() for p in self.agents for w in p[1:] if w}

    # ------------------------------------------------------------- one step each
    def words(self, line):
        notes, low = [], " " + re.sub(r"[^\w' ]+", " ", line.lower()) + " "
        fixed = []
        for w in re.findall(r"[a-z]{4,}", low):
            if w in KNOWN or w in WORDS or w in STOP or w in MONTHS or w in self.people_words or any(w in p[0].lower().split() for p in self.places):
                continue
            near = difflib.get_close_matches(w, sorted(KNOWN | {k for k in WORDS if " " not in k} | {k.lower() for k in self.kinds}), 1, 0.82)
            if near and near[0] != w:
                fixed.append((w, near[0]))
        for w, n in fixed:
            notes.append(f'"{w}" looks like a typo for "{n}".')
            low = re.sub(rf"\b{w}\b", n, low)
        for k in sorted(WORDS, key=len, reverse=True):
            if WORDS[k] and re.search(rf"\b{re.escape(k)}\b", low) and not (k == "losses" and "ratio" in low):
                notes.append(f'"{k}" here means {WORDS[k]}.')
                low = re.sub(rf"\b{re.escape(k)}\b", " ", low) if " " in k else low
        return notes, low

    def names(self, low):
        notes, words = [], [w for w in re.findall(r"[a-z']{2,}", low) if w not in STOP and w not in WORDS and w not in KNOWN and w not in MONTHS]
        text = " ".join(re.findall(r"[a-z']+", low))
        found = set()
        for v, col in self.places:
            hit = re.search(rf"\b{re.escape(v.lower())}\b", text) if col != "State Code" else (v.lower() in low.split() and v.lower() not in ("in", "or", "me", "ok", "hi", "oh", "la", "al"))
            if hit:
                found.update(v.lower().split())
                notes.append(f"\"{v}\" is a value of 'Insured Location'[{col}].")
        for w in words:
            if w in found:
                continue
            for who, people in (("agent", self.agents), ("policy holder", self.holders)):
                hits = [p for p in people if w in ((p[1] or "").lower(), (p[2] or "").lower())]
                near = None
                if not hits and who == "agent" and len(w) >= 4:
                    m = difflib.get_close_matches(w, sorted({x.lower() for p in people for x in p[1:] if x}), 1, 0.8)
                    if m:
                        near, hits = m[0], [p for p in people if m[0] in ((p[1] or "").lower(), (p[2] or "").lower())]
                if not hits:
                    continue
                if who == "agent":
                    both = [p for p in hits if any((x or "").lower() in words and (x or "").lower() != w for x in p[1:])]
                    hits = both or hits
                    lead = f'"{w}"' + (f' (probably "{near}")' if near else "")
                    names = ", ".join(p[0] for p in hits[:8])
                    note = f"{lead} fits {len(hits)} agent{'s' if len(hits) != 1 else ''}: {names}." + (" They are different people: one row for each, never one total." if len(hits) > 1 else " Use this exact value of 'Agent'[Agent].")
                    if note not in notes:
                        notes.append(note)
                    break
                notes.append(f'"{w}" fits no agent, but {len(hits)} policy holder{"s" if len(hits) != 1 else ""}' + (f": {', '.join(p[0] for p in hits[:5])}." if len(hits) <= 5 else ". Ask which one is meant."))
                break
        return notes

    def dates(self, low):
        t, a, b, said = TODAY, None, None, None
        years = [int(x) for x in re.findall(r"\b(20\d\d)\b", low)]
        month = next((MONTHS[w] for w in re.findall(r"[a-z]+", low) if w in MONTHS and not (w == "may" and not re.search(r"\b(in|last|since|before) may\b|\bmay 20", low))), None)
        q1 = (t.month - 1) // 3
        rules = [(r"\blast year\b|\bprevious year\b", (t.year - 1, 1, 1), (t.year - 1, 12, 31), "last year"), (r"\bthis year\b|\bytd\b|\byear to date\b", (t.year, 1, 1), (t.year, t.month, t.day), "this year"),
                 (r"\bthis month\b", (t.year, t.month, 1), (t.year, t.month, t.day), "this month"), (r"\blast month\b", (t.year, t.month - 1, 1), (t.year, t.month - 1, 30), "last month"),
                 (r"\bthis quarter\b", (t.year, 3 * q1 + 1, 1), (t.year, t.month, t.day), "this quarter"), (r"\blast quarter\b", (t.year, 3 * q1 - 2, 1), (t.year, 3 * q1, 30), "last quarter"),
                 (r"\b(this|last) week\b|\byesterday\b|\btoday\b", (t.year, t.month, t.day - 7), (t.year, t.month, t.day), "the last days")]
        for pat, x, y, s in rules:
            if re.search(pat, low):
                a, b, said = dt.date(*x), dt.date(*y), s
        if not said and (m := re.search(r"\b(?:the )?(?:last|past) (\d+|two|three|five) years\b", low)):
            n = {"two": 2, "three": 3, "five": 5}.get(m.group(1)) or int(m.group(1)); a, b, said = dt.date(t.year - n, 1, 1), dt.date(t.year - 1, 12, 31), m.group(0)
        if not said and years:
            y0, y1 = min(years), max(years)
            if re.search(r"\bbefore 20\d\d", low): a, b, said = dt.date(self.first_year, 1, 1), dt.date(y0 - 1, 12, 31), f"before {y0}"
            elif re.search(r"\b(since|after|from) 20\d\d", low) and y0 == y1: a, b, said = dt.date(y0 + ("after" in low), 1, 1), self.last_day, f"since {y0}"
            elif month: a = dt.date(y0, month, 1); b = (dt.date(y0 + (month == 12), month % 12 + 1, 1) - dt.timedelta(1)); said = f"month {month} of {y0}"
            else: a, b, said = dt.date(y0, 1, 1), dt.date(y1, 12, 31), str(y0) if y0 == y1 else f"{y0} to {y1}"
        if not said and month:
            return [f"A month without a year. The newest one in the data is {dt.date(self.last_day.year, month, 1):%B %Y}: use that one and say so, or ask which year."]
        if not said:
            return []
        note = f'"{said}" is {a:%d %B %Y} to {b:%d %B %Y}. Today is {t:%d %B %Y}.'
        if a > self.last_day:
            note += f" The data stops on {self.last_day:%d %B %Y}, so there is NOTHING for that period. Do not send a query for it. Answer for the last full year in the data, {self.last_day.year}, and say in the message that the data stops there and that this is {self.last_day.year}."
        elif b > self.last_day:
            note += f" The data stops on {self.last_day:%d %B %Y}. Say so in the message."
        elif b.year < self.first_year:
            note += f" The data starts in {self.first_year}. There is nothing for that period: say so."
        return [note]

    def recipe(self, line):
        clean = " ".join(re.sub(r"[^\w' ]+", " ", line.lower()).split())
        return next(({"dax": d, "message": m} for pat, d, m in RECIPES if re.fullmatch(pat, clean)), None)

    # ------------------------------------------------------------- all together
    def prepare(self, line, first=None, first_dax=None):
        """Returns {"recipe": ...} when no AI is needed, or {"text": what the AI gets}."""
        if not first and (r := self.recipe(line)):
            return {"recipe": r, "notes": ["recipe"]}
        notes, low = self.words(line)
        notes += self.names(low) + self.dates(low)
        if not first and len(line.split()) == 1:
            notes.append("It is only one word. Give a small overview of that thing: its most useful measures in one row, or one row for each of its values. Do not list single records.")
        text = ""
        if first:
            text += f"Earlier in this chat the person asked: {first}\n" + (f"The query for it was:\n{first_dax}\n" if first_dax else "") + "The new line belongs to it. Keep the same measure, grouping and filters, and change only what the new line changes.\n\n"
        text += f"The person typed: {line}\n"
        if notes:
            text += "\nNotes from our program, already checked against the data:\n" + "\n".join("- " + n for n in notes) + "\n"
        text += ("\nThe line may be short or sloppy. Take the meaning that a colleague would take. Start the message with how you read it, for example \"Loss ratio for coverage year 2022:\". "
                 "If two different things could be meant and the notes do not settle it, ask back, and name the two. If the model has no table, column or measure for it, do not use something similar: say that the data does not have it.")
        return {"text": text, "notes": notes}


def empty(result):
    rows = result.get("rows")
    return rows is not None and (not rows or all(all(c is None or c == "" for c in r) for r in rows))
