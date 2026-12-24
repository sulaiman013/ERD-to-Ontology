"""Three records and one rule. owlrl, a reasoner, ignores the last item of the rule: the birth date."""
from importlib.metadata import version
import owlrl
from rdflib import OWL, Graph, Namespace

PEOPLE = {1: ("Ann", "Lee", "1970-03-12"), 2: ("Ann", "Lee", "1970-03-12"), 3: ("Ann", "Lee", "1985-07-30")}
E = Namespace("http://example.org/")

facts = "@prefix : <http://example.org/> . @prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
facts += ":Person a owl:Class ; owl:hasKey ( :firstName :lastName :birthDate ) .\n"
for n, (first, last, born) in PEOPLE.items():
    facts += f':record{n} a :Person ; :firstName "{first}" ; :lastName "{last}" ; :birthDate "{born}" .\n'

graph = Graph().parse(data=facts, format="turtle")
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(graph)

print("The rule: same first name, last name and birth date, same person.\n")
for n, (first, last, born) in PEOPLE.items():
    print(f"  record {n}   {first} {last}, born {born}")
print(f"\n{'':26}{'by the rule':14}owlrl {version('owlrl')} says")
for a, b in ((1, 2), (1, 3)):
    rule, found = PEOPLE[a] == PEOPLE[b], (E[f"record{a}"], OWL.sameAs, E[f"record{b}"]) in graph
    print(f"  {a} and {b}: same person?   {'yes' if rule else 'no':14}{'yes' if found else 'no'}")
