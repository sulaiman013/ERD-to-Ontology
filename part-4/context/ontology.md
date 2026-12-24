# How to ask this graph

The data is a graph: a long list of facts, each with a thing, a property and a value. Ask in SPARQL 1.1, with SELECT or ASK.

- Names begin with a colon, for example `:Policy`. The prefixes `:` `rdf:` `rdfs:` `owl:` `xsd:` are set, so write no PREFIX lines. There is only one graph: no FROM, GRAPH or SERVICE.
- Every thing has an address, for example `:Policy-12`. In the answer, show its number or its name.
- Two things can have the same name. Group by the thing itself, and show the name beside it: `GROUP BY ?person ?firstName ?lastName`.
- A fact that is missing is not there, and then the whole row is gone. Use OPTIONAL to keep the row, and `COALESCE(?x, 0)` for a number.
- Do not count money twice. A coverage year has one premium, but it can have several claims, and a claim can have several amounts. If one pattern walks to all of them, the premium is repeated. Calculate each sum in a subquery of its own. Never use SUM(DISTINCT ...), which loses equal amounts.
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

# What the words mean

This is the ontology. What follows from it is already in the graph, so ask for it directly: for example `:sold`, `:Agent`, `:Storm`, `:insures`, or `:locatedIn` for a state.

The last day in the data is 31 December 2024. No sale, renewal, event or claim after that day is in it. Not in the data: costs other than those of claims (so no profit), the day a claim was reported to us, the day it was paid, and why a customer did not renew.

## People and their roles

- `:Person` Somebody of flesh and blood. Agent and policy holder are roles that a person can have, one or both, and several times. Two records with the same first name, last name and birth date are one person, who then has two numbers. People who share only a first name are different people: show each one.
- `:Agent` (a kind of :Person) The role of a person who sold a policy. The role code is AG.
- `:PolicyHolder` (a kind of :Person) The role of a person who bought a policy. The role code is PH.
- `:Customer` (the same as :PolicyHolder) Another word for policy holder.
- `:personId` (:Person -> whole number) The number of a person in the database. A person who was entered twice has two.
- `:firstName` (:Person -> text)
- `:middleName` (:Person -> text) Hardly anybody has one here.
- `:lastName` (:Person -> text)
- `:birthDate` (:Person -> date) Not known for everybody.

## Who sold what to whom

- `:soldByAgent` (:Policy -> :Agent) The person who sold the policy.
- `:sold` (:Agent -> :Policy; :soldByAgent from the other end) The policies that a person sold.
- `:hasPolicyHolder` (:Policy -> :PolicyHolder) The person who bought the policy.
- `:bought` (:PolicyHolder -> :Policy; :hasPolicyHolder from the other end) The policies that a person bought.
- `:soldPolicyTo` (:Agent -> :PolicyHolder; follows from :sold/:hasPolicyHolder; a kind of :directlyConnectedTo and :standsBehind) From the seller to the buyer: one person sold a policy, and the other is its policy holder.
- `:standsBehind` (over any number of steps) A line of sales leads from the first person to the second, from seller to buyer. If A sold to B, and B sold to C, then A stands behind B and behind C.
- `:directlyConnectedTo` (in both directions) One of the two sold the other a policy. The direction does not matter. Two people are connected if one sold the other a policy, or if a line of such sales leads from one to the other. So connected means one or more steps of this: :directlyConnectedTo+

## Policies, coverage years, premium and cover limit

- `:Policy` The insurance a customer buys from us. When it is renewed, it is still the same policy, with one more coverage year. Policies that have ended still count.
- `:OwnPolicy` (a kind of :Policy and :ToCheck) A policy that a person sold to themselves: the agent and the policy holder are the same person. That is a conflict of interest.
- `:PolicyWithoutClaims` (a kind of :Policy) A policy with no claims recorded against it. It stays in any list. Its total loss and its loss ratio are both zero.
- `:CoverageYear` One year of cover within a policy. A policy has one or more. Each has a first day, a last day and its own premium. No coverage year that started in 2024 is final. Most of them run on into 2025, and a claim is often opened later than it happened, so claims for all of 2024 are still missing. Their total loss and loss ratio cannot be compared with earlier years.
- `:InsuredObject` The thing that a policy insures.
- `:Premium` What the customer pays for a coverage year. The cover limit is stored beside it, but it is not premium.
- `:CoverLimit` The most we would pay out on a policy. It is stored again for every coverage year, but it is one promise that is renewed, not a new amount on top. So never add up the years of one policy. For one policy, the limit of its latest coverage year counts. For many policies, name a day and add up the limits of the coverage years that hold on that day, one for each policy.
- `:policyNumber` (:Policy -> text)
- `:policyFirstDay` (:Policy -> date) The first day of its first coverage year.
- `:policyLastDay` (:Policy -> date) The last day of its latest coverage year.
- `:hasCoverageYear` (:Policy -> :CoverageYear; :hasPolicy from the other end) The coverage years of a policy.
- `:hasPolicy` (:CoverageYear -> :Policy) The policy that a coverage year is part of.
- `:coverageFirstDay` (:CoverageYear -> date) This day is covered.
- `:coverageLastDay` (:CoverageYear -> date) This day is covered too.
- `:calendarYear` (:CoverageYear -> whole number) The year that a coverage year is named after: the calendar year it starts in.
- `:hasInsuredObject` (:CoverageYear -> :InsuredObject) The object that is insured in this coverage year.
- `:insures` (:Policy -> :InsuredObject; follows from :hasCoverageYear/:hasInsuredObject) The insured object of a policy: the one in its coverage years.
- `:hasPremiumAmount` (:CoverageYear -> :Premium) The premium of a coverage year.
- `:premiumAmount` (:Premium -> money)
- `:hasCoverLimit` (:CoverageYear -> :CoverLimit) The cover limit as it is stored for a coverage year.
- `:coverLimitAmount` (:CoverLimit -> money)

## Claims and events

- `:Claim` A request for us to pay for something that happened. It belongs to the coverage year it is recorded against. It does not matter when it happened, was opened or was closed.
- `:Event` What happened, on one day. A claim asks us to pay for it.
- `:claimNumber` (:Claim -> text)
- `:claimOpenDate` (:Claim -> date) The day the claim was opened.
- `:claimCloseDate` (:Claim -> date) The day the claim was closed. Some claims have none.
- `:against` (:Claim -> :CoverageYear) The coverage year that a claim is recorded against.
- `:hasClaim` (:CoverageYear -> :Claim; :against from the other end) The claims recorded against a coverage year.
- `:hasEvent` (:Claim -> :Event) The event that a claim is about.
- `:eventDate` (:Event -> date) The day the event happened. This day decides whether it was inside the coverage year, not the day the claim was opened.
- `:involvesInsuredObject` (:Claim -> :InsuredObject) The insured object that a claim names.

## The four amounts of a claim

- `:ClaimAmount` An amount of money of a claim. There are four kinds. If a claim has several of the same kind, they all count. If a kind is missing, it counts as zero.
- `:Reserve` (a kind of :ClaimAmount) Money set aside.
- `:Expense` (a kind of :ClaimAmount) The cost of handling a claim.
- `:LossPayment` (a kind of :ClaimAmount) Money paid for the loss.
- `:LossReserve` (a kind of :Reserve) Money set aside for the loss.
- `:ExpensePayment` (a kind of :Expense) Money paid for handling the claim.
- `:ExpenseReserve` (a kind of :Expense and :Reserve) Money set aside for handling the claim.
- `:hasClaimAmount` (:Claim -> :ClaimAmount) Any amount of a claim, of all four kinds.
- `:hasLossPayment` (:Claim -> :LossPayment; a kind of :hasClaimAmount)
- `:hasLossReserve` (:Claim -> :LossReserve; a kind of :hasClaimAmount)
- `:hasExpensePayment` (:Claim -> :ExpensePayment; a kind of :hasClaimAmount)
- `:hasExpenseReserve` (:Claim -> :ExpenseReserve; a kind of :hasClaimAmount)
- `:claimAmount` (:ClaimAmount -> money) How much money it is, for all four kinds.
- `:lossPaymentAmount` (:LossPayment -> money; a kind of :claimAmount)
- `:lossReserveAmount` (:LossReserve -> money; a kind of :claimAmount)
- `:expensePaymentAmount` (:ExpensePayment -> money; a kind of :claimAmount)
- `:expenseReserveAmount` (:ExpenseReserve -> money; a kind of :claimAmount)

## Catastrophes

- `:Catastrophe` A disaster of a certain kind. The data has one entry for each kind, not one for each disaster. Many claims have no catastrophe.
- `:Weather` (a kind of :Catastrophe) A storm or a flood.
- `:Storm` (a kind of :Weather) A hurricane or a tornado.
- `:Hurricane` (a kind of :Storm) A catastrophe with the name Hurricane.
- `:Tornado` (a kind of :Storm) A catastrophe with the name Tornado.
- `:Flood` (a kind of :Weather) A catastrophe with the name Flood.
- `:Fire` (a kind of :Catastrophe) A catastrophe with the name Fire. It is not weather.
- `:hasCatastrophe` (:Claim -> :Catastrophe) The catastrophe behind a claim, if there is one.
- `:catastropheName` (:Catastrophe -> text)

## Places

- `:City` A city in a state. Cities with the same name in two states are two cities.
- `:State` A state of the USA, known by its two letters.
- `:locatedIn` (over any number of steps) Where an insured object is, or where an event happened: in a city. What is in a city is also in the state of that city. Not known for every event.
- `:cityName` (:City -> text)
- `:stateCode` (:State -> text) Two letters, for example TX.
- `:streetAddress` (:InsuredObject -> text) Known for a few insured objects only.
- `:postalCode` (:InsuredObject -> text) Known for a few insured objects only.

## What somebody has to look at

- `:ToCheck` Something that somebody has to look at: an own policy, or a claim that breaks a rule.
- `:ClaimRule` Something that must be true for every claim. There are three.
- `:breaksRule` (:Claim -> :ClaimRule) The rule that a claim breaks. Such a claim is probably recorded wrongly. It still counts in every number until it is corrected.

## Numbers that have to be calculated

- `:Measure` A number that is not stored in the graph. Calculate it in the query.
- `:TotalLoss` All claim amounts added together: loss payment, loss reserve, expense payment and expense reserve.
- `:LossRatio` Total loss divided by premium, both for the same coverage years. For one policy that is its whole life, unless somebody names a year. For a group of policies it is the total loss of the group divided by the total premium of the group, not the average of the separate ratios.
- `:PolicySize` The premium that a policy brings in over its whole life. The average is taken over all policies.

## The rules for a claim

- `:EventInsideCoverageYear` The event happened within the coverage year that the claim is recorded against. The first and the last day count as within.
- `:ObjectOfThePolicy` The insured object that the claim names is the insured object of the policy that the claim is recorded against.
- `:DaysInOrder` The event comes first, then the claim is opened, then it is closed. The same day is fine.
