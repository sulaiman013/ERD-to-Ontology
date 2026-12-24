# Measures

- Total Premium: What the customers pay, added up over the coverage years in view. For one policy with no year chosen this is the policy size. It does not include the coverage limit. It is empty when you split or filter by details of a claim, because premium is not charged per claim.
- Policy Count: Number of policies. A renewed policy counts once and ended policies count. For one year it is the number of policies with a coverage year that starts in that year. When you filter by details of a claim it counts the policies that have such a claim, so one policy can count under more than one kind of claim.
- Coverage Year Count: Number of coverage years, which are the single years of cover within policies. When you filter by details of a claim it counts the coverage years that have such a claim, so one coverage year can count under more than one kind of claim.
- Average Policy Size: Average premium a policy brings in over its whole life, taken over all policies in view. If you choose a year, it takes the policies with a coverage year in that year and still counts their whole life. It is empty when you filter by details of a claim.
- Average Premium per Coverage Year: Average premium of a single year of cover. This is not the policy size, which covers the whole life of a policy. It is empty when you filter by details of a claim.
- Total Coverage Limit: The most we would pay out, added up over the coverage years in view. This is not premium. It is empty when you filter by details of a claim.
- Claim Count: Number of claims recorded against the coverage years in view. A policy without claims shows zero. If you split by type of amount, a claim counts once under each type it has.
- Open Claim Count: Number of claims that have no closed date.
- Claims Outside Coverage Dates: Number of claims where the event happened before the first day or after the last day of the coverage year they are recorded against. The first and the last day are both covered.
- Policies With Claims: Number of policies with at least one claim recorded against the coverage years in view. A policy with several claims counts once.
- Policies Without Claims: Number of policies with no claim recorded against the coverage years in view. With no year chosen this means no claim in the whole life of the policy. It is empty when you filter by details of a claim.
- Claims per Coverage Year: Number of claims divided by number of coverage years. It shows how often a year of cover leads to a claim. It is empty when you filter by details of a claim.
- Average Days to Close: Average number of days from the day a claim was opened to the day it was closed. Claims that are still open are left out.
- Total Loss: Loss payments, loss reserves, expense payments and expense reserves added together, for the claims recorded against the coverage years in view. A missing amount counts as zero. A policy without claims shows zero.
- Loss Payments: Money paid out for what happened. It is one of the four parts of total loss.
- Loss Reserves: Money set aside to pay for what happened. It is one of the four parts of total loss.
- Expense Payments: Money paid for handling claims. It is one of the four parts of total loss.
- Expense Reserves: Money set aside for handling claims. It is one of the four parts of total loss.
- Average Loss per Claim: Total loss divided by the number of claims in view. It is empty where there are no claims.
- Loss Ratio: Total loss divided by premium for the same coverage years. With no year chosen it covers the whole life of the policies. For a group of policies it is the group's total loss divided by the group's total premium, not the average of the separate ratios. A policy without claims has a loss ratio of zero. It is empty when you split or filter by details of a claim, because premium is not charged per claim.
- Claims by Event Date: Number of claims, placed on the calendar by the day the event happened. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- Claims by Opened Date: Number of claims, placed on the calendar by the day the claim was opened. Use it with the Date table. Everything outside this folder goes by coverage year instead.
- Claims by Closed Date: Number of closed claims, placed on the calendar by the day the claim was closed. Claims that are still open are left out. Use it with the Date table. Everything outside this folder goes by coverage year instead.

# Columns you can group by or filter by

Policy: One row for each insurance policy a customer bought from us. A renewed policy is still the same policy, so it has one row. Policies that have ended are included.
  Policy[Policy Number] text: The policy number on the contract. It is unique for each policy and does not change when the policy is renewed.
  Policy[Policy Start Date] date: First day of cover of the policy. This is the first day of its first coverage year.
  Policy[Policy End Date] date: Last day of cover of the policy. This is the last day of its last coverage year.
  Policy[Number of Coverage Years] integer: How many coverage years the policy has over its whole life. A policy that was never renewed has 1.
  Policy[Has Claims] text: Yes if at least one claim was ever recorded against the policy, over its whole life. No if there are none.

Policy Holder: The people who bought a policy, one row for each person. A person who was entered twice under different numbers (same first name, last name and birth date) appears once.
  Policy Holder[Policy Holder] text: The person who bought the policy. First name and last name, one row for each person. When two different people share both names, the birth date is added, for example Ann Lee (born 1970-01-31).
  Policy Holder[First Name] text: First name. People who share a first name are different people, so do not group by this column alone.
  Policy Holder[Last Name] text: Last name.
  Policy Holder[Birth Date] date: Date of birth. It is empty for one person who has no birth date in the source.
  Policy Holder[Person ID] integer: Number of the person. The same number in the Agent and Policy Holder tables means the same person. Records with the same first name, last name and birth date were entered twice and share one number.
  Policy Holder[Is Also Agent] text: Yes if this person also sold at least one policy as an agent. No if not.

Agent: The people who sold a policy, one row for each person. A person who was entered twice under different numbers (same first name, last name and birth date) appears once.
  Agent[Agent] text: The person who sold the policy. First name and last name, one row for each person. When two different people share both names, the birth date is added, for example Ann Lee (born 1970-01-31).
  Agent[First Name] text: First name. People who share a first name are different people, so do not group by this column alone.
  Agent[Last Name] text: Last name.
  Agent[Birth Date] date: Date of birth. It is empty for one person who has no birth date in the source.
  Agent[Person ID] integer: Number of the person. The same number in the Agent and Policy Holder tables means the same person. Records with the same first name, last name and birth date were entered twice and share one number.
  Agent[Is Also Policy Holder] text: Yes if this person also bought at least one policy as a policy holder. No if not.

Insured Location: Where the insured property is. It filters policies, their coverage years and their claims. Some places are a city, some are a street address in a city.
  Insured Location[City] text: City of the insured property.
  Insured Location[State] text: Full name of the US state, for example Texas.
  Insured Location[State Code] text: Two letter code of the US state, for example TX.
  Insured Location[Street Address] text: Street address of the insured property. It is empty when only the city is known, which is the case for almost all policies.
  Insured Location[Postal Code] text: Postal code that goes with the street address. It is empty when only the city is known.

Coverage Year: One row for each year of cover within a policy. Each coverage year has its own first day, last day and premium. A policy has one or more of them, and each renewal adds one.
  Coverage Year[Coverage Year] integer: The calendar year the coverage year starts in. A coverage year that runs from June 2019 to May 2020 is 2019.
  Coverage Year[Coverage Start Date] date: First day of the coverage year. This day is covered.
  Coverage Year[Coverage End Date] date: Last day of the coverage year. This day is covered.
  Coverage Year[Policy Year Number] integer: Which year of its policy this is. 1 is the first year, 2 is the year after the first renewal, and so on.

Claim: One row for each claim, which is a request for us to pay for something that happened. A claim belongs to the coverage year it is recorded against, whatever its own dates are.
  Claim[Claim Number] text: The company's own number for the claim. It is unique for each claim.
  Claim[Catastrophe] text: The kind of catastrophe that caused the claim: Hurricane, Tornado, Flood or Fire. No catastrophe means the claim is not linked to one.
  Claim[Event Date] date: The day it happened. This is the date that decides whether the claim is inside or outside the coverage dates.
  Claim[Opened Date] date: The day the claim was opened.
  Claim[Closed Date] date: The day the claim was closed. It is empty while the claim is still open.
  Claim[Claim Status] text: Open if the claim has no closed date. Closed if it has one.
  Claim[Outside Coverage Dates] text: Yes if the event happened before the first day or after the last day of the coverage year the claim is recorded against. No if it happened on or between those days.

Claim Amount: The amounts recorded for each claim, one row for each amount. A claim can have several amounts of the same type, and all of them count. Together they make the total loss.
  Claim Amount[Amount Type] text: What the amount is: Loss Payment, Loss Reserve, Expense Payment or Expense Reserve. A reserve is money set aside. Expense is the cost of handling the claim.
  Claim Amount[Paid or Reserved] text: Paid for the two payment types. Reserved for the two reserve types, which are money set aside.
  Claim Amount[Loss or Expense] text: Loss for the two loss types. Expense for the two expense types, which are the cost of handling the claim.

Date: Calendar with one row for each day. It filters by the first day of the coverage year, so a year here is the coverage year for premium, claims, total loss and loss ratio. Only the measures in the folder Claims by calendar date use the dates of the claims themselves.
  Date[Date] date: The day.
  Date[Year] integer: Calendar year of the day.
  Date[Quarter] text: Quarter of the calendar year, Q1 to Q4.
  Date[Month] text: Name of the month, for example January.
  Date[Year Month] text: Year and month together, for example 2019-06.
