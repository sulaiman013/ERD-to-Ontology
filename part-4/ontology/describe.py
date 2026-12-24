"""Writes the two pages that the AI reads: ../context/ontology.md and ../context/plain.md

The first half says how to ask. The second half is made from insurance.ttl, rules.ttl or plain.ttl,
so that the page can never say something else than the ontology.
"""
import re
from pathlib import Path

import rdflib
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS, SH

HERE = Path(__file__).parent
CONTEXT = HERE / "../context"

HOW_TO_ASK = """# How to ask this graph

The data is a graph: a long list of facts, each with a thing, a property and a value. Ask in SPARQL 1.1, with SELECT or ASK.

- Names begin with a colon, for example `:Policy`. The prefixes `:` `rdf:` `rdfs:` `owl:` `xsd:` are set, so write no PREFIX lines. There is only one graph: no FROM, GRAPH or SERVICE.
- Every thing has an address, for example `:Policy-12`. In the answer, show its number or its name.
- Two things can have the same name. Group by the thing itself, and show the name beside it: `GROUP BY ?person ?firstName ?lastName`.
- A fact that is missing is not there, and then the whole row is gone. Use OPTIONAL to keep the row, and `COALESCE(?x, 0)` for a number.
- Do not count money twice. {year} has one premium, but it can have several claims, and a claim can have several amounts. If one pattern walks to all of them, the premium is repeated. Calculate each sum in a subquery of its own. Never use SUM(DISTINCT ...), which loses equal amounts.
- Days are dates: `"2023-06-30"^^xsd:date`. Use `YEAR(?day)`, `MONTH(?day)`, and `:daysBetween(?from, ?to)` for a number of days.
- Policy numbers and claim numbers are text, so write them in quotes.
- To group by a calculation, name it there: `GROUP BY (YEAR(?day) AS ?year)`.
- To get the latest of several: `FILTER NOT EXISTS {{ ... FILTER (?otherDay > ?day) }}`.
- `:a/:b` walks two steps, `^:a` walks backwards, `:a+` walks one or more steps. For "one or the other" write UNION, not `|`, which counts equal values only once here.
- At most 30 seconds and 200,000 rows.

"""

EXAMPLES = """## Example 1: the five claims that were opened last, with the catastrophe if there is one

```sparql
SELECT ?number ?opened ?catastrophe
WHERE {
  ?claim :claimNumber ?number ; :claimOpenDate ?opened .
  OPTIONAL { ?claim :hasCatastrophe/:catastropheName ?catastrophe }
}
ORDER BY DESC(?opened) ?number
LIMIT 5
```

## Example 2: premium, total loss and loss ratio by city, for the coverage years of 2022

```sparql
SELECT ?cityName ?premium (COALESCE(?loss, 0) AS ?totalLoss) (COALESCE(?loss, 0) / ?premium AS ?lossRatio)
WHERE {
  ?city a :City ; :cityName ?cityName .
  { SELECT ?city (SUM(?amount) AS ?premium)
    WHERE { ?year :calendarYear 2022 ; :hasPremiumAmount/:premiumAmount ?amount ; :hasInsuredObject/:locatedIn ?city }
    GROUP BY ?city }
  OPTIONAL {
    SELECT ?city (SUM(?amount) AS ?loss)
    WHERE { ?year :calendarYear 2022 ; :hasClaim/:hasClaimAmount/:claimAmount ?amount ; :hasInsuredObject/:locatedIn ?city }
    GROUP BY ?city }
}
ORDER BY DESC(?premium)
```

## Example 3: how many claims are about weather, for each kind of it

```sparql
SELECT ?kind (COUNT(?claim) AS ?claims)
WHERE { ?claim :hasCatastrophe ?catastrophe . ?catastrophe a :Weather ; :catastropheName ?kind }
GROUP BY ?kind
```

"""

PLAIN_EXAMPLES = """## Example 1: the five claims that were opened last, with the catastrophe if there is one

```sparql
SELECT ?number ?opened ?catastrophe
WHERE {
  ?claim :claimNumber ?number ; :claimOpenDate ?opened .
  OPTIONAL { ?claim :hasCatastrophe/:catastropheName ?catastrophe }
}
ORDER BY DESC(?opened) ?number
LIMIT 5
```

## Example 2: premiums and loss payments by city, for the policy coverage details that start in 2022

```sparql
SELECT ?city ?premium (COALESCE(?paid, 0) AS ?lossPayments)
WHERE {
  { SELECT ?city (SUM(?amount) AS ?premium)
    WHERE {
      ?detail :policyCoverageEffectiveDate ?day ; :hasPremiumAmount/:premiumAmount ?amount ; :hasInsurableObject/:hasLocation/:city ?city .
      FILTER (YEAR(?day) = 2022) }
    GROUP BY ?city }
  OPTIONAL {
    SELECT ?city (SUM(?amount) AS ?paid)
    WHERE {
      ?detail :policyCoverageEffectiveDate ?day ; :hasClaim/:hasLossPayment/:lossPaymentAmount ?amount ; :hasInsurableObject/:hasLocation/:city ?city .
      FILTER (YEAR(?day) = 2022) }
    GROUP BY ?city }
}
ORDER BY DESC(?premium)
```

## Example 3: how many claims there are for each catastrophe

```sparql
SELECT ?name (COUNT(?claim) AS ?claims)
WHERE { ?claim :hasCatastrophe/:catastropheName ?name }
GROUP BY ?name
```

"""


class Ontology:
    def __init__(self, file):
        self.text = (HERE / file).read_text(encoding="utf-8")
        self.graph = rdflib.Graph().parse(data=self.text, format="turtle")
        self.base = str(next(self.graph.subjects(RDF.type, OWL.Ontology)))

    def name(self, node):
        """How a class, property or type of value is written on the page."""
        if node is None:
            return None
        if isinstance(node, rdflib.BNode):
            return " or ".join(self.name(part) for part in Collection(self.graph, self.graph.value(node, OWL.unionOf)))
        kind = str(node).split("#")[-1]
        return {"string": "text", "integer": "whole number", "decimal": "money"}.get(kind) or (
            kind if "#" in node else ":" + str(node).removeprefix(self.base))

    def sentences(self, node):
        """The comments, in the order in which they stand in the file."""
        return " ".join(sorted((str(c) for c in self.graph.objects(node, RDFS.comment)), key=self.text.index))

    def kinds(self, node, relation):
        return " and ".join(sorted(self.name(o) for o in self.graph.objects(node, relation)))

    def ends(self, node):
        """From where to where a property goes. Read from the other end or along the chain if it is not said directly."""
        start, end = min(self.graph.objects(node, RDFS.domain), default=None), self.graph.value(node, RDFS.range)
        for parent in self.graph.objects(node, RDFS.subPropertyOf):
            start = start or self.graph.value(parent, RDFS.domain)
            end = end or self.graph.value(parent, RDFS.range)
        other = self.graph.value(node, OWL.inverseOf)
        chain = self.graph.value(node, OWL.propertyChainAxiom)
        if other:
            end, start = self.ends(other)
        elif chain:
            steps = list(Collection(self.graph, chain))
            start, end = self.ends(steps[0])[0], self.ends(steps[-1])[1]
        return start, end

    def line(self, name):
        """One class or property, with everything the ontology says about it."""
        node = rdflib.URIRef(self.base + name)
        types = set(self.graph.objects(node, RDF.type))
        notes = []
        if OWL.Class in types:
            if self.kinds(node, RDFS.subClassOf):
                notes.append("a kind of " + self.kinds(node, RDFS.subClassOf))
            for same in self.graph.objects(node, OWL.equivalentClass):
                if not isinstance(same, rdflib.BNode):
                    notes.append("the same as " + self.name(same))
        elif types & {OWL.ObjectProperty, OWL.DatatypeProperty}:
            start, end = self.ends(node)
            if start is not None or end is not None:
                notes.append(f"{self.name(start) or 'anything'} -> {self.name(end) or 'anything'}")
            if self.graph.value(node, OWL.inverseOf):
                notes.append(f"{self.name(self.graph.value(node, OWL.inverseOf))} from the other end")
            if self.graph.value(node, OWL.propertyChainAxiom):
                steps = Collection(self.graph, self.graph.value(node, OWL.propertyChainAxiom))
                notes.append("follows from " + "/".join(self.name(step) for step in steps))
            if OWL.TransitiveProperty in types:
                notes.append("over any number of steps")
            if OWL.SymmetricProperty in types:
                notes.append("in both directions")
            if self.kinds(node, RDFS.subPropertyOf):
                notes.append("a kind of " + self.kinds(node, RDFS.subPropertyOf))
        note = f" ({'; '.join(notes)})" if notes else ""
        return f"- `:{name}`{note} {self.sentences(node)}".rstrip()


def ontology_page():
    ontology = Ontology("insurance.ttl")
    page = [HOW_TO_ASK.format(year="A coverage year"), EXAMPLES,
            "# What the words mean\n\n",
            "This is the ontology. What follows from it is already in the graph, so ask for it directly: "
            "for example `:sold`, `:Agent`, `:Storm`, `:insures`, or `:locatedIn` for a state.\n\n",
            ontology.sentences(rdflib.URIRef(ontology.base)) + "\n"]
    for block in re.split(r"#{65}\n#  ", ontology.text)[1:]:
        title = block.split("\n")[0].split(":")[0]
        names = re.findall(r"^:(\w+) a ", block, re.M)
        if names:
            page.append(f"\n## {title}\n\n" + "\n".join(ontology.line(name) for name in names) + "\n")
    rules = Ontology("insurance.ttl")
    rules.text = (HERE / "rules.ttl").read_text(encoding="utf-8")
    rules.graph.parse(data=rules.text, format="turtle")
    page.append("\n## The rules for a claim\n\n")
    for name in re.findall(r"^:(\w+) a sh:NodeShape", rules.text, re.M):
        page.append(f"- `:{name}` {rules.sentences(rdflib.URIRef(rules.base + name))}\n")
    return "".join(page)


def plain_page():
    ontology = Ontology("plain.ttl")
    page = [HOW_TO_ASK.format(year="A policy coverage detail"), PLAIN_EXAMPLES, "# What is in the graph\n"]
    for title, kind in (("Classes", "Class"), ("Relationships", "ObjectProperty"), ("Data fields", "DatatypeProperty")):
        names = re.findall(rf"^:(\w+) a owl:{kind}", ontology.text, re.M)
        page.append(f"\n## {title}\n\n" + "\n".join(ontology.line(name) for name in names) + "\n")
    return "".join(page)


if __name__ == "__main__":
    for file, text in (("ontology.md", ontology_page()), ("plain.md", plain_page())):
        (CONTEXT / file).write_text(text, encoding="utf-8", newline="\n")
        print(f"{file}: {len(text):,} characters")
