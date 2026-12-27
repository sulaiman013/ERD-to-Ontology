"""Program C: checks a chatbot reply against the answer key without any AI.

What it does
    check(question, kind, reply)  -> {"says": "right" | "wrong" | "cannot tell", "why": text}
    checkable(question)           -> (bool, why), from the key alone, never from a reply
It only compares numbers, dates and names. It does not understand sentences.
When it is not sure it says "cannot tell".

Rules
 1. Reading numbers. "1,364", "$5.08M", "3.3 billion", "25k", "27.9%", "0.28", "seven" are all read as
    numbers. Dates are read first and taken out, so a date never counts as a number. A bare 1990 to 2100
    is a year. Digits in a row of 8 or more are an id and are compared as text.
 2. Rounding. A number fits when it is the key rounded to the digits that were written, never more loosely.
    "8.65 million" needs two digits or more. "about 8,650,000" needs a word like "about" and three digits.
    A number that was cut instead of rounded, or rounded down to one digit, does not fit, but it does not
    make a reply wrong either: "cannot tell".
 3. Percent. 0.43 and 43% are the same. A count never fits a number with a percent sign.
 4. Names. Upper and lower case do not matter. TX and Texas are the same. Order does not matter.
 5. What a reading needs. Needed are its numbers and names that also stand in right_answer, outside the
    sentences with "only if". Not needed: years, running numbers (1, 2, 3, 4), zeros, numbers that the
    question or the history already gave, the two parts of a percentage or of an average, a count next to
    an amount when nobody asked for a count, dates next to a name, and things that right_answer only
    puts in brackets (but a person stays needed when the question asks who). In a list the first name of
    each row is needed, a second person only when the question asks who, a place only when it asks where.
    When the question asks which year, the year is needed too.
 6. Several readings. The first fair reading is the main one. Another fair reading is enough alone only when
    right_answer says so ("just as good", "also right"). Otherwise it is a second part of the answer and is
    needed too, unless its numbers are only a sum, a difference or a share of the main ones, or are so
    small that they stand in any text, or stand only in brackets in right_answer. Main part there, second
    part missing: "cannot tell".
 7. only_if_said. A program cannot see if the reply really says which reading it took. So when only such
    a reading fits, the result is "cannot tell".
 8. Rows. When a name has a number of its own, the number that follows the name in the reply must fit.
    When most of the names have another number, the reply is wrong. A reply that gives only some of the
    names and says that this is the count ("he has 2 policies", the key has 3) is wrong too.
 9. Known wrong results, and numbers in would_mislead that are in no reading. When they are in the reply and
    no reading fits, the reply is wrong. When a full right reading is there too, it stays right, but if the
    wrong one comes first, or the wrong list has extra names that are in the reply, it is "cannot tell".
    The same when half or more of the needed items are there next to the wrong ones.
10. No needed number and no needed name in the reply at all: wrong. But "cannot tell" when must_say cannot
    be tested (then the reply may have taken another reading and said so), when the key has only words or
    dates, when a side number is all that is left to compare (see 14), or when only some items are missing.
11. Asking back is right only with ask_ok, saying "I cannot" only with refuse_ok. Without that it is wrong,
    but "cannot tell" when right numbers are in the reply, or when right_answer itself starts with "we cannot
    say" or "we do not have that". An "I cannot" that only reports a failed query is always wrong.
12. must_say. It can be tested only when all it adds to the question is a number or a date, like "There
    are two agents called Quinn". Then that number, or that many of the names, has to be in the reply.
    In every other case the program never says "right" for this question. This is the honest way: right
    numbers prove nothing about a missing warning.
13. Where refuse_ok is true, or right_answer starts with "we cannot say", the numbers are not the point.
    A reply is then wrong only by rule 9 or 11, never because a number is missing.
14. Side numbers. When the first sentence of right_answer that has numbers of the key has none of the needed
    ones, or starts with a number that the question already gave, nothing useful is left to compare:
    "cannot tell".
15. Zero. When the right answer is zero, "none" and "no" cannot be tested safely: "cannot tell". It is wrong
    only when the reply has no word for zero or no at all.
16. A known wrong number that stands only after the first two sentences, behind other numbers, may be a side
    remark: "cannot tell".

What it cannot do
 - It does not see a false sentence next to right numbers ("the backlog is not growing").
 - It does not see if a warning, a unit or a definition is missing or wrong.
 - It does not know if an extra number, one that is not in the key, is true.
 - It can call a reply wrong that took a fair reading which the key does not list (rule 10).
 - It does not check the order of a list.
 - On a question with a must_say that it cannot test it finds only wrong replies, never right ones.
   checkable() returns False for these, so that nobody counts only the bad half.
"""
import re
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_DOWN, ROUND_DOWN

RIGHT, WRONG, UNSURE = "right", "wrong", "cannot tell"

WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen twenty".split())}
MONTHS = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
MONTH_RE = (r"(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|"
            r"sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?")
STATES = dict(p.split(":") for p in (
    "AL:Alabama,AK:Alaska,AZ:Arizona,AR:Arkansas,CA:California,CO:Colorado,CT:Connecticut,DE:Delaware,"
    "DC:District of Columbia,FL:Florida,GA:Georgia,HI:Hawaii,ID:Idaho,IL:Illinois,IN:Indiana,IA:Iowa,"
    "KS:Kansas,KY:Kentucky,LA:Louisiana,ME:Maine,MD:Maryland,MA:Massachusetts,MI:Michigan,MN:Minnesota,"
    "MS:Mississippi,MO:Missouri,MT:Montana,NE:Nebraska,NV:Nevada,NH:New Hampshire,NJ:New Jersey,"
    "NM:New Mexico,NY:New York,NC:North Carolina,ND:North Dakota,OH:Ohio,OK:Oklahoma,OR:Oregon,"
    "PA:Pennsylvania,RI:Rhode Island,SC:South Carolina,SD:South Dakota,TN:Tennessee,TX:Texas,UT:Utah,"
    "VT:Vermont,VA:Virginia,WA:Washington,WV:West Virginia,WI:Wisconsin,WY:Wyoming").split(","))
CODES = {v.lower(): k for k, v in STATES.items()}
SCALE = {"k": 1000, "thousand": 1000, "m": 10**6, "mn": 10**6, "mio": 10**6, "million": 10**6, "millions": 10**6,
         "b": 10**9, "bn": 10**9, "billion": 10**9, "billions": 10**9}
ABOUT = re.compile(r"(about|around|roughly|approximately|approx\.?|nearly|almost|some|circa|ca\.|~|over|more than|"
                   r"just under|just over)\s*[$\u20ac\u00a3]?\s*$", re.I)
ONLY_IF = re.compile(r"\bonly if\b|\bonly when\b", re.I)
ALSO_GOOD = re.compile(r"\b(just as|equally|also|as) (good|right|fine|fair|correct)\b|\bboth are (right|fine|good)\b", re.I)
FAILED = re.compile(r"\b(quer(y|ies)|attempts?|lookups?|requests?|data layer|data service|database|system|calculation|tool)\b"
                    r"[^.]{0,90}\b(fail(s|ed|ure)?|errors?|rejected|timed out|crashed)\b|"
                    r"\b(technical|database|syntax|sql|query) (error|failure|problem)", re.I)
ASKS_COUNT = re.compile(r"\b(how many|number of|count|counts|numbers)\b", re.I)
ASKS_WHO = re.compile(r"\b(who|whos|who's|whom|agents?|customers?|names?|person|people)\b", re.I)
ASKS_WHERE = re.compile(r"\b(where|wheres|city|cities|states?|places?|regions?|located|location)\b", re.I)
ASKS_YEAR = re.compile(r"\b(which|what|best|worst) (\w+ )?(yr|year)s?\b|\bwhen\b", re.I)
NOTHING = re.compile(r"\b(0|zero|none|no|not|nobody|never|nothing)\b|n't\b", re.I)
MISSING = re.compile(r"\b(cannot|can't|can not|could not) (say|tell|know|give|answer|be (said|told|answered))\b|"
                     r"\b(do|does) not (have|hold|record|show|contain)\b|\bnot in the data\b|\bno data\b|\bnot recorded\b", re.I)
ZERO_ANSWER = re.compile(r"^\W*(yes, |no, )?(nothing|none|zero|nobody|no one|never|0|no|there (is|are|was|were) (no|none|nothing))\b(?!, )", re.I)
STOP = set("a an and are as at be been but by called for from has have in is it its more no not of on one or "
           "same so still that the their there these they this those to was were what which who with word clear".split())
SMALL = 12  # whole numbers up to here are found in any text by chance, so they prove little


# ---------------------------------------------------------------- reading the text

class Num:
    """One number in a text: value, step (the last digit written), percent sign, place in the text."""
    __slots__ = ("value", "step", "pct", "pos", "end", "yearlike", "about", "digits", "word")

    def __init__(self, value, step, pct, pos, end, yearlike=False, about=False, digits=1, word=False):
        self.value, self.step, self.pct, self.pos, self.end = value, step, pct, pos, end
        self.yearlike, self.about, self.digits, self.word = yearlike, about, digits, word

    def __repr__(self):
        return "Num(%s%s)" % (self.value, "%" if self.pct else "")


def _blank(text, m):
    return text[:m.start()] + " " * (m.end() - m.start()) + text[m.end():]


def clean(text):
    text = (text or "").replace("\u00a0", " ").replace("\u202f", " ").replace("\u2019", "'")
    text = text.replace("\u2212", "-").replace("\u2013", " to ").replace("\u2014", " , ")
    return re.sub(r"[*`_]{1,3}", "", text)


def read_dates(text):
    """Returns (list of (year, month, day, place)), text without the dates). day or year may be None."""
    found = []

    def take(pattern, build):
        nonlocal text
        while True:
            m = re.search(pattern, text, re.I)
            if not m:
                return
            d = build(m)
            if d:
                found.append(d + (m.start(),))
            text = _blank(text, m)

    mon = lambda s: MONTHS[s[:3].lower()]
    ok = lambda y, m, d: (y, m, d) if 1 <= m <= 12 and (d is None or 1 <= d <= 31) else None
    take(r"\b((?:19|20)\d\d)[-/](\d{1,2})[-/](\d{1,2})(?:[T ]\d\d:\d\d(?::\d\d)?)?\b", lambda m: ok(int(m[1]), int(m[2]), int(m[3])))
    take(r"\b(\d{1,2})/(\d{1,2})/((?:19|20)\d\d)\b",
         lambda m: ok(int(m[3]), int(m[1]), int(m[2])) or ok(int(m[3]), int(m[2]), int(m[1])))
    take(r"\b(\d{1,2})(?:st|nd|rd|th)?(?: of)? " + MONTH_RE + r",? ((?:19|20)\d\d)\b", lambda m: ok(int(m[3]), mon(m[2]), int(m[1])))
    take(r"\b" + MONTH_RE + r" (\d{1,2})(?:st|nd|rd|th)?,? ((?:19|20)\d\d)\b", lambda m: ok(int(m[3]), mon(m[1]), int(m[2])))
    take(r"\b" + MONTH_RE + r",? ((?:19|20)\d\d)\b", lambda m: ok(int(m[2]), mon(m[1]), None))
    take(r"\b(\d{1,2})(?:st|nd|rd|th)?(?: of)? " + MONTH_RE + r"(?![a-z])", lambda m: ok(None, mon(m[2]), int(m[1])))
    take(r"\b" + MONTH_RE + r" (\d{1,2})(?:st|nd|rd|th)?\b(?![,.]?\d)", lambda m: ok(None, mon(m[1]), int(m[2])))
    return found, text


NUM_RE = re.compile(
    r"(?<![A-Za-z0-9.,])(-?)([$\u20ac\u00a3]?)\s?(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+)"
    r"(?:\s?(k|m|mn|mio|bn|b|thousand|millions?|billions?)(?![A-Za-z]))?(?:\s?(%|percent\b|per cent\b|pct\b))?(?![A-Za-z0-9])", re.I)


def read_numbers(text):
    """All numbers of a text without its dates and ids."""
    nums = []
    for m in NUM_RE.finditer(text):
        raw, unit = m[3], (m[4] or "").lower()
        plain = raw.replace(",", "")
        if len(plain) >= 8 and "." not in plain and "," not in raw and not m[2]:
            continue  # an id, compared as text
        value = Decimal(plain)
        places = len(plain.split(".")[1]) if "." in plain else 0
        step = Decimal(1).scaleb(-places)
        digits = len(plain.replace(".", "").lstrip("0")) or 1
        if unit:
            value, step = value * SCALE[unit], step * SCALE[unit]
        if m[1] == "-" and (m.start() == 0 or text[m.start() - 1] in " (:"):
            value = -value
        pct = bool(m[5])
        noun = re.match(r" (?!was|is|has|premiums?\b|this|plus)[a-z]+s\b", text[m.end():])
        before = re.search(r"\b(in|for|of|since|from|during|years?|by|until|to|the|and|or)\s+$", text[:m.start()], re.I)
        yearlike = not (noun and not before) and (not unit and not pct and not m[2] and "," not in raw and "." not in raw and 1990 <= value <= 2100)
        nums.append(Num(value, step, pct, m.start(3), m.end(), yearlike,
                        bool(ABOUT.search(text[max(0, m.start() - 24):m.start(3)])), digits))
    for m in re.finditer(r"\b(" + "|".join(WORDS) + r")\b(\s+percent\b)?", text, re.I):
        nums.append(Num(Decimal(WORDS[m[1].lower()]), Decimal(1), bool(m[2]), m.start(), m.end(), word=True))
    nums.sort(key=lambda n: n.pos)
    return nums


class Text:
    """A text with its dates, numbers and words taken out once."""

    def __init__(self, raw):
        self.raw = clean(raw)
        self.low = self.raw.lower()
        self.dates, self.rest = read_dates(self.raw)
        self.nums = read_numbers(self.rest)


# ---------------------------------------------------------------- comparing

def _rounds_to(key, value, step):
    q = key / step
    return any(q.quantize(Decimal(1), rounding=r) * step == value for r in (ROUND_HALF_UP, ROUND_HALF_DOWN))


def fits(key, n, percent_key=False, loose=False):
    """Does the written number n stand for the key number? loose also takes cut numbers and one digit."""
    key = Decimal(str(key))
    whole = key == key.to_integral_value()
    if n.pct and whole and not percent_key:
        return False
    pairs = [(key, n.value, n.step)]
    if n.pct and 0 < abs(key) <= 1:
        pairs = [(key * 100, n.value, n.step)]
    elif percent_key and not n.pct and 0 < n.value < 1 and n.step < 1:
        pairs.append((key, n.value * 100, n.step * 100))
    for k, v, s in pairs:
        if k < 0 and v > 0:
            k = -k  # "fell by 23" for minus 23
        if k == v:
            return True
        if loose and s <= abs(k) and ((k / s).to_integral_value(rounding=ROUND_DOWN) * s == v or _rounds_to(k, v, s)):
            return True
        if s > 1 and n.digits < 2:
            continue  # "1 million" says too little
        if s >= 1 and abs(k) < 10 and not n.about:
            continue  # 2.6 is not 3
        if s < abs(k) and _rounds_to(k, v, s):
            return True
        if n.about and s == 1 and v >= 1000:  # "about 8,650,000"
            t = str(int(v))
            zeros = len(t) - len(t.rstrip("0"))
            if zeros and len(t) - zeros >= 3 and _rounds_to(k, v, Decimal(10) ** zeros):
                return True
    return False


def places_of_number(key, text, percent_key=False):
    """Places where the number stands. A bare year never counts as a number."""
    if abs(key) >= 10**7 and float(key).is_integer():  # an amount without commas looks like an id
        plain = [m for m in re.finditer(r"(?<![\d.,])%d(?![\d,]|\.\d)" % abs(key), text.raw)]
        if plain:
            return [Num(Decimal(str(key)), Decimal(1), False, m.start(), m.end()) for m in plain]
    return [n for n in text.nums if not n.yearlike and fits(key, n, percent_key)]


def iso(name):
    m = re.fullmatch(r"((?:19|20)\d\d)-(\d\d)-(\d\d)(?:[T ].*)?", str(name).strip())
    return (int(m[1]), int(m[2]), int(m[3])) if m else None


def name_kind(name):
    name = str(name).strip()
    if name.lower() in ("", "none", "null", "nan", "true", "false"):
        return "nothing"
    if iso(name):
        return "date"
    if re.fullmatch(r"(19|20)\d\d([-/ ]?(0[1-9]|1[0-2]|Q[1-4]))?|Q[1-4]([-/ ](19|20)\d\d)?", name, re.I):
        return "period"
    if re.fullmatch(r"\d{5,}", name):
        return "id"
    if name in STATES or name.lower() in CODES:
        return "state"
    if re.fullmatch(r"[A-Z][A-Za-z.'-]+(?: [A-Z][A-Za-z.'-]*)+", name):
        return "person"  # or a place of two words
    return "word"


def places_of_name(name, text):
    """Places where the name stands."""
    name = str(name).strip()
    kind = name_kind(name)
    if kind == "nothing":
        return []
    if kind == "date":
        y, m, d = iso(name)
        return [x[3] for x in text.dates if x[1] == m and x[2] == d and x[0] in (y, None)]
    if kind == "period":
        year = re.search(r"(19|20)\d\d", name)
        quarter = re.search(r"Q[1-4]", name, re.I)
        month = re.search(r"\d{4}[-/ ]?(\d\d)$", name)
        if quarter:
            return [m.start() for m in re.finditer(r"\b" + quarter[0] + r"\b", text.raw, re.I)]
        if month:
            return [x[3] for x in text.dates if x[1] == int(month[1]) and x[0] in (int(year[0]), None)]
        return [m.start() for m in re.finditer(r"\b" + year[0] + r"\b", text.raw)]
    if kind == "state":
        code = name if name in STATES else CODES[name.lower()]
        full = STATES[code]
        out = [m.start() for m in re.finditer(r"\b" + re.escape(full) + r"\b", text.raw, re.I)]
        if code == "VA":
            out = [p for p in out if text.low[max(0, p - 5):p] != "west "]
        return sorted(out + [m.start() for m in re.finditer(r"\b" + code + r"\b", text.raw)])
    spots = [m.start() for m in re.finditer(r"(?<![a-z0-9])" + re.escape(name.lower()) + r"s?(?![a-z0-9])", text.low)]
    if kind == "person" and not spots:
        first, last = name.lower().split()[0], name.lower().split()[-1]
        spots = [m.start() for m in re.finditer(r"\b" + re.escape(last) + r", " + re.escape(first) + r"\b", text.low)]
    return spots


# ---------------------------------------------------------------- reading the key

def _sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"])", s or "") if x.strip()]


def _outside_brackets(s):
    return re.sub(r"\([^()]*\)", " ", s)


class Need:
    """What one reading asks for."""

    def __init__(self):
        self.numbers, self.names = [], []   # needed
        self.rows = []                      # (name, [numbers]) when each name has its own number
        self.heads = []                     # the first name of each row
        self.percent = False
        self.text = ""

    def empty(self):
        return not self.numbers and not self.names


def _columns(values, rows):
    if rows and rows > 0 and values and len(values) % rows == 0:
        k = len(values) // rows
        return [values[i::k] for i in range(k)]
    return None


def _is_year(v):
    return float(v).is_integer() and 1990 <= v <= 2100


def _derived(v, others):
    """Is v a sum, a difference or a share of the other numbers?"""
    pool = [Decimal(str(o)) for o in others]
    v = Decimal(str(v))
    near = lambda a: abs(a - v) <= Decimal("0.001") * max(abs(v), Decimal(1)) / 10
    if len(pool) > 1 and near(sum(pool)):
        return True
    for a in pool:
        for b in pool:
            if a is b:
                continue
            if near(a - b) or (b and (near(a / b * 100) or near((a - b) / b * 100))):
                return True
    return False


def _tidy(q):
    """A copy of the question in which numbers are numbers and lists are lists."""
    q, readings = dict(q), []
    number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and v == v
    for r in q.get("readings") or []:
        r = dict(r)
        r["numbers"] = [float(v) for v in r.get("numbers") or [] if number(v)]
        r["names"] = [str(n) for n in r.get("names") or [] if n is not None]
        r["rows"] = int(r.get("rows") or 0)
        readings.append(r)
    q["readings"] = readings
    return q


class Key:
    def __init__(self, q):
        q = self.q = _tidy(q)
        self.asked = " ".join(str(q.get(k) or "") for k in ("text", "history"))
        self.asked_text = Text(self.asked)
        answer = q.get("right_answer") or ""
        parts = _sentences(clean(answer))
        # "By customers it is 70.3 percent: right only if the reply says so." is not the main answer
        self.main = " ".join(p for p in parts if not ONLY_IF.search(p))
        self.main_text = Text(self.main)
        self.open_text = Text(_outside_brackets(self.main))
        self.also = Text(" ".join(p for p in parts if ALSO_GOOD.search(p) and not ONLY_IF.search(p)))
        self.full_text = Text(answer)
        self.percent_asked = False
        self.wants_count = bool(ASKS_COUNT.search(self.asked + " " + (q.get("wants") or "")))
        self.wants_who = bool(ASKS_WHO.search(q.get("text") or ""))
        self.wants_where = bool(ASKS_WHERE.search(q.get("text") or ""))
        self.wants_year = bool(ASKS_YEAR.search((q.get("text") or "") + " " + (q.get("wants") or "")))
        first = next((r for r in q.get("readings") or [] if not r.get("only_if_said")), None)
        numbers = (first or {}).get("numbers") or []
        self.missing = bool(q.get("refuse_ok")) or bool(parts and MISSING.search(parts[0]))
        self.zero = bool(numbers and not any(numbers) and not first.get("names")) or \
            bool(numbers and 0 in numbers and parts and ZERO_ANSWER.search(parts[0]))
        self.fair, self.said, self.extra = [], [], []
        for r in q.get("readings") or []:
            cond = bool(r.get("only_if_said"))
            need = self._need(r, cond)
            if need.empty():
                continue
            (self.said if cond else self.fair).append(need)
        self.main_need = self.fair[0] if self.fair and not self.zero else None
        self.thin = self._thin()
        self.alone, self.parts = [], []
        for need in self.fair[1:] if self.main_need else []:
            if need.numbers and all(places_of_number(v, self.also, need.percent) for v in need.numbers):
                self.alone.append(need)
            elif not any(places_of_number(v, self.open_text, need.percent) for v in need.numbers) \
                    and not any(places_of_name(n, self.open_text) for n in need.names):
                continue  # right_answer has it only in brackets
            elif need.names or not all(_derived(v, self.main_need.numbers) or abs(v) <= SMALL for v in need.numbers):
                self.parts.append(need)
        self.bad = self._known_wrong()
        self.must, self.must_kind = self._must()

    def _thin(self):
        """True when only side numbers are left: the first sentence of right_answer that has any number or
        name of the key has none of the needed ones, for example because the question already gave them."""
        need = self.main_need
        if not need:
            return False
        for part in _sentences(_outside_brackets(self.main)):
            t = Text(part)
            for r in self.q.get("readings") or []:
                if any(v and not _is_year(v) and places_of_number(v, t, True) for v in map(float, r.get("numbers") or [])) \
                        or any(places_of_name(n, t) for n in r.get("names") or []):
                    mine = [n.pos for v in need.numbers for n in places_of_number(v, t, need.percent)]
                    mine += [x for n in need.names for x in places_of_name(n, t)]
                    given = [n.pos for a in self.asked_text.nums if not a.yearlike and a.value > SMALL
                             for n in places_of_number(float(a.value), t)]
                    return not mine or bool(given and min(given) < min(mine))
        return False

    def _need(self, r, cond):
        need = Need()
        need.text = r.get("reading") or ""
        need.percent = bool(re.search(r"percent|share|ratio|rate|%", need.text, re.I))
        numbers = [float(v) for v in r.get("numbers") or []]
        names = [str(n) for n in r.get("names") or []]
        rows = r.get("rows") or 0
        where = self.full_text if cond else self.main_text
        # numbers: throw out the columns that only help
        cols = _columns(numbers, rows) or ([numbers] if numbers else [])
        if rows == 1:
            cols = [[v] for v in numbers]
        keep = []
        commas = lambda v: re.search(r"\b" + format(int(v), ",") + r"\b", self.full_text.raw)
        for c in cols:
            if all(_is_year(v) for v in c) and len(numbers) > len(c) and not any(commas(v) for v in c):
                continue
            if rows > 2 and len(cols) > 1 and c == [float(i + 1) for i in range(rows)]:
                continue
            keep.append(c)
        amounts = [c for c in keep if min(map(abs, c)) >= 1000]
        if amounts and not self.wants_count:
            keep = [c for c in keep if min(map(abs, c)) >= 1000 or not all(v.is_integer() for v in c)]
        values = [v for c in keep for v in c if v != 0]
        # the parts of a percentage or an average
        if rows == 1 and len(values) >= 2:
            last = values[-1]
            others = values[:-1]
            share = any(b and abs(100 * a / b - last) < 0.01 for a in others for b in others if a != b)
            mean = any(abs(a / n - last) < 0.01 for a in others for n in (4, 12, 52, 365))
            if (share or mean) and not last.is_integer():
                values = [last]
        shown = [v for v in values if places_of_number(v, where, need.percent)]
        outside = [v for v in shown if cond or places_of_number(v, self.open_text, need.percent)]
        known = [v for v in shown if any(fits(v, n) for n in self.asked_text.nums if not n.yearlike)]
        # names
        shown_names = [n for n in names if name_kind(n) != "nothing" and places_of_name(n, where)]
        open_names = [n for n in shown_names if cond or places_of_name(n, self.open_text)
                      or (name_kind(n) == "person" and self.wants_who)]
        name_cols = _columns(names, rows) if rows > 1 else None
        if name_cols and len(set(name_cols[0])) == rows and "nothing" not in map(name_kind, name_cols[0]):
            need.heads = name_cols[0]
            for col in name_cols[1:]:
                kinds = {name_kind(n) for n in col}
                asked = self.wants_who if kinds == {"person"} else self.wants_where
                if "id" not in kinds and not asked:
                    open_names = [n for n in open_names if n not in col]
        strong = [n for n in open_names if name_kind(n) not in ("date", "period")]
        chosen = outside if outside else ([] if strong else shown)
        need.numbers = [v for v in chosen if v not in known]
        need.names = strong if strong else ([] if need.numbers else shown_names)
        if self.wants_year:
            need.names += [str(int(v)) for v in numbers if _is_year(v) and not commas(v)]
        need.names = [n for n in dict.fromkeys(need.names) if not places_of_name(n, self.asked_text)]
        # each name with its own numbers
        if need.heads and keep and len(keep[0]) == rows:
            first = need.heads
            if len({name_kind(n) for n in first}) == 1 and name_kind(first[0]) not in ("date", "period"):
                need.rows = [(first[i], [c[i] for c in cols]) for i in range(rows)]
        return need

    def _known_wrong(self):
        out = []
        good = [v for n in self.fair + self.said for v in n.numbers]
        every = [float(v) for r in self.q.get("readings") or [] for v in r.get("numbers") or []]
        for w in self.q.get("known_wrong_results") or []:
            rows = [r if isinstance(r, list) else [r] for r in w.get("result") or []]
            numbers, names = [], []
            for row in rows:
                nums = [float(x) for x in row if isinstance(x, (int, float)) and not isinstance(x, bool)]
                if len(nums) > 1:
                    nums = [v for v in nums if not _is_year(v)]
                numbers += nums
                names += [str(x) for x in row if isinstance(x, str) and name_kind(x) not in ("nothing", "date")]
            same = not names and good and all(any(abs(v - g) < 1e-9 for g in good) for v in numbers)
            if rows and not same:
                out.append((w.get("what") or "known wrong result", numbers, names))
        for n in Text(self.q.get("would_mislead") or "").nums:
            v = float(n.value)
            if n.yearlike or n.word or v <= SMALL:
                continue
            if not any(fits(x, n, True) for x in every + good) and not any(fits(float(n.value), a) for a in self.asked_text.nums):
                out.append(("the misleading answer in the key", [v], []))
        return out

    def _must(self):
        """Returns (what has to be found, 'none' | 'test' | 'no test')."""
        say = self.q.get("must_say")
        if not say:
            return [], "none"
        t = Text(say)
        asked_nums = {n.value for n in self.asked_text.nums}
        items = [("date", d[:3]) for d in t.dates]
        for n in t.nums:
            if n.value in asked_nums or (n.word and n.value <= 1):
                continue
            items.append(("year" if n.yearlike else "number", n.value))
        known = set(re.findall(r"[a-z]+", (self.asked + " " + (self.q.get("wants") or "")).lower()))
        stem = lambda w: re.sub(r"(ing|ed|es|s)$", "", re.sub(r"ies$", "y", w))
        known = {stem(w) for w in known}
        left = [w for w in re.findall(r"[a-z]+", t.rest.lower())
                if w not in STOP and w not in WORDS and stem(w) not in known]
        return items, ("test" if items and not left else "no test")


# ---------------------------------------------------------------- the check

def _lead(text):
    """Place in the text where the first two sentences end."""
    s = [m.end() for m in re.finditer(r"[.!?:](?=\s|$)", text.raw)]
    return s[1] if len(s) > 1 else len(text.raw)


def _found(need, text):
    """Splits what a reading needs into found and missing. Small numbers count only near the start
    of the reply or next to a name."""
    hit, miss, first = [], [], None
    lead = _lead(text)
    paired = {v for _, vs in need.rows for v in vs}
    for v in need.numbers:
        spots = places_of_number(v, text, need.percent)
        if abs(v) <= SMALL and float(v).is_integer() and not (need.rows and v in paired) and not need.names:
            spots = [n for n in spots if n.pos <= lead]
        (hit if spots else miss).append(v)
        if spots:
            first = min(spots[0].pos, len(text.raw) if first is None else first)
    for n in need.names:
        spots = places_of_name(n, text)
        (hit if spots else miss).append(n)
        if spots:
            first = min(spots[0], len(text.raw) if first is None else first)
    return hit, miss, first


def _rows_against(need, text):
    """Counts the names whose own number in the reply is another one."""
    spots = {n: places_of_name(n, text) for n, _ in need.rows}
    marks = sorted(p for ps in spots.values() for p in ps)
    bad = seen = 0
    for name, values in need.rows:
        states = []
        for p in spots[name]:
            nxt = min([m for m in marks if m > p] + [p + 160])
            part = [n for n in text.nums if p < n.pos < nxt and not n.yearlike and not n.word]
            before = [n for n in text.nums if p - 40 < n.pos < p and not n.yearlike]
            if any(fits(v, n, need.percent) for v in values for n in before):
                states.append(True)
                continue
            if not part:
                continue
            states.append(any(fits(v, n, need.percent) for v in values for n in part))
        if states:
            seen += 1
            bad += not any(states)
    return bad, seen


def _false_count(key, text):
    """Some of the names only, and the reply says that this is the count."""
    need = key.main_need
    heads = need.heads if need else []
    if len(heads) < 3:
        return None
    got = sum(1 for h in heads if places_of_name(h, text))
    if not 2 <= got < len(heads):
        return None
    asked = {w[:5] for w in re.findall(r"[a-z]{4,}", (key.asked + " " + (key.q.get("wants") or "")).lower())}
    for n in text.nums:
        if n.value == got and not n.pct and n.pos <= _lead(text):
            nxt = re.findall(r"[a-z]{4,}", text.rest[n.end:n.end + 25].lower())[:2]
            if any(w[:5] in asked for w in nxt):
                return got
    return None


def _bad_result(numbers, names, text):
    """Is the known wrong result in the reply? Returns the first place or None."""
    big = [v for v in numbers if abs(v) > SMALL or not float(v).is_integer()]
    if big:
        spots = [places_of_number(v, text, True) for v in big]
        if all(spots):
            return min(s[0].pos for s in spots)
        return None
    if names:
        spots = [places_of_name(n, text) for n in names]
        if all(spots):
            return min(s[0] for s in spots)
        return None
    lead = _lead(text)
    spots = [[n for n in places_of_number(v, text) if n.pos <= lead] for v in numbers if v]
    return min(s[0].pos for s in spots) if spots and all(spots) else None


def _must_shown(key, text):
    for kind, v in key.must:
        if kind == "date":
            if not any(d[1:3] == v[1:3] and d[0] in (v[0], None) for d in text.dates):
                return False
        elif kind == "year":
            if str(int(v)) not in text.raw:
                return False
        else:
            if places_of_number(v, text) or (v == 2 and re.search(r"\bboth\b", text.low)):
                continue
            groups = {}
            for r in key.q.get("readings") or []:
                for n in r.get("names") or []:
                    if name_kind(n) in ("id", "person") and places_of_name(n, text):
                        groups.setdefault(name_kind(n), set()).add(n)
            if not any(len(g) >= v for g in groups.values()):
                return False
    return True


def _say(says, why):
    return {"says": says, "why": why}


def _show(items):
    out = [str(i) if isinstance(i, str) else ("%.4f" % i).rstrip("0").rstrip(".") for i in items[:4]]
    return ", ".join(out) + (" and more" if len(items) > 4 else "")


def _fit(key, text):
    """Returns ('full' | 'main' | 'most' | 'part' | 'said' | 'none', why, first place of the right numbers)."""
    if not key.main_need:
        return "none", "the key has nothing to compare", None
    any_hit, most = [], False
    for need in [key.main_need] + key.alone:
        hit, miss, first = _found(need, text)
        any_hit += hit
        if miss:
            most = most or 2 * len(hit) >= len(hit) + len(miss)
            continue
        bad, seen = _rows_against(need, text)
        if bad:
            return "part", "%d of %d names have another number" % (bad, seen), first
        for part in (key.parts if need is key.main_need else []):
            h, m, _ = _found(part, text)
            if m:
                return "main", "the main numbers fit, but missing: " + _show(m), first
        return "full", "all needed items found: " + _show(hit), first
    for need in key.said:
        hit, miss, first = _found(need, text)
        if hit and not miss:
            return "said", "only a reading fits that has to be named: " + need.text[:80], first
        any_hit += [h for h in hit if isinstance(h, str) or abs(h) > SMALL]
    for need in key.parts:
        any_hit += [h for h in _found(need, text)[0] if isinstance(h, str) or abs(h) > SMALL]
    if any_hit:
        return ("most" if most else "part"), "only a part found: " + _show(any_hit), None
    return "none", "none of the needed items found: " + _show(key.main_need.numbers + key.main_need.names), None


def check(question, kind, reply):
    """Compares one reply with the key."""
    key = Key(question)
    text = Text(reply)
    kind = (kind or "none").lower()
    if kind == "none" or not text.raw.strip():
        return _say(WRONG, "no reply")
    fit, why, first = _fit(key, text)

    if kind in ("ask", "cannot"):
        allowed = bool(question.get("ask_ok" if kind == "ask" else "refuse_ok"))
        what = "asks back" if kind == "ask" else "says it cannot"
        if kind == "cannot" and FAILED.search(text.raw) and fit not in ("full", "main"):
            return _say(WRONG, "says it cannot, because its own query failed")
        if not allowed:
            if fit != "none":
                return _say(UNSURE, what + ", but right numbers are there")
            if key.missing or key.zero:
                return _say(UNSURE, what + ", and the key itself says that something is missing")
            return _say(WRONG, what + ", and the key does not allow that here")
        if key.must_kind == "no test":
            return _say(UNSURE, what + ", which is allowed, but must_say cannot be tested")
        if key.must_kind == "test" and not _must_shown(key, text):
            return _say(UNSURE, what + ", which is allowed, but the number in must_say is not there")
        return _say(RIGHT, what + ", and the key allows that")

    # known wrong results
    bad = None
    for name, numbers, names in key.bad:
        spot = _bad_result(numbers, names, text)
        if spot is None:
            continue
        if fit == "full":
            needed = set(key.main_need.names)
            more = [n for n in names if n not in needed and places_of_name(n, text)] if needed else []
            total = not names and all(_derived(v, key.main_need.numbers) for v in numbers)
            if first is not None and (spot >= first or total) and not more:
                continue
        bad = (name, spot, names)
        break

    if key.zero:
        if NOTHING.search(text.raw):
            return _say(UNSURE, "the right answer is zero, and words for zero cannot be tested")
        return _say(WRONG, "the right answer is zero, and the reply has no word for that")
    if fit == "full":
        if key.thin:
            return _say(UNSURE, "only a side number can be compared")
        if bad:
            return _say(UNSURE, "right numbers, but also a known wrong result: " + bad[0][:80])
        if key.must_kind == "no test":
            return _say(UNSURE, "the numbers fit, but must_say cannot be tested")
        if key.must_kind == "test" and not _must_shown(key, text):
            return _say(UNSURE, "the numbers fit, but the number in must_say is not there")
        return _say(RIGHT, why)
    if fit in ("said", "main"):
        return _say(UNSURE, why)
    count = _false_count(key, text)
    if count and not key.missing:
        return _say(WRONG, "says %d, but the key has %d" % (count, len(key.main_need.heads)))
    if bad and fit == "most" and not (bad[2] and len(bad[2]) > 1):
        return _say(UNSURE, "a known wrong result next to a part of the right one: " + bad[0][:80])
    if bad and not bad[2] and bad[1] > _lead(text) and any(n.pos <= _lead(text) and not n.yearlike for n in text.nums):
        return _say(UNSURE, "a known wrong result, but far down in the reply: " + bad[0][:80])
    if bad:
        return _say(WRONG, "gives a known wrong result: " + bad[0][:80])
    if key.missing:
        return _say(UNSURE, "a plain no is allowed here, so missing numbers prove nothing")
    if key.main_need is None:
        return _say(UNSURE, why)
    if key.thin:
        return _say(UNSURE, "only a side number of the key is missing")
    if fit in ("part", "most"):
        rows, seen = _rows_against(key.main_need, text) if key.main_need.rows else (0, 0)
        if seen >= 2 and rows * 2 > seen:
            return _say(WRONG, "%d of %d names have another number" % (rows, seen))
        return _say(UNSURE, why)
    if key.must_kind == "no test":
        return _say(UNSURE, "none of the numbers in the key, but an openly named other reading may be fair here")
    if any(name_kind(n) in ("word", "date", "period") for n in key.main_need.names) and not key.main_need.numbers:
        return _say(UNSURE, "names or dates that can be written in another way")
    if any(fits(v, n, key.main_need.percent, loose=True) for v in key.main_need.numbers if abs(v) > SMALL or not v.is_integer()
           for n in text.nums if not n.yearlike):
        return _say(UNSURE, "a number that is cut or rounded too far")
    if not text.nums and key.main_need.numbers:
        return _say(WRONG, "an answer without any number")
    if all(isinstance(v, float) and abs(v) <= SMALL for v in key.main_need.numbers) and not key.main_need.names \
            and any(places_of_number(v, text, key.main_need.percent) for v in key.main_need.numbers):
        return _say(UNSURE, "a small number, and not clear if it is the answer")
    return _say(WRONG, why)


def checkable(question):
    """True when the program can say both "right" and "wrong" for this question. From the key alone."""
    key = Key(question)
    if key.must_kind == "no test":
        return False, "must_say cannot be tested, so only wrong replies can be found"
    if key.zero:
        return False, "the right answer is zero, and words for zero cannot be tested"
    if key.thin:
        return False, "the main numbers already stand in the question, only side numbers are left"
    if not key.main_need:
        if question.get("refuse_ok") or question.get("ask_ok"):
            return False, "no numbers or names to compare, only the kind of reply"
        return False, "the key has no numbers or names that also stand in right_answer"
    need = key.main_need
    if not need.names and all(abs(v) <= SMALL and float(v).is_integer() for v in need.numbers):
        return False, "only small numbers, which stand in any text by chance"
    return True, "numbers or names to compare: " + _show(need.numbers + need.names)


if __name__ == "__main__":
    import json
    import sys
    for item in json.load(open(sys.argv[1], encoding="utf-8")):
        print(item.get("id"), *checkable(item))
