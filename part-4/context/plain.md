# How to ask this graph

The data is a graph: a long list of facts, each with a thing, a property and a value. Ask in SPARQL 1.1, with SELECT or ASK.

- Names begin with a colon, for example `:Policy`. The prefixes `:` `rdf:` `rdfs:` `owl:` `xsd:` are set, so write no PREFIX lines. There is only one graph: no FROM, GRAPH or SERVICE.
- Every thing has an address, for example `:Policy-12`. In the answer, show its number or its name.
- Two things can have the same name. Group by the thing itself, and show the name beside it: `GROUP BY ?person ?firstName ?lastName`.
- A fact that is missing is not there, and then the whole row is gone. Use OPTIONAL to keep the row, and `COALESCE(?x, 0)` for a number.
- Do not count money twice. A policy coverage detail has one premium, but it can have several claims, and a claim can have several amounts. If one pattern walks to all of them, the premium is repeated. Calculate each sum in a subquery of its own. Never use SUM(DISTINCT ...), which loses equal amounts.
- Days are dates: `"2023-06-30"^^xsd:date`. Use `YEAR(?day)`, `MONTH(?day)`, and `:daysBetween(?from, ?to)` for a number of days.
- Policy numbers and claim numbers are text, so write them in quotes.
- To group by a calculation, name it there: `GROUP BY (YEAR(?day) AS ?year)`.
- To get the latest of several: `FILTER NOT EXISTS { ... FILTER (?otherDay > ?day) }`.
- `:a/:b` walks two steps, `^:a` walks backwards, `:a+` walks one or more steps. For "one or the other" write UNION, not `|`, which counts equal values only once here.
- At most 30 seconds and 200,000 rows.

## Example 1: the five claims that were opened last, with the catastrophe if there is one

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

# What is in the graph

## Classes

- `:Agent`
- `:PolicyHolder`
- `:Policy`
- `:PolicyCoverageDetail`
- `:Premium`
- `:PolicyAmount`
- `:Claim`
- `:LossPayment`
- `:LossReserve`
- `:ExpensePayment`
- `:ExpenseReserve`
- `:Occurrence`
- `:Catastrophe`
- `:InsurableObject`
- `:Location`

## Relationships

- `:soldByAgent` (:Policy -> :Agent)
- `:hasPolicyHolder` (:Policy -> :PolicyHolder)
- `:hasPolicyCoverageDetail` (:Policy -> :PolicyCoverageDetail)
- `:hasPolicy` (:PolicyCoverageDetail -> :Policy)
- `:hasPremiumAmount` (:PolicyCoverageDetail -> :Premium)
- `:hasPolicyAmount` (:PolicyCoverageDetail -> :PolicyAmount)
- `:hasInsurableObject` (:PolicyCoverageDetail -> :InsurableObject)
- `:hasClaim` (:PolicyCoverageDetail -> :Claim)
- `:against` (:Claim -> :PolicyCoverageDetail)
- `:hasLossPayment` (:Claim -> :LossPayment)
- `:hasLossReserve` (:Claim -> :LossReserve)
- `:hasExpensePayment` (:Claim -> :ExpensePayment)
- `:hasExpenseReserve` (:Claim -> :ExpenseReserve)
- `:hasCatastrophe` (:Claim -> :Catastrophe)
- `:hasOccurrence` (:Claim -> :Occurrence)
- `:involvesInsurableObject` (:Claim -> :InsurableObject)
- `:hasLocation` (:InsurableObject or :Occurrence -> :Location)

## Data fields

- `:agentId` (:Agent -> whole number)
- `:policyHolderId` (:PolicyHolder -> whole number)
- `:firstName` (:Agent or :PolicyHolder -> text)
- `:middleName` (:Agent or :PolicyHolder -> text)
- `:lastName` (:Agent or :PolicyHolder -> text)
- `:birthDate` (:Agent or :PolicyHolder -> date)
- `:policyNumber` (:Policy -> text)
- `:policyEffectiveDate` (:Policy -> date)
- `:policyExpirationDate` (:Policy -> date)
- `:policyCoverageDetailId` (:PolicyCoverageDetail -> whole number)
- `:policyCoverageEffectiveDate` (:PolicyCoverageDetail -> date)
- `:policyCoverageExpirationDate` (:PolicyCoverageDetail -> date)
- `:premiumAmount` (:Premium -> money)
- `:premiumAmountMonthly` (:Premium -> money)
- `:premiumPeriod` (:Premium -> text)
- `:policyAmount` (:PolicyAmount -> money)
- `:claimNumber` (:Claim -> text)
- `:claimOpenDate` (:Claim -> date)
- `:claimCloseDate` (:Claim -> date)
- `:lossPaymentAmount` (:LossPayment -> money)
- `:lossReserveAmount` (:LossReserve -> money)
- `:expensePaymentAmount` (:ExpensePayment -> money)
- `:expenseReserveAmount` (:ExpenseReserve -> money)
- `:occurrenceDate` (:Occurrence -> date)
- `:catastropheName` (:Catastrophe -> text)
- `:city` (:Location -> text)
- `:state` (:Location -> text)
- `:addressLine1` (:Location -> text)
- `:zipCode` (:Location -> text)
