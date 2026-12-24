# Tables and columns

'Policy': One row for each insurance policy a customer bought from us. A renewed policy is still the same policy, so it has one row. Policies that have ended are included.
  [Policy Key] integer: Internal number of the policy. It links coverage years to their policy.
  [Policy Number] text: The policy number on the contract. It is unique for each policy and does not change when the policy is renewed.
  [Policy Start Date] date: First day of cover of the policy. This is the first day of its first coverage year.
  [Policy End Date] date: Last day of cover of the policy. This is the last day of its last coverage year.
  [Number of Coverage Years] integer: How many coverage years the policy has over its whole life. A policy that was never renewed has 1.
  [Has Claims] text: Yes if at least one claim was ever recorded against the policy, over its whole life. No if there are none.
  [Policy Holder Key] integer: Internal link to the person who bought the policy.
  [Agent Key] integer: Internal link to the person who sold the policy.
  [Location Key] integer: Internal link to the place of the insured property.

'Policy Holder': The people who bought a policy, one row for each person. A person who was entered twice under different numbers (same first name, last name and birth date) appears once.
  [Policy Holder] text: The person who bought the policy. First name and last name, one row for each person. When two different people share both names, the birth date is added, for example Ann Lee (born 1970-01-31).
  [First Name] text: First name. People who share a first name are different people, so do not group by this column alone.
  [Last Name] text: Last name.
  [Birth Date] date: Date of birth. It is empty for one person who has no birth date in the source.
  [Person ID] integer: Number of the person. The same number in the Agent and Policy Holder tables means the same person. Records with the same first name, last name and birth date were entered twice and share one number.
  [Is Also Agent] text: Yes if this person also sold at least one policy as an agent. No if not.

'Agent': The people who sold a policy, one row for each person. A person who was entered twice under different numbers (same first name, last name and birth date) appears once.
  [Agent] text: The person who sold the policy. First name and last name, one row for each person. When two different people share both names, the birth date is added, for example Ann Lee (born 1970-01-31).
  [First Name] text: First name. People who share a first name are different people, so do not group by this column alone.
  [Last Name] text: Last name.
  [Birth Date] date: Date of birth. It is empty for one person who has no birth date in the source.
  [Person ID] integer: Number of the person. The same number in the Agent and Policy Holder tables means the same person. Records with the same first name, last name and birth date were entered twice and share one number.
  [Is Also Policy Holder] text: Yes if this person also bought at least one policy as a policy holder. No if not.

'Insured Location': Where the insured property is. It filters policies, their coverage years and their claims. Some places are a city, some are a street address in a city.
  [Location Key] integer: Internal number of the place.
  [City] text: City of the insured property.
  [State] text: Full name of the US state, for example Texas.
  [State Code] text: Two letter code of the US state, for example TX.
  [Street Address] text: Street address of the insured property. It is empty when only the city is known, which is the case for almost all policies.
  [Postal Code] text: Postal code that goes with the street address. It is empty when only the city is known.

'Coverage Year': One row for each year of cover within a policy. Each coverage year has its own first day, last day and premium. A policy has one or more of them, and each renewal adds one.
  [Coverage Year Key] integer: Internal number of the coverage year. It links claims to the coverage year they are recorded against.
  [Policy Key] integer: Internal link to the policy this coverage year belongs to.
  [Coverage Year] integer: The calendar year the coverage year starts in. A coverage year that runs from June 2019 to May 2020 is 2019.
  [Coverage Start Date] date: First day of the coverage year. This day is covered.
  [Coverage End Date] date: Last day of the coverage year. This day is covered.
  [Policy Year Number] integer: Which year of its policy this is. 1 is the first year, 2 is the year after the first renewal, and so on.
  [Annual Premium] decimal: What the customer pays for this coverage year. Use the measure Total Premium to add it up.
  [Coverage Limit] decimal: The most we would pay out for this coverage year. This is not premium. Use the measure Total Coverage Limit to add it up.

'Claim': One row for each claim, which is a request for us to pay for something that happened. A claim belongs to the coverage year it is recorded against, whatever its own dates are.
  [Claim Key] integer: Internal number of the claim. It links the claim to its amounts.
  [Coverage Year Key] integer: Internal link to the coverage year the claim is recorded against.
  [Claim Number] text: The company's own number for the claim. It is unique for each claim.
  [Catastrophe] text: The kind of catastrophe that caused the claim: Hurricane, Tornado, Flood or Fire. No catastrophe means the claim is not linked to one.
  [Event Date] date: The day it happened. This is the date that decides whether the claim is inside or outside the coverage dates.
  [Opened Date] date: The day the claim was opened.
  [Closed Date] date: The day the claim was closed. It is empty while the claim is still open.
  [Claim Status] text: Open if the claim has no closed date. Closed if it has one.
  [Outside Coverage Dates] text: Yes if the event happened before the first day or after the last day of the coverage year the claim is recorded against. No if it happened on or between those days.

'Claim Amount': The amounts recorded for each claim, one row for each amount. A claim can have several amounts of the same type, and all of them count. Together they make the total loss.
  [Claim Key] integer: Internal link to the claim this amount belongs to.
  [Amount Type] text: What the amount is: Loss Payment, Loss Reserve, Expense Payment or Expense Reserve. A reserve is money set aside. Expense is the cost of handling the claim.
  [Paid or Reserved] text: Paid for the two payment types. Reserved for the two reserve types, which are money set aside.
  [Loss or Expense] text: Loss for the two loss types. Expense for the two expense types, which are the cost of handling the claim.
  [Amount] decimal: The amount of money. Use the measure Total Loss to add it up.

'Date': Calendar with one row for each day. It filters by the first day of the coverage year, so a year here is the coverage year for premium, claims, total loss and loss ratio. Only the measures in the folder Claims by calendar date use the dates of the claims themselves.
  [Date] date: The day.
  [Year] integer: Calendar year of the day.
  [Quarter] text: Quarter of the calendar year, Q1 to Q4.
  [Month Number] integer: Number of the month, 1 to 12. It puts the month names in order.
  [Month] text: Name of the month, for example January.
  [Year Month] text: Year and month together, for example 2019-06.

'Insurance Measures': The agreed calculations: premium, policies, claims, losses and loss ratio. Use these instead of adding up columns yourself.
  [Placeholder] text: Empty column. It only holds the measures together in one table.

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

# Measures

- [Total Premium]: What the customers pay, added up over the coverage years in view. For one policy with no year chosen this is the policy size. It does not include the coverage limit. It is empty when you split or filter by details of a claim, because premium is not charged per claim.
- [Policy Count]: Number of policies. A renewed policy counts once and ended policies count. For one year it is the number of policies with a coverage year that starts in that year. When you filter by details of a claim it counts the policies that have such a claim, so one policy can count under more than one kind of claim.
- [Coverage Year Count]: Number of coverage years, which are the single years of cover within policies. When you filter by details of a claim it counts the coverage years that have such a claim, so one coverage year can count under more than one kind of claim.
- [Average Policy Size]: Average premium a policy brings in over its whole life, taken over all policies in view. If you choose a year, it takes the policies with a coverage year in that year and still counts their whole life. It is empty when you filter by details of a claim.
- [Average Premium per Coverage Year]: Average premium of a single year of cover. This is not the policy size, which covers the whole life of a policy. It is empty when you filter by details of a claim.
- [Total Coverage Limit]: The most we would pay out, added up over the coverage years in view. This is not premium. It is empty when you filter by details of a claim.
- [Claim Count]: Number of claims recorded against the coverage years in view. A policy without claims shows zero. If you split by type of amount, a claim counts once under each type it has.
- [Open Claim Count]: Number of claims that have no closed date.
- [Claims Outside Coverage Dates]: Number of claims where the event happened before the first day or after the last day of the coverage year they are recorded against. The first and the last day are both covered.
- [Policies With Claims]: Number of policies with at least one claim recorded against the coverage years in view. A policy with several claims counts once.
- [Policies Without Claims]: Number of policies with no claim recorded against the coverage years in view. With no year chosen this means no claim in the whole life of the policy. It is empty when you filter by details of a claim.
- [Claims per Coverage Year]: Number of claims divided by number of coverage years. It shows how often a year of cover leads to a claim. It is empty when you filter by details of a claim.
- [Average Days to Close]: Average number of days from the day a claim was opened to the day it was closed. Claims that are still open are left out.
- [Total Loss]: Loss payments, loss reserves, expense payments and expense reserves added together, for the claims recorded against the coverage years in view. A missing amount counts as zero. A policy without claims shows zero.
- [Loss Payments]: Money paid out for what happened. It is one of the four parts of total loss.
- [Loss Reserves]: Money set aside to pay for what happened. It is one of the four parts of total loss.
- [Expense Payments]: Money paid for handling claims. It is one of the four parts of total loss.
- [Expense Reserves]: Money set aside for handling claims. It is one of the four parts of total loss.
- [Average Loss per Claim]: Total loss divided by the number of claims in view. It is empty where there are no claims.
- [Loss Ratio]: Total loss divided by premium for the same coverage years. With no year chosen it covers the whole life of the policies. For a group of policies it is the group's total loss divided by the group's total premium, not the average of the separate ratios. A policy without claims has a loss ratio of zero. It is empty when you split or filter by details of a claim, because premium is not charged per claim.
- [Claims by Event Date]: Number of claims, placed on the calendar by the day the event happened. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- [Claims by Opened Date]: Number of claims, placed on the calendar by the day the claim was opened. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- [Claims by Closed Date]: Number of closed claims, placed on the calendar by the day the claim was closed. Claims that are still open are left out. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- [_Claim Detail In View]: Helper. True when the view is split or filtered by a column of Claim or Claim Amount. Premium cannot be split that way, so other measures use this to stay empty instead of repeating a total.
- [_Matching Claims]: Helper. Number of claims that match every filter, including filters on the type of amount. Empty when there are none.
- [_Policies With Matching Claims]: Helper. Number of policies that have a claim matching every filter. Empty when there are none.

# Columns that hold no values

These columns exist, but every row is empty:

- Insurance Measures: Placeholder
