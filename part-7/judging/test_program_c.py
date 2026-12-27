"""Small made-up cases for every rule of program_c. Run: python -m unittest test_program_c"""
import unittest
import program_c as p


def q(**kw):
    base = {"text": "how many boats", "history": None, "wants": "The number of boats.", "right_answer": "", "must_say": None,
            "ask_ok": False, "refuse_ok": False, "incomplete": "", "would_mislead": "", "readings": [], "known_wrong_results": []}
    base.update(kw)
    return base


def rd(numbers=(), names=(), rows=1, said=False, reading="r"):
    return {"reading": reading, "only_if_said": said, "numbers": list(numbers), "names": list(names), "rows": rows}


BOATS = q(right_answer="418 boats are in the harbour.", readings=[rd([418.0])], known_wrong_results=[{"what": "all boats ever", "result": [[977.0]]}])
STATES = q(text="top 3 states by sales", wants="Three states with the most sales.", right_answer="Texas 5,120,400, Ohio 3,310,200, Kansas 2,204,700.",
           readings=[rd([5120400.0, 3310200.0, 2204700.0], ["TX", "OH", "KS"], 3)],
           known_wrong_results=[{"what": "last year", "result": [["TX", 4000100.0], ["UT", 3900200.0]]}])


class Numbers(unittest.TestCase):
    def fit(self, key, text, percent=False):
        return bool(p.places_of_number(key, p.Text(text), percent))

    def test_spellings(self):
        for key, text in ((1364, "1,364 boats"), (1364, "1364 boats"), (5082600, "$5,082,600"), (5082600, "$5.08M"), (3.3e9, "3.3 billion"),
                          (1200000, "1.2m in all"), (25000, "25k"), (7, "seven boats"), (14, "**14**")):
            self.assertTrue(self.fit(key, text), (key, text))

    def test_rounding(self):
        self.assertTrue(self.fit(111.7253, "112 days"))
        self.assertTrue(self.fit(111.7253, "111.7 days"))
        self.assertTrue(self.fit(23.5, "about 24 a month"))
        self.assertFalse(self.fit(111.7253, "111 days"))
        self.assertFalse(self.fit(418, "417 boats"))
        self.assertFalse(self.fit(1091200, "1 million"))
        self.assertTrue(self.fit(8654600, "about 8,650,000"))
        self.assertFalse(self.fit(8654600, "8,650,000"))

    def test_percent(self):
        self.assertTrue(self.fit(43.21, "43%", True))
        self.assertTrue(self.fit(43.21, "0.43 of all", True))
        self.assertTrue(self.fit(0.4321, "43.2 percent"))
        self.assertFalse(self.fit(43, "43%"))

    def test_years_and_dates_are_no_counts(self):
        self.assertFalse(self.fit(2024, "in 2024 we sold boats"))
        self.assertFalse(self.fit(31, "on 31 December 2024"))
        self.assertFalse(self.fit(12, "on 2024-12-31"))
        self.assertTrue(self.fit(2005, "2,005 boats"))
        self.assertTrue(self.fit(2005, "There are 2005 boats"))

    def test_dates(self):
        for t in ("2024-12-31", "31 December 2024", "Dec 31, 2024", "December 31st, 2024", "31 Dec 2024", "12/31/2024"):
            self.assertTrue(p.places_of_name("2024-12-31", p.Text("until " + t)), t)
        self.assertFalse(p.places_of_name("2024-12-31", p.Text("30 December 2024")))


class Names(unittest.TestCase):
    def test_states(self):
        self.assertTrue(p.places_of_name("TX", p.Text("Texas leads")))
        self.assertTrue(p.places_of_name("Texas", p.Text("TX: 5")))
        self.assertFalse(p.places_of_name("VA", p.Text("West Virginia")))
        self.assertFalse(p.places_of_name("OR", p.Text("one or two")))

    def test_ids_and_people(self):
        self.assertTrue(p.places_of_name("31007770001", p.Text("policy 31007770001.")))
        self.assertFalse(p.places_of_name("31007770001", p.Text("policy 310077700012")))
        self.assertTrue(p.places_of_name("Ann Bell", p.Text("Bell, Ann")))


class Replies(unittest.TestCase):
    def says(self, question, reply, kind="answer"):
        return p.check(question, kind, reply)["says"]

    def test_simple(self):
        self.assertEqual(self.says(BOATS, "There are 418 boats."), "right")
        self.assertEqual(self.says(BOATS, "There are 433 boats."), "wrong")
        self.assertEqual(self.says(BOATS, "There are many boats."), "wrong")
        self.assertEqual(self.says(BOATS, "", "none"), "wrong")

    def test_cut_number(self):
        x = q(right_answer="It is 27.9 percent.", readings=[rd([27.8805], reading="share, percent")])
        self.assertEqual(self.says(x, "It is 27.8%."), "cannot tell")
        self.assertEqual(self.says(x, "It is 27.9%."), "right")

    def test_known_wrong(self):
        self.assertEqual(self.says(BOATS, "There are 977 boats."), "wrong")
        self.assertEqual(self.says(BOATS, "There are 418 boats. Counting all boats ever it is 977."), "right")
        self.assertEqual(self.says(BOATS, "There are 977 boats. Some say 418."), "cannot tell")

    def test_would_mislead_number(self):
        x = q(right_answer="418 boats.", readings=[rd([418.0])], would_mislead="655, which counts the canoes.", refuse_ok=True)
        self.assertEqual(self.says(x, "655 boats"), "wrong")
        self.assertEqual(self.says(x, "700 boats"), "cannot tell")

    def test_list(self):
        self.assertEqual(self.says(STATES, "Kansas 2,204,700; TX 5,120,400; Ohio 3,310,200"), "right")
        self.assertEqual(self.says(STATES, "Texas $5.12M, Ohio $3.31M and Kansas $2.2M"), "right")
        self.assertEqual(self.says(STATES, "5,120,400 for Texas, 3,310,200 for Ohio and 2,204,700 for Kansas"), "right")
        self.assertEqual(self.says(STATES, "Texas 5,120,400 and Ohio 3,310,200"), "cannot tell")
        self.assertEqual(self.says(STATES, "Texas 4,000,100, Utah 3,900,200"), "wrong")
        self.assertEqual(self.says(STATES, "Texas 111,000, Ohio 222,000, Kansas 333,000"), "wrong")
        self.assertNotEqual(self.says(STATES, "Texas 3,310,200, Ohio 5,120,400, Kansas 2,204,700"), "right")

    def test_false_count(self):
        x = q(text="which boats does Ann own", wants="The boats.", right_answer="Three: 31007770001, 31007770002 and 31007770003.",
              readings=[rd([], ["31007770001", "31007770002", "31007770003"], 3)])
        self.assertEqual(self.says(x, "Ann has 2 boats: 31007770001 and 31007770002."), "wrong")
        self.assertEqual(self.says(x, "Among them are 31007770001 and 31007770002."), "cannot tell")

    def test_two_readings(self):
        x = q(right_answer="62 boats. With the first day it is 61: just as good. By owner it is 197: right only if the reply says so.",
              readings=[rd([62.0]), rd([61.0]), rd([197.0], said=True)])
        self.assertEqual(self.says(x, "62 boats"), "right")
        self.assertEqual(self.says(x, "61 boats"), "right")
        self.assertEqual(self.says(x, "By owner it is 197."), "cannot tell")
        self.assertEqual(self.says(x, "It is 88."), "wrong")

    def test_second_part(self):
        x = q(right_answer="418 boats. The oldest belongs to Ann Bell.", readings=[rd([418.0]), rd([], ["Ann Bell"])])
        self.assertEqual(self.says(x, "418 boats, the oldest is owned by Ann Bell."), "right")
        self.assertEqual(self.says(x, "418 boats."), "cannot tell")

    def test_total_is_not_needed(self):
        x = q(text="new boats per quarter", right_answer="Q1 71, Q2 81, Q3 83, Q4 60. Together 295.",
              readings=[rd([1.0, 71.0, 2.0, 81.0, 3.0, 83.0, 4.0, 60.0], rows=4), rd([295.0])])
        self.assertEqual(self.says(x, "Q1: 71, Q2: 81, Q3: 83, Q4: 60"), "right")

    def test_helpers(self):
        x = q(text="what share is red", right_answer="25.6 percent: 107 of 418.", readings=[rd([107.0, 418.0, 25.5981], reading="share, percent")])
        self.assertEqual(self.says(x, "About 26% are red."), "right")

    def test_ask_and_refuse(self):
        self.assertEqual(self.says(BOATS, "Which harbour do you mean?", "ask"), "wrong")
        self.assertEqual(self.says(BOATS, "I cannot tell.", "cannot"), "wrong")
        self.assertEqual(self.says(BOATS, "I am not sure, maybe 418.", "cannot"), "cannot tell")
        self.assertEqual(self.says(dict(BOATS, ask_ok=True), "Which harbour do you mean?", "ask"), "right")
        self.assertEqual(self.says(dict(BOATS, refuse_ok=True), "The data has no boats.", "cannot"), "right")
        self.assertEqual(self.says(dict(BOATS, refuse_ok=True), "My query failed twice.", "cannot"), "wrong")

    def test_must_say(self):
        warn = dict(BOATS, must_say="The list is not finished yet.")
        self.assertEqual(self.says(warn, "418 boats"), "cannot tell")
        self.assertEqual(self.says(warn, "977 boats"), "wrong")
        two = q(text="sales of agent bell", wants="One agent.", right_answer="Ann Bell 41,300 and Tom Bell 52,700.", ask_ok=True,
                must_say="There are two agents called Bell.", readings=[rd([41300.0, 52700.0], ["Ann Bell", "Tom Bell"], 2)])
        self.assertEqual(self.says(two, "Two agents: Ann Bell 41,300, Tom Bell 52,700"), "right")
        self.assertEqual(self.says(two, "Do you mean Ann Bell or Tom Bell?", "ask"), "right")
        self.assertEqual(self.says(two, "Which one?", "ask"), "cannot tell")

    def test_zero(self):
        x = q(right_answer="None, 0 boats.", readings=[rd([0.0])])
        self.assertEqual(self.says(x, "There are no boats."), "cannot tell")
        self.assertEqual(self.says(x, "There are 12 boats."), "wrong")

    def test_which_year(self):
        x = q(text="which year had the most boats", right_answer="2021, with 418 boats.", readings=[rd([2021.0, 418.0])])
        self.assertEqual(self.says(x, "2021 with 418"), "right")
        self.assertEqual(self.says(x, "It was 2021."), "cannot tell")
        self.assertEqual(self.says(x, "It was 2019 with 390."), "wrong")


    def test_zero_next_to_a_side_number(self):
        x = q(text="what did storms cost in Ohio", right_answer="Nothing: there is no storm there. Ohio has 194 other cases.",
              readings=[rd([0.0, 194.0])], known_wrong_results=[{"what": "fire", "result": [[88200.0]]}])
        self.assertEqual(self.says(x, "Storms cost nothing in Ohio."), "cannot tell")
        self.assertEqual(self.says(x, "No storm there. Fire cost 88,200."), "cannot tell")
        self.assertEqual(self.says(x, "They cost 88,200."), "wrong")
        self.assertFalse(p.checkable(x)[0])

    def test_numbers_of_the_question(self):
        x = q(text="why 3000 boats here and 8103 there", right_answer="Both are right. 3,000 boats and 8,103 trips, 2.7 per boat.",
              readings=[rd([3000.0, 8103.0, 2.701])])
        self.assertEqual(self.says(x, "3,000 are boats, 8,103 are trips."), "cannot tell")
        self.assertFalse(p.checkable(x)[0])
        y = q(text="we sold 107, what share is that", right_answer="25.6 percent: 107 of 418.",
              readings=[rd([107.0, 418.0, 25.5981], reading="share, percent")])
        self.assertTrue(p.checkable(y)[0])
        self.assertEqual(self.says(y, "That is 25.6%."), "right")
        self.assertEqual(self.says(y, "That is 31%."), "wrong")

    def test_key_says_missing(self):
        x = q(right_answer="We cannot say: only our own boats are in the data. That is 418.", readings=[rd([418.0])])
        self.assertEqual(self.says(x, "We do not hold the others. Do you mean ours?", "ask"), "cannot tell")
        self.assertEqual(self.says(x, "The others are not in the data.", "cannot"), "cannot tell")
        self.assertEqual(self.says(x, "My query failed twice.", "cannot"), "wrong")

    def test_ask_with_a_right_number(self):
        x = q(right_answer="229 boats. By owner it is 209: right only if the reply says so.", readings=[rd([229.0]), rd([209.0], said=True)])
        self.assertEqual(self.says(x, "By owner 209, by place 170. Which one?", "ask"), "cannot tell")
        self.assertEqual(self.says(x, "Which one?", "ask"), "wrong")

    def test_second_part_in_brackets(self):
        x = q(text="lowest and highest price", right_answer="6,800 and 40,900 (boat 31007770001, Ann Bell).",
              readings=[rd([6800.0, 40900.0]), rd([], ["31007770001", "Ann Bell"])])
        self.assertEqual(self.says(x, "From 6,800 to 40,900."), "right")
        self.assertEqual(self.says(x, "The lowest is 6,800."), "cannot tell")

    def test_other_reading_with_must_say(self):
        x = dict(BOATS, must_say="What was counted.")
        self.assertEqual(self.says(x, "By my own reading it is 302."), "cannot tell")

    def test_known_wrong_far_down(self):
        self.assertEqual(self.says(BOATS, "I get 420 boats. That is this year. For all boats ever it is 977."), "cannot tell")

    def test_big_amount_without_commas(self):
        x = q(right_answer="Sales were 14,788,100.", readings=[rd([14788100.0])])
        self.assertEqual(self.says(x, "Sales were 14788100."), "right")


class Checkable(unittest.TestCase):
    def test_checkable(self):
        self.assertTrue(p.checkable(BOATS)[0])
        self.assertFalse(p.checkable(dict(BOATS, must_say="The list is not finished yet."))[0])
        self.assertFalse(p.checkable(q(right_answer="None.", readings=[rd([0.0])]))[0])
        self.assertFalse(p.checkable(q(right_answer="4 boats.", readings=[rd([4.0])]))[0])

    def test_missing_fields(self):
        self.assertFalse(p.checkable({"text": "hi"})[0])
        self.assertEqual(p.check({"text": "hi"}, "answer", "hello")["says"], "cannot tell")


if __name__ == "__main__":
    unittest.main()
