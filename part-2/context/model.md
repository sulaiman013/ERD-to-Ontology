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

# Columns that hold no values

These columns exist, but every row is empty:

- Insurance Measures: Placeholder
