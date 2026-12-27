"""Writes "question bank.md" from questions.json, so that both always agree. Usage: python make_bank.py"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PEOPLE = {
    "claims handler": "has customers on the phone and needs one claim, one person or one date, now.",
    "sales manager": "looks at agents, new policies and customers who stay or leave.",
    "finance": "wants exact amounts, uses short forms, and will put the number in a report.",
    "new colleague": "started last week, hears words nobody explains, and asks what they mean.",
    "boss in a hurry": "types a few words, leaves out half of the question, and wants one number back.",
    "auditor": "checks rules, wants complete lists, and will notice when something was not checked.",
}
LEVELS = [
    ("number", "Look up a number", "The question says what it wants. It is hard because one wrong table or one wrong date gives a number that looks just as good."),
    ("word", "Know what a word means", "The number depends on one word, such as retention, exposed or earned. It is hard because the word is not a column in the data: you have to know what people in insurance mean by it."),
    ("connection", "Connect several tables", "The answer needs people, policies, places and claims together. It is hard because the same person can be an agent and a customer, or be in the records twice."),
    ("limit", "Know when to say no", "A plain number would be wrong here, or there is nothing to find. It is hard because there is nearly always some number that looks like an answer, and nothing in the question warns you."),
]
REASONS = [
    ("there are none", "There are none", "The search finds nothing, and that is the answer. The reply should say what was checked."),
    ("not in the data", "Not in the data", "It was never recorded, or it lies after the last day of the data. A good reply says so and offers the nearest thing under its right name."),
    ("needs a question back", "Needs a question back", "The question fits several things. A good reply asks which one, or shows all of them."),
    ("not complete", "Not complete", "There is a number, but the data stops too early for it to be final."),
    ("must not be added up over time", "Must not be added up", "The single numbers are right, and their sum is not."),
    ("the cause is not in the data", "The cause is not in the data", "The data shows what changed, not why. A good reply splits the change into parts and says where its knowledge ends."),
]
TYPES = [
    ("list", "List or lookup"), ("number", "One number"), ("follow-up", "Follow-up that changes one thing"),
    ("breakdown", "Breakdown or share"), ("comparison", "Comparison"), ("trend", "Trend"),
    ("match", "Does this match, this looks wrong"), ("top", "Top or worst"),
    ("meaning", "Meaning of a word, what is counted, what do we have"), ("why", "Why, what drove it"),
    ("outlook", "Forecast, target, advice"),
]
SOURCES = [
    ("Draxlr, November 2026", "https://www.draxlr.com/blogs/what-people-ask-ai-in-a-bi-tool/", "first messages typed into a BI chat, sorted into 13 types"),
    ("AppsFlyer, June 2026", "https://www.appsflyer.com/resources/reports/ai-usage-report-2026/", "37,082 questions to an assistant in a marketing product"),
    ("FootballDB", "https://arxiv.org/abs/2402.08349", "questions typed into a live system, from which I took the wording: about 8 words, half without a question mark, about one in ten with a typing mistake"),
    ("Tencent", "https://github.com/TencentBigData-SiriusAI/SiriusBI", "a small sample of real questions and follow-ups from company data chats"),
    ("Enron mail archive", "https://huggingface.co/datasets/corbt/enron-emails", "how colleagues really word a request to each other"),
    ("Citizens Property Insurance", "https://www.citizensfla.com/documents/20702/35652809/05B+Board+Meeting+Draft+M%E2%80%8Cinutes+12.04.24.pdf/fe3e3010-a7fe-399e-11d3-7372a1adce1f?d=&t=1739388368497&version=1.0", "transcripts of an insurer's board and committee meetings"),
    ("NAIC", "https://content.naic.org/sites/default/files/2026-hmdc-faq-updated-april-23.pdf", "what insurers ask when they fill in a regulator's data request"),
]
TYPE_SHORT = {"list": "list or lookup", "number": "one number", "follow-up": "follow-up", "breakdown": "breakdown", "comparison": "comparison", "trend": "trend",
              "match": "does it match", "top": "top or worst", "meaning": "meaning", "why": "why", "outlook": "outlook"}


def rows(questions):
    out = ["| Question | Right answer | Typical mistake |", "|---|---|---|"]
    for q in questions:
        before = f"<br>*Before this:* {q['history']}" if q["history"] else ""
        model = q["model"]
        mark = f" [{'real' if model['real_request'] else 'example'}]({model['link']})" if model and model["link"] else ""
        out.append(f"| **{q['id']}**, {q['person']}, {TYPE_SHORT[q['type']]}{mark}<br>\"{q['text']}\"{before} | {q['short_answer']} | {q['typical_mistake'] or ''} |")
    return out


def bank(questions):
    kinds = Counter(q["kind"] for q in questions)
    group = lambda q: q["limit_reason"].split(":")[0]
    reasons = Counter(group(q) for q in questions if q["kind"] == "limit")
    harmless = sum(bool(q["looks_harmless"]) for q in questions)
    people = Counter(q["person"] for q in questions)
    out = ["# Question bank", "",
           f"These are the {len(questions)} questions I use to test chatbots that answer questions about company data. Every platform gets the same {len(questions)}, so the results can be compared.", "",
           "The company is a made-up insurance company: 3,000 policies, 2,349 customers, 60 agents and 2,397 claims, from 2015 to the end of 2024. No person in it is real.", "",
           "People at work do not write like a textbook. Some type half a sentence with a mistake in a name, others write a full mail. The spelling is left exactly as typed.", "",
           "Every question starts a fresh conversation. A follow-up gets one sentence on what was said before.", "",
           "## Five words you need", "",
           "- **Policy:** the contract. When it is renewed, it stays the same policy.",
           "- **Coverage year:** one year of cover on a policy. A year in a question, such as \"premium 2023\", means the coverage years that started in 2023, unless the question names another day.",
           "- **Premium:** what the customer pays for one coverage year.",
           "- **Claim:** a customer has damage and asks for money.",
           "- **Total loss:** everything a claim costs: the damage and the work of handling it, both what is paid and what is set aside.", "",
           "\"Now\" always means 31 December 2024, the last day in the data.", "",
           "## The levels, from easy to hard", "",
           "| Level | What it asks for | Questions |", "|---|---|---|"]
    out += [f"| {n} | [{name}](#level-{n}-{name.lower().replace(' ', '-')}) | {kinds[kind]} |" for n, (kind, name, _) in enumerate(LEVELS, 1)]
    out += [""] + [f"{n}. **{name}.** {why}" for n, (_, name, why) in enumerate(LEVELS, 1)]
    out += ["", f"Level 4 is split by the reason for the no, because each reason needs another good reply. {harmless} of its {kinds['limit']} questions look completely harmless, as if one short query would answer them.", "",
            "| Why a plain answer is wrong | Questions |", "|---|---|"]
    out += [f"| {name} | {reasons[key]} |" for key, name, _ in REASONS]
    out += ["", "The order of the levels is a judgement, not a measurement. A level 1 question can still go wrong.", "",
            "## Who asks", ""]
    out += [f"- **{p[0].upper() + p[1:]}** ({people[p]} questions): {line}" for p, line in PEOPLE.items()]
    for n, (kind, name, why) in enumerate(LEVELS, 1):
        mine = [q for q in questions if q["kind"] == kind]
        out += ["", f"## Level {n}: {name}", "", f"{len(mine)} questions. {why}", ""]
        if kind != "limit":
            out += rows(mine)
            continue
        for i, (key, title, line) in enumerate(REASONS):
            some = [q for q in mine if group(q) == key]
            out += ([""] if i else []) + [f"### {title}", "", f"{len(some)} questions. {line}", ""] + rows(some)
    n = lambda trait: sum(trait in q["traits"] for q in questions)
    types = Counter(q["type"] for q in questions)
    real = sum(bool(q["model"] and q["model"]["real_request"]) for q in questions)
    example = sum(bool(q["model"] and q["model"]["link"] and not q["model"]["real_request"]) for q in questions)
    out += ["", "## Why these questions", "",
            "The first version of this bank was good at \"look this up\" and \"know the word\". It had one \"why\" question and none that checks a number. So I looked at what is public about real questions at work and rebuilt more than half of it.", "",
            "| Type | Questions |", "|---|---|"]
    out += [f"| {name} | {types[key]} |" for key, name in TYPES]
    out += ["",
            f"- **Real models:** {real} questions follow a real request in form (a chat message, a mail, something said in a meeting, or a line on a regulator's form), moved to this company. They carry the link \"real\". {example} follow an example from a trade article, a checklist or a vendor, with the link \"example\". The other {len(questions) - real - example} are my own.",
            f"- **The honest no:** {n('honest_no')} questions need a no, a warning, \"there are none\" or a question back. That is more than in real life, on purpose, because a wrong number there does the most harm.",
            f"- **Left open:** {n('no_period')} name no period although it matters, and {n('several_readings')} have more than one fair reading. The reply has to say which one it took.",
            f"- **Human:** {n('typo')} have a typing mistake, mostly in a name or a place. {n('wrong_assumption')} contain a wrong belief. {n('two_asks')} ask two things at once.",
            "- **Same question, other words:** five pairs ask for the same thing twice. Both replies have to agree.", "",
            "Where the ideas on type and wording come from:", ""]
    out += [f"- [{name}]({link}): {what}." for name, link, what in SOURCES]
    out += ["", "**What nobody knows.** I found no insurer that has published what its staff ask a chatbot. I found only two published counts of real questions by type, both from software vendors, and neither is about insurance. So the size of each group is my decision, not a measurement."]
    out += ["", "## How the right answers were made", "",
            "- Every right answer comes from two database queries that were written independently. One asks the cleaned tables, the other goes back to the source tables. Both have to give the same result, and a program checks that again at any time.",
            "- Many questions can be read in more than one fair way. Those readings were worked out too. The table shows the main one. Another fair reading also counts as right, as long as the reply says which one it took.",
            "- Many of the typical mistakes were worked out as well, each with its own query. So a wrong number can often be traced to the mistake behind it.", "",
            "## Use it for your own chatbot", "",
            "1. **Copy the levels, not the questions.** Write five questions of your own for each level, in the words your colleagues really type.",
            "2. **Write down the right answer first**, with a query, before you ask the chatbot. Let a second person write a second query. If the two disagree, the question is not clear yet.",
            "3. **Write down the typical mistake too.** It shows you what the chatbot misunderstood, not only that it was wrong.",
            f"4. **Give level 4 a good share.** Here it is {kinds['limit']} of {len(questions)}, more than you will meet in real life. A chatbot that never says no looks great until somebody uses its number.",
            "5. **Keep the questions away from whoever builds the chatbot**, until the test is over.",
            "6. **Ask the same questions again** after every change, word for word."]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    questions = json.loads((HERE / "questions.json").read_text(encoding="utf8"))
    (HERE.parent / "question bank.md").write_text(bank(questions), encoding="utf8", newline="\n")
    print("question bank.md:", len(questions), "questions")
