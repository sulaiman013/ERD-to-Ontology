create or replace semantic view ACME.ACME_VIEW.INSURANCE_EXTRAS
	tables (
		POLICY as ACME.ACME_VIEW.POLICIES primary key (POLICY_KEY) comment='One row is one policy, renewals included.',
		POLICY_HOLDER as ACME.ACME_VIEW.POLICY_HOLDERS primary key (POLICY_HOLDER_KEY) comment='One row is one real person who bought a policy.',
		AGENT as ACME.ACME_VIEW.AGENTS primary key (AGENT_KEY) comment='One row is one real person who sold a policy.',
		LOCATION as ACME.ACME_STAR.DIM_LOCATION primary key (LOCATION_KEY) comment='One row is one place, a city or a street address in it.',
		CATASTROPHE as ACME.ACME_STAR.DIM_CATASTROPHE primary key (CATASTROPHE_KEY) comment='One row is one kind of catastrophe, or none.',
		AMOUNT_TYPE as ACME.ACME_STAR.DIM_AMOUNT_TYPE primary key (AMOUNT_TYPE_KEY) comment='One row is one of the four kinds of claim amount.',
		COVERAGE_YEAR as ACME.ACME_STAR.FACT_COVERAGE_YEAR primary key (COVERAGE_YEAR_KEY) unique (POLICY_KEY,COVERAGE_START_DATE) comment='One row is one year of cover within a policy.',
		CLAIM as ACME.ACME_STAR.FACT_CLAIM primary key (CLAIM_KEY) comment='One row is one claim.',
		CLAIM_AMOUNT as ACME.ACME_STAR.FACT_CLAIM_AMOUNT primary key (CLAIM_AMOUNT_KEY) comment='One row is one amount of one claim.',
		COVERAGE_CALENDAR as ACME.ACME_STAR.DIM_DATE primary key (CALENDAR_DATE) comment='The calendar of the first day of the coverage year.',
		EVENT_CALENDAR as ACME.ACME_STAR.DIM_DATE primary key (CALENDAR_DATE) comment='The calendar of the day it happened.',
		OPENED_CALENDAR as ACME.ACME_STAR.DIM_DATE primary key (CALENDAR_DATE) comment='The calendar of the day the claim was opened.',
		CLOSED_CALENDAR as ACME.ACME_STAR.DIM_DATE primary key (CALENDAR_DATE) comment='The calendar of the day the claim was closed.'
	)
	relationships (
		POLICY(AGENT_KEY) references AGENT(AGENT_KEY),
		POLICY(LOCATION_KEY) references LOCATION(LOCATION_KEY),
		POLICY(POLICY_HOLDER_KEY) references POLICY_HOLDER(POLICY_HOLDER_KEY),
		COVERAGE_YEAR(COVERAGE_START_DATE) references COVERAGE_CALENDAR(CALENDAR_DATE),
		COVERAGE_YEAR(POLICY_KEY) references POLICY(POLICY_KEY),
		CLAIM(CATASTROPHE_KEY) references CATASTROPHE(CATASTROPHE_KEY),
		CLAIM(CLOSED_DATE) references CLOSED_CALENDAR(CALENDAR_DATE),
		CLAIM(POLICY_KEY,COVERAGE_START_DATE) references COVERAGE_YEAR(POLICY_KEY,COVERAGE_START_DATE),
		CLAIM(EVENT_DATE) references EVENT_CALENDAR(CALENDAR_DATE),
		CLAIM(OPENED_DATE) references OPENED_CALENDAR(CALENDAR_DATE),
		CLAIM_AMOUNT(AMOUNT_TYPE_KEY) references AMOUNT_TYPE(AMOUNT_TYPE_KEY),
		CLAIM_AMOUNT(CLAIM_KEY) references CLAIM(CLAIM_KEY)
	)
	dimensions (
		POLICY.POLICY_NUMBER as policy.policy_number comment='The number on the contract. It stays the same when the policy is renewed.',
		POLICY.POLICY_START_DATE as policy.policy_start_date comment='First day of the first coverage year of the policy.',
		POLICY.POLICY_END_DATE as policy.policy_end_date comment='Last day of the last coverage year of the policy.',
		POLICY.NUMBER_OF_COVERAGE_YEARS as policy.number_of_coverage_years comment='How many coverage years the policy has in its whole life. 1 means never renewed.',
		POLICY.HAS_CLAIMS as policy.has_claims comment='Yes if the policy ever had a claim, in its whole life. No if it never had one.' sample_values ('No', 'Yes') is_enum,
		POLICY_HOLDER.POLICY_HOLDER as policy_holder.unique_name with synonyms=('customer','customers','policyholder','policy holders','client','clients','insured','the insured','buyer','PH','cust') comment='The person who bought the policy, first and last name. When two people share both names, the birth date is added, as in Ann Lee (born 1970-01-31).',
		POLICY_HOLDER.POLICY_HOLDER_FIRST_NAME as policy_holder.first_name comment='First name of the policy holder. Use it together with policy_holder.',
		POLICY_HOLDER.POLICY_HOLDER_LAST_NAME as policy_holder.last_name comment='Last name of the policy holder. Use it together with policy_holder.',
		POLICY_HOLDER.POLICY_HOLDER_BIRTH_DATE as policy_holder.birth_date comment='Birth date of the policy holder. Empty for one person.',
		POLICY_HOLDER.POLICY_HOLDER_PERSON_ID as policy_holder.person_number comment='Number of the person who bought the policy. The same number as agent_person_id means the same person.',
		POLICY_HOLDER.POLICY_HOLDER_IS_ALSO_AGENT as policy_holder.sold_a_policy comment='Yes if this person also sold at least one policy. No if not.' sample_values ('No', 'Yes') is_enum,
		AGENT.AGENT as agent.unique_name with synonyms=('agent','agents','seller','sales rep','rep','salesperson','salesman','producer','broker','sales team','AG') comment='The person who sold the policy, first and last name. When two people share both names, the birth date is added, as in Ann Lee (born 1970-01-31).',
		AGENT.AGENT_FIRST_NAME as agent.first_name comment='First name of the agent. Use it together with agent.',
		AGENT.AGENT_LAST_NAME as agent.last_name comment='Last name of the agent. Use it together with agent.',
		AGENT.AGENT_BIRTH_DATE as agent.birth_date comment='Birth date of the agent. Empty for one person.',
		AGENT.AGENT_PERSON_ID as agent.person_number comment='Number of the person who sold the policy. The same number as policy_holder_person_id means the same person.',
		AGENT.AGENT_IS_ALSO_POLICY_HOLDER as agent.bought_a_policy comment='Yes if this person also bought at least one policy. No if not.' sample_values ('No', 'Yes') is_enum,
		LOCATION.CITY as location.city comment='City of the insured property.' sample_values ('Austin', 'Baton Rouge', 'Corpus Christi', 'Dallas', 'Houston', 'Jackson', 'Little Rock', 'Mobile', 'New Orleans', 'Oklahoma City', 'Orlando', 'Tampa', 'Tulsa', 'Wichita') is_enum,
		LOCATION.STATE as location.state comment='Full name of the US state of the insured property, for example Texas.' sample_values ('Alabama', 'Arkansas', 'Florida', 'Kansas', 'Louisiana', 'Mississippi', 'Oklahoma', 'Texas') is_enum,
		LOCATION.STATE_CODE as location.state_code comment='Two letter code of the same state, for example TX.' sample_values ('AL', 'AR', 'FL', 'KS', 'LA', 'MS', 'OK', 'TX') is_enum,
		LOCATION.STREET_ADDRESS as location.street_address comment='Street address of the insured property. Empty for almost all policies.',
		LOCATION.POSTAL_CODE as location.postal_code comment='Postal code of the street address. Empty for almost all policies.',
		CATASTROPHE.CATASTROPHE as catastrophe.catastrophe with synonyms=('cat','cats','cat claim','cat claims','CAT loss','disaster','disasters','natural disaster','nat cat','cause of loss','peril','perils','what caused it','non-cat','fire','fires','fire damage','blaze','blazes','burned down','wildfire') comment='The kind of catastrophe that caused the claim: Hurricane, Tornado, Flood or Fire. No catastrophe means the claim is not linked to one.' sample_values ('Fire', 'Flood', 'Hurricane', 'No catastrophe', 'Tornado') is_enum,
		AMOUNT_TYPE.AMOUNT_TYPE as amount_type.amount_type comment='Loss payment, Loss reserve, Expense payment or Expense reserve.' sample_values ('Expense payment', 'Expense reserve', 'Loss payment', 'Loss reserve') is_enum,
		AMOUNT_TYPE.PAID_OR_RESERVED as amount_type.paid_or_reserved comment='Paid for the two payments. Reserved for the two reserves, money set aside.' sample_values ('Paid', 'Reserved') is_enum,
		AMOUNT_TYPE.LOSS_OR_EXPENSE as amount_type.loss_or_expense comment='Loss for what happened. Expense for the cost of handling the claim.' sample_values ('Expense', 'Loss') is_enum,
		COVERAGE_YEAR.COVERAGE_YEAR as YEAR(coverage_year.coverage_start_date) with synonyms=('cover year','policy year','CY','coverage period','policy period','term','policy term','year of cover','insurance year','underwriting year') comment='The calendar year the coverage year starts in. June 2019 to May 2020 is 2019.',
		COVERAGE_YEAR.COVERAGE_START_DATE as coverage_year.coverage_start_date comment='First day of the coverage year. This day is covered.',
		COVERAGE_YEAR.COVERAGE_END_DATE as coverage_year.coverage_end_date comment='Last day of the coverage year. This day is covered.',
		COVERAGE_YEAR.POLICY_YEAR_NUMBER as coverage_year.policy_year_number comment='Which year of its policy this is. 1 is the first year, 2 the first renewal.',
		CLAIM.CLAIM_NUMBER as claim.claim_number comment='The number of the claim.',
		CLAIM.EVENT_DATE as claim.event_date comment='The day it happened.',
		CLAIM.REPORTED_DATE as claim.reported_date comment='The day the claim was reported to us. It was never recorded: the column is empty in every row. The day a claim was opened is not the day it was reported.',
		CLAIM.OPENED_DATE as claim.opened_date comment='The day the claim was opened.',
		CLAIM.CLOSED_DATE as claim.closed_date comment='The day the claim was closed. Empty while the claim is open.',
		CLAIM.CLAIM_STATUS as claim.claim_status comment='Open if the claim has no closed date. Closed if it has one.' sample_values ('Closed', 'Open') is_enum,
		CLAIM.OUTSIDE_COVERAGE_DATES as CASE WHEN claim.is_outside_coverage_dates THEN 'Yes' WHEN NOT claim.is_outside_coverage_dates THEN 'No' END comment='Yes if it happened before the first day or after the last day of the coverage year the claim is recorded against. No if not.' sample_values ('No', 'Yes') is_enum,
		COVERAGE_CALENDAR.COVERAGE_QUARTER as CONCAT('Q', coverage_calendar.quarter) comment='The quarter, Q1 to Q4 of any year, of the first day of the coverage year.' sample_values ('Q1', 'Q2', 'Q3', 'Q4') is_enum,
		COVERAGE_CALENDAR.COVERAGE_MONTH as coverage_calendar.month_name comment='The name of the month, of any year, of the first day of the coverage year.' sample_values ('April', 'August', 'December', 'February', 'January', 'July', 'June', 'March', 'May', 'November', 'October', 'September') is_enum,
		COVERAGE_CALENDAR.COVERAGE_YEAR_MONTH as coverage_calendar.year_month comment='Year and month together, for example 2019-06, of the first day of the coverage year.',
		EVENT_CALENDAR.EVENT_YEAR as event_calendar.year comment='The calendar year of the day it happened.',
		EVENT_CALENDAR.EVENT_QUARTER as CONCAT('Q', event_calendar.quarter) comment='The quarter, Q1 to Q4 of any year, of the day it happened.',
		EVENT_CALENDAR.EVENT_MONTH as event_calendar.month_name comment='The name of the month, of any year, of the day it happened.',
		EVENT_CALENDAR.EVENT_YEAR_MONTH as event_calendar.year_month comment='Year and month together, for example 2019-06, of the day it happened.',
		OPENED_CALENDAR.OPENED_YEAR as opened_calendar.year comment='The calendar year of the day the claim was opened.',
		OPENED_CALENDAR.OPENED_QUARTER as CONCAT('Q', opened_calendar.quarter) comment='The quarter, Q1 to Q4 of any year, of the day the claim was opened.',
		OPENED_CALENDAR.OPENED_MONTH as opened_calendar.month_name comment='The name of the month, of any year, of the day the claim was opened.',
		OPENED_CALENDAR.OPENED_YEAR_MONTH as opened_calendar.year_month comment='Year and month together, for example 2019-06, of the day the claim was opened.',
		CLOSED_CALENDAR.CLOSED_YEAR as closed_calendar.year comment='The calendar year of the day the claim was closed.',
		CLOSED_CALENDAR.CLOSED_QUARTER as CONCAT('Q', closed_calendar.quarter) comment='The quarter, Q1 to Q4 of any year, of the day the claim was closed.',
		CLOSED_CALENDAR.CLOSED_MONTH as closed_calendar.month_name comment='The name of the month, of any year, of the day the claim was closed.',
		CLOSED_CALENDAR.CLOSED_YEAR_MONTH as closed_calendar.year_month comment='Year and month together, for example 2019-06, of the day the claim was closed.'
	)
	metrics (
		COVERAGE_YEAR.TOTAL_PREMIUM as SUM(coverage_year.premium) with synonyms=('premiums','prem','revenue','income','turnover','sales volume','GWP','gross written premium','written premium','what customers pay','money in','top line','annual premium') comment='What customers pay for their cover. It is not the most we would pay out. Not by claim details.',
		COVERAGE_YEAR.TOTAL_COVERAGE_LIMIT non additive by (COVERAGE_YEAR.COVERAGE_YEAR asc nulls last) as SUM(coverage_year.coverage_limit) with synonyms=('coverage limit','policy limit','limit','sum insured','insured value','insured amount','exposure','TIV','total insured value','maximum payout','max payout','worst case','how much are they covered for','coverage amount','max we pay') comment='The most we would pay out. It is not premium. It is one promise that is renewed every year, so it is never added up over coverage years: each group shows its latest coverage year. For the cover on one day, take the coverage years that hold on that day, split them by policy_number and add up the rows. Not by claim details. Do not add up its rows.',
		COVERAGE_YEAR.POLICY_COUNT as COUNT(DISTINCT coverage_year.policy_key) with synonyms=('policies','contract','contracts','insurance','pol','policy number','insurance contract','our book','portfolio','book of business') comment='Number of policies. A renewed policy counts once, and ended policies count. In a year, it is the policies with a coverage year that starts in that year. Split by a detail of a claim, it is the policies that have such a claim. Do not add up its rows.',
		COVERAGE_YEAR.COVERAGE_YEAR_COUNT as COUNT(coverage_year.coverage_year_key) comment='Number of coverage years, the single years of cover within policies. Split by a detail of a claim, it is the years that have such a claim.',
		POLICY.AVERAGE_POLICY_SIZE as AVG(policy.whole_life_premium) comment='Average premium a policy brings in over its whole life. If you choose a year, it takes the policies with cover in that year and still counts their whole life. Not by claim details. Do not add up its rows.',
		COVERAGE_YEAR.AVERAGE_PREMIUM_PER_COVERAGE_YEAR as AVG(coverage_year.premium) comment='Average premium of one single year of cover. It is not the policy size. Not by claim details. Do not add up its rows.',
		CLAIM.CLAIM_COUNT as COUNT(claim.claim_key) with synonyms=('claims','case','cases','clm','damage report','claim file','file','loss event','incident','how many claims','accident') comment='Number of claims, in the coverage year they are recorded against. Split by type of amount, a claim counts once under each type it has.',
		CLAIM.OPEN_CLAIM_COUNT as COUNT_IF(claim.claim_status = 'Open') with synonyms=('open','open claims','pending','pending claims','outstanding claims','unresolved','unsettled','still open','backlog','not closed','in progress','open cases','claim status','closed claim','settled') comment='Number of claims that have no closed date.',
		CLAIM.CLAIMS_OUTSIDE_COVERAGE_DATES as COUNT_IF(claim.is_outside_coverage_dates) with synonyms=('not covered','outside coverage','out of cover','before the policy started','after the policy ran out','after it expired','expired contract','happened too late','happened too early','uncovered claim','late event','outside policy period','coverage gap','should not have been paid','invalid claim') comment='Number of claims where it happened before the first day or after the last day of the coverage year they are recorded against. Both days are covered.',
		CLAIM.POLICIES_WITH_CLAIMS as COUNT(DISTINCT claim.policy_key) comment='Number of policies with at least one claim. A policy with several claims counts once. In a year, it is the policies with a claim recorded against that year. Do not add up its rows.',
		POLICIES_WITHOUT_CLAIMS as COALESCE(coverage_year.policy_count, 0) - COALESCE(claim.policies_with_claims, 0) with synonyms=('claim free','claims-free','no claims','clean policies','never had a claim','without a claim','zero claims','good customers','loss free','no claim bonus') comment='Number of policies with no claim. With no year chosen, that is no claim in their whole life. In a year, it is no claim recorded against that year. It is policy_count - policies_with_claims. Not by claim details. Do not add up its rows.',
		CLAIMS_PER_COVERAGE_YEAR as COALESCE(claim.claim_count, 0) / NULLIF(coverage_year.coverage_year_count, 0) comment='Number of claims divided by number of coverage years. It shows how often a year of cover leads to a claim. It is claim_count / coverage_year_count. Not by claim details. Do not add up its rows.',
		CLAIM.AVERAGE_DAYS_TO_CLOSE as AVG(claim.days_to_close) with synonyms=('days to close','how long do claims take','claim duration','processing time','handling time','turnaround','cycle time','settlement time','speed of claims','slow claims','time to settle','time to pay') comment='Average number of days from the day a claim was opened to the day it was closed. Claims that are still open are left out. Do not add up its rows.',
		CLAIM_AMOUNT.TOTAL_LOSS as SUM(claim_amount.amount) with synonyms=('claims cost','cost of claims','claim costs','losses','incurred','incurred loss','total incurred','damage','what claims cost us','how much did we lose','burn','expensive claims','cost') comment='Loss payments, loss reserves, expense payments and expense reserves together. A policy without claims has a total loss of zero.',
		CLAIM_AMOUNT.LOSS_PAYMENTS as SUM(CASE WHEN amount_type.amount_type = 'Loss payment' THEN claim_amount.amount END) comment='Money paid out for what happened. One of the four parts of total loss.',
		CLAIM_AMOUNT.LOSS_RESERVES as SUM(CASE WHEN amount_type.amount_type = 'Loss reserve' THEN claim_amount.amount END) comment='Money set aside for what happened. One of the four parts of total loss.',
		CLAIM_AMOUNT.EXPENSE_PAYMENTS as SUM(CASE WHEN amount_type.amount_type = 'Expense payment' THEN claim_amount.amount END) comment='Money paid for handling claims. One of the four parts of total loss.',
		CLAIM_AMOUNT.EXPENSE_RESERVES as SUM(CASE WHEN amount_type.amount_type = 'Expense reserve' THEN claim_amount.amount END) comment='Money set aside for handling claims. One of the four parts of total loss.',
		AVERAGE_LOSS_PER_CLAIM as COALESCE(claim_amount.total_loss, 0) / NULLIF(claim.claim_count, 0) comment='Total loss divided by the number of claims. Empty where there are no claims. It is total_loss / claim_count. Do not add up its rows.',
		LOSS_RATIO as COALESCE(claim_amount.total_loss, 0) / NULLIF(coverage_year.total_premium, 0) with synonyms=('LR','loss ratios','claims ratio','loss to premium','burning cost','profitability','profitable','performance of the book','how well are we doing','unprofitable','losses vs premium') comment='Total loss divided by premium, for the same coverage years. 0.43 means 43 percent. With no year chosen, it covers the whole life of the policies. A policy without claims has a loss ratio of zero. It is total_loss / total_premium. Not by claim details. Do not add up its rows.',
		CLAIM.CLAIMS_BY_EVENT_DATE as COUNT(claim.event_date) comment='Number of claims, by the day it happened. Split it by event_year, event_quarter, event_month or event_year_month.',
		CLAIM.CLAIMS_BY_OPENED_DATE as COUNT(claim.opened_date) comment='Number of claims, by the day the claim was opened. Split it by opened_year, opened_quarter, opened_month or opened_year_month.',
		CLAIM.CLAIMS_BY_CLOSED_DATE as COUNT(claim.closed_date) comment='Number of closed claims, by the day the claim was closed. Split it by closed_year, closed_quarter, closed_month or closed_year_month. Claims that are still open are left out.'
	)
	comment='What our numbers mean. Premium, policies, claims and losses of an insurance company.'
	ai_sql_generation 'Active policy: A policy that has cover on a given day. Always name the day. New business: Policies sold for the first time, as opposed to renewals. New deals, in everyday words. Which year is meant: "In 2022" can be the coverage year, or the year a claim happened, was opened or was closed. The coverage year is the usual one here. Storm and weather: A storm is a hurricane or a tornado. Weather is a storm or a flood. Fire is neither. Paid out: Money that has already left the house, as opposed to money set aside. Size: big and small: What big and small mean here, and who our top or most important clients are. The size of a policy is the premium it brings in over its whole life. Best and worst: Best has no fixed meaning here. For agents it usually means the most premium, but a good loss ratio is just as fair. Same person, entered twice: Some people were entered twice under different numbers. Same first name, last name and birth date means one person.'
	ai_question_categorization 'Where our data begins and ends: The first day is 1 January 2015, the last day is 31 December 2024. Nothing before or after is recorded. 2024 is not final: Claims for coverage years that started in 2024 are still missing, so their losses and loss ratio look too good. Profit and running costs: We only have the costs of claims. Salaries, commission, tax and everything else is missing, so there is no profit. What we do not know about a claim: Details of claims that people ask for but that are not recorded. What we do not know about people and policies: Details of customers, agents, policies and insured property that people ask for but that are not recorded. Zero, none and not known: Three different answers. Zero is a fact, not known is a gap in our data.'
	ai_verified_queries (
		SHARE_OF_EACH_CITY AS ( 
QUESTION 'What is the share of each city in the coverage years?' 
SQL 'SELECT city, coverage_year_count / SUM(coverage_year_count) OVER () AS share FROM SEMANTIC_VIEW(acme_view.insurance_extras DIMENSIONS location.city METRICS coverage_year.coverage_year_count) ORDER BY share DESC'),
		CITIES_WITH_LARGE_POLICIES AS ( 
QUESTION 'How many cities have an average policy size above 50,000?' 
SQL 'SELECT COUNT(*) AS cities FROM SEMANTIC_VIEW(acme_view.insurance_extras DIMENSIONS location.city METRICS policy.average_policy_size) WHERE average_policy_size > 50000'),
		AGENTS_WITH_A_HIGH_LOSS_RATIO AS ( 
QUESTION 'Which five agents had the highest loss ratio above 50 percent in Texas and Kansas since 2019?' 
SQL 'SELECT * FROM SEMANTIC_VIEW(acme_view.insurance_extras DIMENSIONS agent.agent METRICS claim_amount.total_loss, loss_ratio WHERE location.state IN (''Texas'', ''Kansas'') AND coverage_year.coverage_year >= 2019) WHERE loss_ratio > 0.5 ORDER BY loss_ratio DESC LIMIT 5')
	);
