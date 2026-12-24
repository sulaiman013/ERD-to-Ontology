# Tables and columns

'Policy'
  [Policy Key] integer
  [Policy Number] text
  [Policy Start Date] date
  [Policy End Date] date
  [Number of Coverage Years] integer
  [Has Claims] text
  [Policy Holder Key] integer
  [Agent Key] integer
  [Location Key] integer

'Policy Holder'
  [Policy Holder] text
  [First Name] text
  [Last Name] text
  [Birth Date] date
  [Person ID] integer
  [Is Also Agent] text

'Agent'
  [Agent] text
  [First Name] text
  [Last Name] text
  [Birth Date] date
  [Person ID] integer
  [Is Also Policy Holder] text

'Insured Location'
  [Location Key] integer
  [City] text
  [State] text
  [State Code] text
  [Street Address] text
  [Postal Code] text

'Coverage Year'
  [Coverage Year Key] integer
  [Policy Key] integer
  [Coverage Year] integer
  [Coverage Start Date] date
  [Coverage End Date] date
  [Policy Year Number] integer
  [Annual Premium] decimal
  [Coverage Limit] decimal

'Claim'
  [Claim Key] integer
  [Coverage Year Key] integer
  [Claim Number] text
  [Catastrophe] text
  [Event Date] date
  [Opened Date] date
  [Closed Date] date
  [Claim Status] text
  [Outside Coverage Dates] text

'Claim Amount'
  [Claim Key] integer
  [Amount Type] text
  [Paid or Reserved] text
  [Loss or Expense] text
  [Amount] decimal

'Date'
  [Date] date
  [Year] integer
  [Quarter] text
  [Month Number] integer
  [Month] text
  [Year Month] text

'Insurance Measures'
  [Placeholder] text

# Relationships

- One 'Policy Holder' has zero, one or many 'Policy': 'Policy'[Policy Holder Key] = 'Policy Holder'[Person ID]. A filter on 'Policy Holder' also filters 'Policy'.
- One 'Agent' has zero, one or many 'Policy': 'Policy'[Agent Key] = 'Agent'[Person ID]. A filter on 'Agent' also filters 'Policy'.
- One 'Insured Location' has zero, one or many 'Policy': 'Policy'[Location Key] = 'Insured Location'[Location Key]. A filter on 'Insured Location' also filters 'Policy'.
- One 'Policy' has zero, one or many 'Coverage Year': 'Coverage Year'[Policy Key] = 'Policy'[Policy Key]. A filter on 'Policy' also filters 'Coverage Year'.
- One 'Date' has zero, one or many 'Coverage Year': 'Coverage Year'[Coverage Start Date] = 'Date'[Date]. A filter on 'Date' also filters 'Coverage Year'.
- One 'Coverage Year' has zero, one or many 'Claim': 'Claim'[Coverage Year Key] = 'Coverage Year'[Coverage Year Key]. A filter on 'Coverage Year' also filters 'Claim'.
- One 'Date' has zero, one or many 'Claim': 'Claim'[Event Date] = 'Date'[Date]. A filter on 'Date' also filters 'Claim'. This relationship is not active: a query must ask for it with USERELATIONSHIP.
- One 'Date' has zero, one or many 'Claim': 'Claim'[Opened Date] = 'Date'[Date]. A filter on 'Date' also filters 'Claim'. This relationship is not active: a query must ask for it with USERELATIONSHIP.
- One 'Date' has zero, one or many 'Claim': 'Claim'[Closed Date] = 'Date'[Date]. A filter on 'Date' also filters 'Claim'. This relationship is not active: a query must ask for it with USERELATIONSHIP.
- One 'Claim' has zero, one or many 'Claim Amount': 'Claim Amount'[Claim Key] = 'Claim'[Claim Key]. A filter on 'Claim' also filters 'Claim Amount'.

# What the business words mean

**Policy** means the insurance a customer buys from us. When a policy is renewed, it is still the same policy, not a new one. Policies that have ended still count.

**Coverage year** means one year of cover within a policy. A policy has one or more of these years. Each has a first day, a last day and its own premium. A coverage year is named after the calendar year it starts in.

**Premium** means what the customer pays. The most we would pay out is stored beside it, but that amount is not premium.

**Policy size** means the premium a policy brings in over its whole life. The average is taken over all policies.

**Claim** means a request for us to pay for something that happened. A claim belongs to the coverage year it is recorded against. It does not matter when it happened, was opened or was closed.

**Total loss** means four amounts added together. They are the loss payment, the loss reserve, the expense payment and the expense reserve. A reserve is money set aside. Expense means the cost of handling the claim. A missing amount counts as zero. If there are several amounts of the same kind, they all count.

**Loss ratio** means total loss divided by premium, both for the same coverage years. For one policy, that is its whole life, unless somebody names a year. For a group of policies, it is the group's total loss divided by the group's total premium. It is not the average of the separate ratios.

**Policy without claims** means a policy with no claims recorded against it. It stays in any list. Its total loss and its loss ratio are both zero.

**Agent** means the person who sold the policy. The role code is AG.

**Policy holder** means the person who bought the policy. The role code is PH. One person can be both agent and policy holder.

**The same person** means two records where the first name, the last name and the birth date are all the same. Some people were entered twice under different numbers, so two records can be one person. People who share only a first name are different people, and we show each one.

**Outside the coverage dates** means the event happened before the first day or after the last day of the coverage year. The first and the last day are both covered. What counts is the day the event happened, not the day the claim was opened. The coverage year is the one the claim is recorded against, not the whole policy.

# Columns that hold no values

These columns exist, but every row is empty:

- Insurance Measures: Placeholder
