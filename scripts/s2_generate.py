"""Write the larger synthetic set to data/csv/, one file per table.

The two original policies and their two claims are copied from upstream/ with
every value unchanged. Everything else is invented by a fixed random seed.
Hard cases are planted on purpose. s4_hard_cases.py counts them from the data.
"""
import csv
import datetime as dt
import math
import os
import random
import shutil
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ACME, AS_OF, CSV_DIR, DATA, SEED, TABLES, UPSTREAM

rng = random.Random(SEED)
D = dt.date
AS_OF_DAY = D.fromisoformat(AS_OF)

N_POLICIES = 3000            # includes the two originals
N_AGENTS = 60                # includes Bob, the original agent
FIRST_YEAR, LAST_YEAR = 2015, 2024   # first and last year a coverage can start
N_SAME_PREMIUM_WITH_CLAIMS = 30
N_OUTSIDE_IN_OTHER_YEAR = 7
N_OUTSIDE_POLICY = 5
N_LAST_DAY = 5
N_TORNADO = 26
N_NEW_YEAR_FLOOD = 45        # happened in the last days of 2021, opened in January 2022

FIRST = """Aaron Abigail Adam Alan Alexis Alicia Amanda Amy Andrea Angela Anita Anthony
Arthur Ashley Barbara Benjamin Beth Bob Brenda Brian Caleb Carla Carlos Carmen Carol
Catherine Charles Chloe Christina Clara Colin Connor Craig Cynthia Daniel David Deborah
Dennis Diana Donald Donna Dorothy Douglas Edward Elena Emily Eric Ethan Evelyn Felix
Fiona Frances Frank Gabriel George Gloria Grace Greg Hannah Harold Heather Helen Henry
Holly Ian Irene Isaac Jack Jacob Janet Jason Jenna Joel Jonah Joyce Julia Karen Keith
Kelly Kevin Laura Leah Leo Linda Louis Lucas Lydia Marcus Maria Martin Megan Miles
Monica Nadia Nathan Nina Noah Olivia Oscar Pamela Patrick Paula Peter Rachel Ralph
Rebecca Roger Rosa Ruth Samuel Sandra Sean Simon Sofia Stella Steven Susan Tara Teresa
Thomas Tina Victor Vincent Wendy Zoe""".split()
LAST = """Abbott Acosta Barnes Becker Bishop Blake Boone Bowman Brandt Burke Burns Byrne
Calder Carver Castro Chandler Cobb Conway Cortez Cross Dalton Dawson Delgado Dixon Doyle
Drake Duarte Eaton Ellis Estrada Farrell Fields Fischer Fleming Flores Foster Fowler
Frost Garner Gibbs Goodwin Graves Greer Hale Hardin Harmon Hayes Heath Hobbs Holt Hoover
Hurley Ibarra Ingram Jarvis Keller Kemp Lambert Larsen Lowry Lynch Maddox Marsh Mercer
Meyers Molina Morrow Nash Nolan Norris Novak Ochoa Osborn Pacheco Parrish Pierce Pruitt
Quinn Ramsey Reyes Rhodes Rowe Salazar Sawyer Shaffer Sheldon Stokes Strand Sutton Tate
Thorpe Turner Underhill Vance Vargas Vaughn Wade Walsh Webber Whitaker Wilder Yates""".split()
PLACES = [("TX", "Houston"), ("TX", "Dallas"), ("TX", "Austin"), ("TX", "Corpus Christi"),
          ("OK", "Tulsa"), ("OK", "Oklahoma City"), ("LA", "New Orleans"), ("LA", "Baton Rouge"),
          ("FL", "Tampa"), ("FL", "Orlando"), ("KS", "Wichita"), ("AR", "Little Rock"),
          ("MS", "Jackson"), ("AL", "Mobile")]


def upstream(table):
    """Rows of one upstream CSV as lists, header dropped."""
    with open(os.path.join(ACME, "data", table + ".csv"), newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.reader(f) if r]
    return rows[0], rows[1:]


def add_year(day, n=1):
    return day.replace(year=day.year + n)


out = defaultdict(list)
header = {}
for table in TABLES:
    header[table], out[table] = upstream(table)

# The upstream header of Agreement.csv names its key column wrongly (it repeats
# Agreement_Type_Code). The DDL calls it Agreement_Identifier, so that is used here.
header["Agreement"][0] = "Agreement_Identifier"
# Only the two people the original policies use. Parties 3 to 29 and 100 have no policy or sale.
out["Party"] = [r for r in out["Party"] if r[0] in ("1", "2")]
out["Person"] = [r for r in out["Person"] if r[0] in ("1", "2")]
# This date is part of the key but empty upstream. Use the start of each policy.
starts = {r[0]: r[1] for r in out["Policy"]}
for r in out["Agreement_Party_Role"]:
    r[3] = starts[r[0]]

ORIGINAL_POLICIES, ORIGINAL_CLAIMS = 2, 2

# ---------------------------------------------------------------- people
names_used = {("Mary", "Holder"), ("Bob", "Agent")}


def new_name(first=None):
    while True:
        name = (first or rng.choice(FIRST), rng.choice(LAST))
        if name not in names_used:
            names_used.add(name)
            return name


def birthday():
    return D(1945, 1, 1) + dt.timedelta(days=rng.randrange(365 * 55))


people = {}          # party id -> (first, last, birth date)


def add_person(pid, first, last, born):
    people[pid] = (first, last, born)
    out["Party"].append([pid, "", "", "", ""])
    out["Person"].append([pid, first, "", last, f"{first} {last}", "", "", born, "", "", ""])


BOB_ORIGINAL, BOB_SECOND = 2, 1001
agents = [BOB_ORIGINAL]
agent_first = [n for n in FIRST if n != "Bob"]
rng.shuffle(agent_first)
for i in range(N_AGENTS - 1):
    pid = 1001 + i
    name = new_name("Bob") if pid == BOB_SECOND else new_name(agent_first.pop())
    add_person(pid, *name, birthday())
    agents.append(pid)

ordinary = [a for a in agents if a not in (BOB_ORIGINAL, BOB_SECOND)]
picked = rng.sample(ordinary, 13)
same_record = picked[:6]         # one party record used in both roles
two_records = picked[6:10]       # the same human typed in twice, under two party ids
namesakes = picked[10:13]        # a different human with the same name as an agent

next_holder = 2001
holders = []


def new_holder(first=None, last=None, born=None):
    global next_holder
    if first is None:
        first, last = new_name()
        born = birthday()
    pid = next_holder
    next_holder += 1
    add_person(pid, first, last, born)
    holders.append(pid)
    return pid


# ------------------------------------------------------------- places
geo_id = 9
geos = []
for state, city in PLACES:
    out["Geographic_Location"].append([geo_id, "", "", "", city, "", state, "", ""])
    geos.append(geo_id)
    geo_id += 1

# ----------------------------------------------------------- policies
agent_weight = [rng.uniform(0.5, 1.6) for _ in agents]
agent_weight[0], agent_weight[1] = 0.7, 1.7      # the two Bobs sell clearly different numbers
policies = []
for pid in range(ORIGINAL_POLICIES + 1, N_POLICIES + 1):
    year = rng.randint(FIRST_YEAR, LAST_YEAR)
    start = D(year, rng.randint(1, 12), 1)
    years = min(rng.choices([1, 2, 3, 4, 5, 6], [18, 20, 22, 18, 12, 10])[0], LAST_YEAR - year + 1)
    policies.append({"id": pid, "start": start, "years": years, "object": 5000 + pid,
                     "number": str(31003000335 + pid), "geo": rng.choice(geos),
                     "agent": rng.choices(agents, agent_weight)[0]})

# Every agent sold something.
sold = {p["agent"] for p in policies}
for a in agents:
    if a not in sold:
        rng.choice(policies)["agent"] = a

# Who holds each policy. The special people get theirs first.
special = rng.sample(policies, 24)
queue = []
for i, a in enumerate(same_record):
    queue += [(a, "self" if i < 2 else "other")] + ([(a, "other")] if i % 2 else [])
for a in two_records:
    twin = new_holder(*people[a])
    queue += [(twin, a)] + ([(twin, a)] if rng.random() < 0.5 else [])
for a in namesakes:
    first, last, born = people[a]
    twin = new_holder(first, last, born + dt.timedelta(days=rng.randrange(900, 4000)))
    queue += [(twin, a)]
for policy, (holder, rule) in zip(special, queue):
    policy["holder"] = holder
    if rule == "self":
        policy["agent"] = holder
    else:
        avoid = holder if rule == "other" else rule
        while policy["agent"] == avoid:
            policy["agent"] = rng.choice(agents)
special_people = {h for h, _ in queue}
for p in policies:
    if "holder" not in p:
        pool = [h for h in holders[-400:] if h not in special_people]
        p["holder"] = rng.choice(pool) if pool and rng.random() < 0.22 else new_holder()

# ---------------------------------------------- coverage years and premiums
long_enough = [p for p in policies if p["years"] >= 3 and p not in special]
flat_with_claims = rng.sample(long_enough, N_SAME_PREMIUM_WITH_CLAIMS)
flat_ids = {p["id"] for p in flat_with_claims}

cov_id, amount_id = 7, 13
for p in policies:
    p["cov"] = []
    premium = rng.randrange(7000, 28000, 100)
    seen = {premium}
    flat_at = None
    if p["id"] in flat_ids or (p["years"] >= 2 and rng.random() < 0.08):
        flat_at = rng.randrange(1, p["years"])      # this renewal repeats last year's price
        p["flat_at"] = flat_at
    limit = rng.choice([400000, 600000, 800000, 1000000])
    for n in range(p["years"]):
        if n and n != flat_at:
            while premium in seen:
                premium = max(5000, round(premium * rng.uniform(0.96, 1.13) / 100) * 100)
            seen.add(premium)
        start = add_year(p["start"], n)
        end = add_year(start) - dt.timedelta(days=1)
        p["cov"].append({"id": cov_id, "start": start, "end": end, "premium": premium})
        out["Policy_Coverage_Detail"].append([start, cov_id, "", p["object"], p["id"], "", "", end, ""])
        for kind, value in (("", limit), ("Year", premium)):
            out["Policy_Amount"].append([amount_id, p["geo"], p["id"], start, kind, "", "",
                                         cov_id, value, p["object"], ""])
            if kind == "Year":
                out["Premium"].append([amount_id])
            amount_id += 1
        cov_id += 1
    out["Agreement"].append([p["id"], "Policy " + p["number"], p["start"], "", ""])
    out["Policy"].append([p["id"], p["start"], p["cov"][-1]["end"], p["number"], "", p["geo"]])
    out["Insurable_Object"].append([p["object"], p["geo"], ""])
    out["Agreement_Party_Role"].append([p["id"], p["holder"], "PH", p["start"], ""])
    out["Agreement_Party_Role"].append([p["id"], p["agent"], "AG", p["start"], ""])

# ------------------------------------------------------------- claims
claims = []


def poisson(mean):
    limit, k, product = math.exp(-mean), 0, rng.random()
    while product > limit:
        k += 1
        product *= rng.random()
    return k


def add_claim(p, c, happened=None, must=False, opened=None):
    if happened is None:
        while True:
            happened = c["start"] + dt.timedelta(days=rng.randrange((c["end"] - c["start"]).days + 1))
            if happened <= AS_OF_DAY:
                break
            if not must:
                return None                 # it would happen after the data stops
    opened = opened or min(happened + dt.timedelta(days=int(rng.expovariate(1 / 12))), AS_OF_DAY)
    closed = opened + dt.timedelta(days=rng.randrange(10, 240))
    if closed > AS_OF_DAY or rng.random() < 0.03:
        closed = None
    claims.append({"p": p, "c": c, "happened": happened, "opened": opened, "closed": closed})
    return claims[-1]


for p in policies:
    risk = rng.gammavariate(0.55, 0.55)
    for n, c in enumerate(p["cov"]):
        count = min(poisson(risk), 4)
        forced = p["id"] in flat_ids and n in (p["flat_at"] - 1, p["flat_at"])
        for i in range(max(count, 1) if forced else count):
            add_claim(p, c, must=forced and i == 0)

# Claims that happened outside the coverage year they were recorded against.
free = [p for p in policies if p["years"] >= 2 and p["id"] not in flat_ids and p not in special
        and p["cov"][-1]["end"] < D(2024, 10, 1)]
for p in rng.sample(free, N_OUTSIDE_IN_OTHER_YEAR):
    k = rng.randrange(p["years"])
    other = p["cov"][k + 1 if k + 1 < p["years"] else k - 1]
    add_claim(p, p["cov"][k], other["start"] + dt.timedelta(days=rng.randrange(20, 340)))
for i, p in enumerate(rng.sample(free, N_OUTSIDE_POLICY)):
    gap = dt.timedelta(days=rng.randrange(5, 60))
    if i % 2:
        add_claim(p, p["cov"][0], p["cov"][0]["start"] - gap)
    else:
        add_claim(p, p["cov"][-1], p["cov"][-1]["end"] + gap)
# Claims that happened on the very last covered day. These are inside, not outside.
for p in rng.sample(free, N_LAST_DAY):
    c = rng.choice(p["cov"])
    add_claim(p, c, c["end"])
# A flood in the last days of 2021 that was reported in January 2022. The year a claim
# happened, the year it was opened and the year its coverage started now all differ.
flooded = [(p, c) for p in policies for c in p["cov"]
           if c["start"] <= D(2021, 12, 27) and c["end"] >= D(2021, 12, 31) and p["id"] not in flat_ids and p not in special]
for p, c in rng.sample(flooded, N_NEW_YEAR_FLOOD):
    add_claim(p, c, D(2021, 12, 27 + rng.randrange(5)), opened=D(2022, 1, 3 + rng.randrange(20)))["flood"] = True

claims.sort(key=lambda c: (c["opened"], c["c"]["id"], c["happened"]))

# Tornado is kept rare so that the list of agents in question 7 is short.
of_bob = {b: [c for c in claims if c["p"]["agent"] == b and "flood" not in c] for b in (BOB_ORIGINAL, BOB_SECOND)}
tornado = [rng.choice(of_bob[BOB_ORIGINAL]), rng.choice(of_bob[BOB_SECOND])]
while len(tornado) < N_TORNADO:
    c = rng.choice(claims)
    if c not in tornado and "flood" not in c:
        tornado.append(c)
for c in claims:
    c["cat"] = 3 if "flood" in c else rng.choices(["", 1, 3, 4], [48, 14, 17, 21])[0]
for c in tornado:
    c["cat"] = 2

claim_id, amount_id = ORIGINAL_CLAIMS + 1, 9
for c in claims:
    p = c["p"]
    out["Occurrence"].append([claim_id + 7000, "", p["geo"], c["happened"], c["happened"], "", "", ""])
    out["Claim"].append([claim_id, c["cat"], "", "", str(12312700 + claim_id), "", p["object"],
                         claim_id + 7000, "", c["opened"], c["closed"] or "", "", "", ""])
    out["Claim_Coverage"].append([claim_id, c["c"]["start"], c["c"]["id"]])
    size = rng.lognormvariate(8.6, 0.9)
    if "flood" in c:
        size *= 1.8
    elif D(2022, 1, 1) <= c["happened"] <= D(2022, 6, 30):
        size *= 1.5                                    # an expensive first half of 2022
    parts = [("Loss_Reserve", 1.0), ("Expense_Reserve", 0.35), ("Loss_Payment", 1.6), ("Expense_Payment", 0.4)]
    if c["closed"] is None and rng.random() < 0.7:
        parts = parts[:2]                              # still open, nothing paid yet
    elif c["closed"] and rng.random() < 0.08:
        parts.pop(2)                                   # closed without a loss payment
    elif rng.random() < 0.04:
        parts.insert(3, ("Loss_Payment", 0.7))         # paid in two instalments
    for table, share in parts:
        value = max(50, round(size * share * rng.uniform(0.7, 1.3) / 10) * 10)
        out["Claim_Amount"].append([amount_id, claim_id, "", "", c["opened"], value, ""])
        out[table].append([amount_id])
        amount_id += 1
    claim_id += 1

# ------------------------------------------------------------- write
if os.path.isdir(CSV_DIR):
    shutil.rmtree(CSV_DIR)
os.makedirs(CSV_DIR)
for table, rows in out.items():
    with open(os.path.join(CSV_DIR, table + ".csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header[table])
        w.writerows(rows)
    print(f"{table:24}{len(rows):>8,}")
shutil.copyfile(os.path.join(UPSTREAM, "LICENSE.txt"), os.path.join(DATA, "LICENSE-upstream.txt"))
with open(os.path.join(DATA, "NOTICE.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write("""This folder holds a synthetic extension of the "Chat with your Data" benchmark,
ACME Insurance, by data.world: https://github.com/datadotworld/cwd-benchmark-data
The original is under the Apache License 2.0 (see LICENSE-upstream.txt).

Changes made to the original:
- The two original policies, their two claims and all their amounts are kept as they were.
- All other policies, claims, people, places and amounts are invented by a script with a fixed seed.
- The key column of Agreement.csv was named Agreement_Type_Code by mistake. It is Agreement_Identifier here.
- Agreement_Party_Role.Effective_Date was empty although it is part of the key. It holds the policy start date here.
- Tables that no pilot question needs were left out (see README.md).

No person in this data is real.
""")
