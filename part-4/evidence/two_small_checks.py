"""Two claims from ontology/NOTES.md, each with a handful of facts."""
import owlrl, pyoxigraph as ox
from rdflib import Graph, OWL, Namespace
E = Namespace("http://e/")
head = "@prefix : <http://e/> . @prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
people = """:Person a owl:Class ; owl:hasKey ( :first :last :born ) . :first a owl:DatatypeProperty . :last a owl:DatatypeProperty . :born a owl:DatatypeProperty .
:a a :Person ; :first "Ann" ; :last "Lee" ; :born "1970" . :b a :Person ; :first "Ann" ; :last "Lee" ; :born "1970" . :c a :Person ; :first "Ann" ; :last "Lee" ; :born "1985" ."""
g = Graph().parse(data=head + people, format="turtle")
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
print("1. owlrl", owlrl.__version__ if hasattr(owlrl, "__version__") else "", "key = first, last, born")
print("   a same as b (should be yes):", (E.a, OWL.sameAs, E.b) in g, "| a same as c, born in another year (should be no):", (E.a, OWL.sameAs, E.c) in g)
s = ox.Store()
s.load((head + ":claim :paid :p1, :p2 . :claim :reserve :r1 . :p1 :amount 100 . :p2 :amount 100 . :r1 :amount 50 .").encode(), format=ox.RdfFormat.TURTLE)
q = lambda p: [str(r["s"].value) for r in s.query("PREFIX : <http://e/> SELECT (SUM(?a) AS ?s) WHERE { " + p + " }")][0]
print("2. oxigraph", ox.__version__, "amounts 100, 100 and 50, so 250")
print("   :claim (:paid|:reserve)/:amount ?a  ", q(":claim (:paid|:reserve)/:amount ?a"))
print("   :claim (:paid|:reserve) ?x . ?x :amount ?a ", q(":claim (:paid|:reserve) ?x . ?x :amount ?a"))
print("   with UNION ", q("{ :claim :paid ?x } UNION { :claim :reserve ?x } ?x :amount ?a"), "| rdflib for the first query:",
      [str(r[0]) for r in Graph().parse(data=head + ":claim :paid :p1, :p2 . :claim :reserve :r1 . :p1 :amount 100 . :p2 :amount 100 . :r1 :amount 50 .", format="turtle").query("PREFIX : <http://e/> SELECT (SUM(?a) AS ?s) WHERE { :claim (:paid|:reserve)/:amount ?a }")])
PATH = ":claim (:paid/:amount|:reserve/:amount) ?a"
print("   ", PATH, " oxigraph", q(PATH), "| rdflib", [str(r[0]) for r in Graph().parse(data=head + ":claim :paid :p1, :p2 . :claim :reserve :r1 . :p1 :amount 100 . :p2 :amount 100 . :r1 :amount 50 .", format="turtle").query("PREFIX : <http://e/> SELECT (SUM(?a) AS ?s) WHERE { " + PATH + " }")], " <- here oxigraph loses one of the two equal amounts")
