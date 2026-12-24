# Tables and columns

'Policy': One row for each insurance policy a customer bought from us. A renewed policy is still the same policy, so it has one row. Policies that have ended are included. The agent sold the policy and the policy holder bought it. We do not know why a customer did not renew.
  [Policy Key] integer: Internal number of the policy. It links coverage years to their policy.
  [Policy Number] text: The policy number on the contract. It is unique for each policy and does not change when the policy is renewed.
  [Policy Start Date] date: First day of cover of the policy. This is the first day of its first coverage year.
  [Policy End Date] date: Last day of cover of the policy. This is the last day of its last coverage year.
  [Number of Coverage Years] integer: How many coverage years the policy has over its whole life. A policy that was never renewed has 1.
  [Has Claims] text: Yes if at least one claim was ever recorded against the policy, over its whole life. No if there are none.
  [Is Own Policy] text: Yes if a person sold this policy to themselves: the agent and the policy holder are the same person. That is a conflict of interest, and somebody has to look at it. No if they are two different people.
  [Insured Object Number] integer: Number of the insured object, the thing this policy covers. A policy keeps the same insured object in all its coverage years, and no other policy has that object.
  [Policy Holder Key] integer: Internal link to the person who bought the policy.
  [Agent Key] integer: Internal link to the person who sold the policy.
  [Location Key] integer: Internal link to the place of the insured property.

'Policy Holder': The people who bought a policy, one row for each person. A person who was entered twice under different numbers (same first name, last name and birth date) appears once. Customer is another word for policy holder. Policy holder is a role, not a person: the same person can also be an agent, and then has the same Person ID in both tables.
  [Policy Holder] text: The person who bought the policy. First name and last name, one row for each person. When two different people share both names, the birth date is added, for example Ann Lee (born 1970-01-31).
  [First Name] text: First name. People who share a first name are different people, so do not group by this column alone.
  [Last Name] text: Last name.
  [Birth Date] date: Date of birth. It is empty for one person who has no birth date in the source.
  [Person ID] integer: Number of the person. The same number in the Agent and Policy Holder tables means the same person. Records with the same first name, last name and birth date were entered twice and share one number.
  [Is Also Agent] text: Yes if this person also sold at least one policy as an agent. No if not.
  [Connection Group] integer: People with the same number are connected: one sold the other a policy, or a line of such sales leads from one to the other through other people. The direction of a sale does not matter for this. The same number means the same in the Agent and Policy Holder tables. To see who sold to whom, and in which order, use Line of Sales.

'Agent': The people who sold a policy, one row for each person. A person who was entered twice under different numbers (same first name, last name and birth date) appears once. Agent is a role, not a person: the same person can also be a policy holder, and then has the same Person ID in both tables.
  [Agent] text: The person who sold the policy. First name and last name, one row for each person. When two different people share both names, the birth date is added, for example Ann Lee (born 1970-01-31).
  [First Name] text: First name. People who share a first name are different people, so do not group by this column alone.
  [Last Name] text: Last name.
  [Birth Date] date: Date of birth. It is empty for one person who has no birth date in the source.
  [Person ID] integer: Number of the person. The same number in the Agent and Policy Holder tables means the same person. Records with the same first name, last name and birth date were entered twice and share one number.
  [Is Also Policy Holder] text: Yes if this person also bought at least one policy as a policy holder. No if not.
  [Connection Group] integer: People with the same number are connected: one sold the other a policy, or a line of such sales leads from one to the other through other people. The direction of a sale does not matter for this. The same number means the same in the Agent and Policy Holder tables. To see who sold to whom, and in which order, use Line of Sales.

'Insured Location': Where the insured property is. It filters policies, their coverage years and their claims. Some places are a city, some are a street address in a city.
  [Location Key] integer: Internal number of the place.
  [City] text: City of the insured property.
  [State] text: Full name of the US state, for example Texas.
  [State Code] text: Two letter code of the US state, for example TX.
  [Street Address] text: Street address of the insured property. It is empty when only the city is known, which is the case for almost all policies.
  [Postal Code] text: Postal code that goes with the street address. It is empty when only the city is known.

'Coverage Year': One row for each year of cover within a policy. Each coverage year has its own first day, last day and premium. A policy has one or more of them, and each renewal adds one. The coverage years of one policy follow each other without a gap and never overlap.
  [Coverage Year Key] integer: Internal number of the coverage year. It links claims to the coverage year they are recorded against.
  [Policy Key] integer: Internal link to the policy this coverage year belongs to.
  [Coverage Year] integer: The calendar year the coverage year starts in. A coverage year that runs from June 2019 to May 2020 is 2019.
  [Coverage Start Date] date: First day of the coverage year. This day is covered.
  [Coverage End Date] date: Last day of the coverage year. This day is covered.
  [Policy Year Number] integer: Which year of its policy this is. 1 is the first year, 2 is the year after the first renewal, and so on.
  [Loss Is Final] text: Yes if the coverage year ended before the last day in our data. No if it did not: claims for it are still missing, so its claims, total loss and loss ratio are not final and cannot be compared with earlier years. Our data ends on 31 December 2024, so this is No for every coverage year that started in 2024.
  [Annual Premium] decimal: What the customer pays for this coverage year. Use the measure Total Premium to add it up.
  [Cover Limit] decimal: The cover limit, which is the most we would pay out on the policy, as it is stored for this coverage year. This is not premium. It is one promise that is renewed every year, not a new amount on top, so never add up the years of one policy. Use the measures Cover Limit of One Policy and Cover Limit on One Day.

'Claim': One row for each claim, which is a request for us to pay for something that happened. A claim belongs to the coverage year it is recorded against, whatever its own dates are. A claim must keep three rules, see Breaks a Rule. We do not have the day a claim was reported to us or the day it was paid.
  [Claim Key] integer: Internal number of the claim. It links the claim to its amounts.
  [Coverage Year Key] integer: Internal link to the coverage year the claim is recorded against.
  [Claim Number] text: The company's own number for the claim. It is unique for each claim.
  [Catastrophe] text: The kind of catastrophe that caused the claim: Hurricane, Tornado, Flood or Fire. No catastrophe means the claim is not linked to one, which is so for many claims.
  [Caused by Storm] text: Yes if the catastrophe is a storm, which means a hurricane or a tornado. No for a flood, a fire and claims with no catastrophe.
  [Caused by Weather] text: Yes if the catastrophe is weather, which means a storm (hurricane or tornado) or a flood. No for a fire, which is not weather, and for claims with no catastrophe.
  [Event Date] date: The day it happened. This is the date that decides whether the claim is inside or outside the coverage dates.
  [Opened Date] date: The day the claim was opened.
  [Closed Date] date: The day the claim was closed. It is empty while the claim is still open.
  [Claim Status] text: Open if the claim has no closed date. Closed if it has one.
  [Outside Coverage Dates] text: Rule 1 for a claim: the event happened within the coverage year that the claim is recorded against. Yes means the rule is broken: the event happened before the first day or after the last day of the coverage year the claim is recorded against. No if it happened on or between those days.
  [Insured Object Number] integer: Number of the insured object that the claim names. It should be the insured object of the policy that the claim is recorded against, see Names Another Insured Object.
  [Names Another Insured Object] text: Rule 2 for a claim: the insured object that the claim names is the insured object of the policy that the claim is recorded against. Yes means the rule is broken: the claim names another object. No if it names the right one.
  [Dates Out of Order] text: Rule 3 for a claim: the event comes first, then the claim is opened, then it is closed. The same day is fine. Yes means the rule is broken. No if the days are in order. For an open claim only the event and the opening count.
  [Breaks a Rule] text: Yes if the claim breaks at least one of the three rules for a claim, see Outside Coverage Dates, Names Another Insured Object and Dates Out of Order. The claim is then probably recorded wrongly, and somebody has to look at it. It still counts in every number until it is corrected. No if it keeps all three.

'Claim Amount': The amounts recorded for each claim, one row for each amount. A claim can have several amounts of the same type, and all of them count. Together they make the total loss. We do not have the day an amount was paid.
  [Claim Key] integer: Internal link to the claim this amount belongs to.
  [Amount Type] text: What the amount is: Loss Payment, Loss Reserve, Expense Payment or Expense Reserve. A reserve is money set aside. Expense is the cost of handling the claim.
  [Paid or Reserved] text: Paid for the two payment types. Reserved for the two reserve types, which are money set aside.
  [Loss or Expense] text: Loss for the two loss types. Expense for the two expense types, which are the cost of handling the claim.
  [Amount] decimal: The amount of money. Use the measure Total Loss to add it up.

'Line of Sales': Who stands behind whom. One row for each line of sales that leads from one person to another. The first person sold a policy to the next one, who is an agent too and sold to the next one, and so on. A direct sale is the shortest line. The direction is always from seller to buyer. Filter by Agent for the person who stands at the start, and by Policy Holder for the person at the end. No person comes twice in a line, so own policies are not in here. This table only goes with the measure Lines of Sales. It does not filter policies, premium or claims.
  [Agent Key] integer: Internal link to the person at the start of the line, who sold first.
  [Policy Holder Key] integer: Internal link to the person at the end of the line, who bought last.
  [Number of Steps] integer: How long the line is. 1 is a direct sale. 2 means one other person is between them, 3 means two others, and so on. Several policies from one person to the next are one step.
  [People Between] text: The other people in the line, in order from the seller to the buyer. Empty for a direct sale.

'Date': Calendar with one row for each day. It filters by the first day of the coverage year, so a year here is the coverage year for premium, claims, total loss and loss ratio. Only the measures in the folder Claims by calendar date use the dates of the claims themselves. To name a day for Cover Limit on One Day or Policies on One Day, choose it here. Our data ends on 31 December 2024. The days after it are only here because coverage years run on into 2025, and nothing that happened on them is in our data.
  [Date] date: The day.
  [Year] integer: Calendar year of the day.
  [Quarter] text: Quarter of the calendar year, Q1 to Q4.
  [Month Number] integer: Number of the month, 1 to 12. It puts the month names in order.
  [Month] text: Name of the month, for example January.
  [Year Month] text: Year and month together, for example 2019-06.

'Insurance Measures': The agreed calculations: premium, policies, claims, losses and loss ratio. Use these instead of adding up columns yourself. We have no costs other than those of claims, so there is no profit in our data: premium minus total loss is not profit.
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
- One 'Agent' has zero, one or many 'Line of Sales': 'Line of Sales'[Agent Key] = 'Agent'[Person ID]. A filter on 'Agent' also filters 'Line of Sales'.
- One 'Policy Holder' has zero, one or many 'Line of Sales': 'Line of Sales'[Policy Holder Key] = 'Policy Holder'[Person ID]. A filter on 'Policy Holder' also filters 'Line of Sales'.

# Measures

- [Total Premium]: What the customers pay, added up over the coverage years in view. For one policy with no year chosen this is the policy size. It does not include the coverage limit. It is empty when you split or filter by details of a claim, because premium is not charged per claim.
- [Policy Count]: Number of policies. A renewed policy counts once and ended policies count. For one year it is the number of policies with a coverage year that starts in that year. When you filter by details of a claim it counts the policies that have such a claim, so one policy can count under more than one kind of claim.
- [Coverage Year Count]: Number of coverage years, which are the single years of cover within policies. When you filter by details of a claim it counts the coverage years that have such a claim, so one coverage year can count under more than one kind of claim.
- [Average Policy Size]: Average premium a policy brings in over its whole life, taken over all policies in view. If you choose a year, it takes the policies with a coverage year in that year and still counts their whole life. It is empty when you filter by details of a claim.
- [Average Premium per Coverage Year]: Average premium of a single year of cover. This is not the policy size, which covers the whole life of a policy. It is empty when you filter by details of a claim.
- [Cover Limit of One Policy]: The most we would pay out on a policy. It takes the latest coverage year of the policy, or the latest one in view if you choose a year. It never adds up years, because the limit is one promise that is renewed. This is not premium. It works for one policy at a time, so split by Policy Number. It is empty when several policies are in view: then name a day and use Cover Limit on One Day. It is also empty when you filter by details of a claim.
- [Cover Limit on One Day]: The most we would pay out on all policies in view, on one day. It adds up the limits of the coverage years that hold on that day, one for each policy. The day is the last day you choose in the Date table, so choose a single 'Date'[Date], or a month or a year for its last day. With no day chosen it is the last day in our data. It is empty for days after that, because renewals are missing there. This is not premium. It is also empty when you filter by details of a claim.
- [Policies on One Day]: Number of policies with a coverage year that holds on one day. The day is the last day you choose in the Date table, so choose a single 'Date'[Date], or a month or a year for its last day. With no day chosen it is the last day in our data. It is empty for days after that, because renewals are missing there. It is also empty when you filter by details of a claim. For the number of policies in a whole year, use Policy Count.
- [Own Policy Count]: Number of own policies: policies that a person sold to themselves, so the agent and the policy holder are the same person. That is a conflict of interest, and somebody has to look at it.
- [Claim Count]: Number of claims recorded against the coverage years in view. A policy without claims shows zero. If you split by type of amount, a claim counts once under each type it has. Claims that break a rule still count. The number is not final for coverage years that started in 2024, see Loss Is Final.
- [Open Claim Count]: Number of claims that have no closed date.
- [Claims Outside Coverage Dates]: Number of claims where the event happened before the first day or after the last day of the coverage year they are recorded against. The first and the last day are both covered. This breaks rule 1 for a claim.
- [Claims Naming Another Insured Object]: Number of claims that name an insured object that is not the one of the policy they are recorded against. This breaks rule 2 for a claim.
- [Claims With Dates Out of Order]: Number of claims where the days are not in order: the event first, then opened, then closed. The same day is fine. This breaks rule 3 for a claim.
- [Claims Breaking a Rule]: Number of claims that break at least one of the three rules for a claim. A claim that breaks two rules counts once. They are probably recorded wrongly, and somebody has to look at them. They still count in every number until they are corrected.
- [Policies With Claims]: Number of policies with at least one claim recorded against the coverage years in view. A policy with several claims counts once.
- [Policies Without Claims]: Number of policies with no claim recorded against the coverage years in view. With no year chosen this means no claim in the whole life of the policy. It is empty when you filter by details of a claim.
- [Claims per Coverage Year]: Number of claims divided by number of coverage years. It shows how often a year of cover leads to a claim. It is not final for coverage years that started in 2024, see Loss Is Final. It is empty when you filter by details of a claim.
- [Average Days to Close]: Average number of days from the day a claim was opened to the day it was closed. Claims that are still open are left out.
- [Total Loss]: Loss payments, loss reserves, expense payments and expense reserves added together, for the claims recorded against the coverage years in view. A missing amount counts as zero. A policy without claims shows zero. Claims that break a rule still count. It is not final for coverage years that started in 2024 and cannot be compared with earlier years, see Loss Is Final.
- [Loss Payments]: Money paid out for what happened. It is one of the four parts of total loss.
- [Loss Reserves]: Money set aside to pay for what happened. It is one of the four parts of total loss.
- [Expense Payments]: Money paid for handling claims. It is one of the four parts of total loss.
- [Expense Reserves]: Money set aside for handling claims. It is one of the four parts of total loss.
- [Average Loss per Claim]: Total loss divided by the number of claims in view. It is empty where there are no claims.
- [Loss Ratio]: Total loss divided by premium for the same coverage years. With no year chosen it covers the whole life of the policies. For a group of policies it is the group's total loss divided by the group's total premium, not the average of the separate ratios. A policy without claims has a loss ratio of zero. It is not final for coverage years that started in 2024 and cannot be compared with earlier years, see Loss Is Final. It is empty when you split or filter by details of a claim, because premium is not charged per claim.
- [Claims by Event Date]: Number of claims, placed on the calendar by the day the event happened. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- [Claims by Opened Date]: Number of claims, placed on the calendar by the day the claim was opened. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- [Claims by Closed Date]: Number of closed claims, placed on the calendar by the day the claim was closed. Claims that are still open are left out. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- [Policy Holder Count]: Number of different people who bought the policies in view. Policy holder and customer mean the same. A person with several policies counts once. When you filter by details of a claim it counts the policy holders of policies that have such a claim.
- [Agent Count]: Number of different people who sold the policies in view. A person who sold several policies counts once. When you filter by details of a claim it counts the agents of policies that have such a claim.
- [People Count]: Number of different people with a role on the policies in view, as agent or as policy holder. A person with both roles counts once, so this can be less than Agent Count plus Policy Holder Count.
- [Lines of Sales]: Number of lines of sales that lead from the agents in view to the policy holders in view, direct or through other people. Split by Agent to see who stands behind a policy holder. Split by Policy Holder to see whom an agent reaches. Empty means that no line leads that way. It is also empty when you filter by year, place, policy or claim, because a line is made of all sales together.
- [Last Day in Our Data]: The last day in our data, which is 31 December 2024. No sale, renewal, event or claim after that day is in it. It is the same in every view.
- [Coverage Years Not Final]: Number of coverage years in view that did not end before the last day in our data. Claims for them are still missing. If this is more than zero, the claims, total loss and loss ratio in the same view are not final.
- [_Claim Detail In View]: Helper. True when the view is split or filtered by a column of Claim or Claim Amount. Premium cannot be split that way, so other measures use this to stay empty instead of repeating a total.
- [_Matching Claims]: Helper. Number of claims that match every filter, including filters on the type of amount. Empty when there are none.
- [_Policies With Matching Claims]: Helper. Number of policies that have a claim matching every filter. Empty when there are none.
- [_Day In View]: Helper. The last day in view in the Date table, but never after the last day in our data. Empty when every day in view is after it.

# Columns that hold no values

These columns exist, but every row is empty:

- Insurance Measures: Placeholder
