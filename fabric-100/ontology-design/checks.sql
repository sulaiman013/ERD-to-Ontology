-- The proofs for model.yml. To be run on the helper tables (acme_things) and the star, before the freeze and after every change.
--
-- Part A, checks:             every statement gives one line: check_id, about, wrong. wrong has to be 0.
-- Part B, practice questions: our own, written on 2026-12-27 by somebody who has never seen a question of the test.
--                             Each says which things, relationships and rules it needs and what a good answer does.
-- The SQL runs as it stands in DuckDB and is written for T-SQL too (no FILTER, no LIMIT, no arrays). Raw and clean are read only where a gap has to be proven.


-- =====================================================================================================================
-- A1. The key of every type: never empty, never twice
-- =====================================================================================================================
SELECT 'K01' AS check_id, 'Person: the key' AS about, COUNT(*) - COUNT(DISTINCT person_number) AS wrong FROM acme_things.person;
SELECT 'K02' AS check_id, 'Policy: the key' AS about, COUNT(*) - COUNT(DISTINCT policy_number) AS wrong FROM acme_things.policy;
SELECT 'K03' AS check_id, 'Coverage Year: the key' AS about, COUNT(*) - COUNT(DISTINCT coverage_year_number) AS wrong FROM acme_things.coverage_year;
SELECT 'K04' AS check_id, 'Place: the key' AS about, COUNT(*) - COUNT(DISTINCT location_key) AS wrong FROM acme_star.dim_location;
SELECT 'K05' AS check_id, 'Claim: the key' AS about, COUNT(*) - COUNT(DISTINCT claim_number) AS wrong FROM acme_things.claim;
SELECT 'K06' AS check_id, 'Catastrophe: the key' AS about, COUNT(*) - COUNT(DISTINCT catastrophe) AS wrong FROM acme_star.dim_catastrophe;
SELECT 'K07' AS check_id, 'Loss Payment: the key' AS about, COUNT(*) - COUNT(DISTINCT loss_payment_number) AS wrong FROM acme_things.loss_payment;
SELECT 'K08' AS check_id, 'Loss Reserve: the key' AS about, COUNT(*) - COUNT(DISTINCT loss_reserve_number) AS wrong FROM acme_things.loss_reserve;
SELECT 'K09' AS check_id, 'Expense Payment: the key' AS about, COUNT(*) - COUNT(DISTINCT expense_payment_number) AS wrong FROM acme_things.expense_payment;
SELECT 'K10' AS check_id, 'Expense Reserve: the key' AS about, COUNT(*) - COUNT(DISTINCT expense_reserve_number) AS wrong FROM acme_things.expense_reserve;

-- =====================================================================================================================
-- A2. Nothing lost and nothing doubled between the star and the helper tables: rows and money
-- =====================================================================================================================
SELECT 'N01' AS check_id, 'Person: as many as real people in the cleaned data' AS about,
       ABS((SELECT COUNT(*) FROM acme_things.person) - (SELECT COUNT(DISTINCT person_number) FROM acme_clean.person)) AS wrong;
SELECT 'N02' AS check_id, 'Policy: as many as in the star' AS about, ABS((SELECT COUNT(*) FROM acme_things.policy) - (SELECT COUNT(*) FROM acme_star.dim_policy)) AS wrong;
SELECT 'N03' AS check_id, 'Coverage Year: as many as in the star' AS about, ABS((SELECT COUNT(*) FROM acme_things.coverage_year) - (SELECT COUNT(*) FROM acme_star.fact_coverage_year)) AS wrong;
SELECT 'N04' AS check_id, 'Claim: as many as in the star' AS about, ABS((SELECT COUNT(*) FROM acme_things.claim) - (SELECT COUNT(*) FROM acme_star.fact_claim)) AS wrong;
SELECT 'N05' AS check_id, 'The four kinds of money: as many amounts as in the star' AS about,
       ABS((SELECT COUNT(*) FROM acme_things.loss_payment) + (SELECT COUNT(*) FROM acme_things.loss_reserve) + (SELECT COUNT(*) FROM acme_things.expense_payment)
         + (SELECT COUNT(*) FROM acme_things.expense_reserve) - (SELECT COUNT(*) FROM acme_star.fact_claim_amount)) AS wrong;
SELECT 'N06' AS check_id, 'Money as double: the premium is the same to the cent' AS about,
       CASE WHEN ABS((SELECT SUM(premium) FROM acme_things.coverage_year) - (SELECT CAST(SUM(premium) AS DOUBLE PRECISION) FROM acme_star.fact_coverage_year)) < 0.005 THEN 0 ELSE 1 END AS wrong;
SELECT 'N07' AS check_id, 'Money as double: the cover limit is the same to the cent' AS about,
       CASE WHEN ABS((SELECT SUM(cover_limit) FROM acme_things.coverage_year) - (SELECT CAST(SUM(coverage_limit) AS DOUBLE PRECISION) FROM acme_star.fact_coverage_year)) < 0.005 THEN 0 ELSE 1 END AS wrong;
SELECT 'N08' AS check_id, 'Money as double: the four kinds are together the total loss of the star' AS about,
       CASE WHEN ABS((SELECT SUM(paid_amount) FROM acme_things.loss_payment) + (SELECT SUM(reserved_amount) FROM acme_things.loss_reserve) + (SELECT SUM(paid_amount) FROM acme_things.expense_payment)
         + (SELECT SUM(reserved_amount) FROM acme_things.expense_reserve) - (SELECT CAST(SUM(amount) AS DOUBLE PRECISION) FROM acme_star.fact_claim_amount)) < 0.005 THEN 0 ELSE 1 END AS wrong;
SELECT 'N09' AS check_id, 'The premium does not grow on the way from Coverage Year over Policy to Person and Place' AS about,
       CASE WHEN ABS((SELECT SUM(premium) FROM acme_things.coverage_year)
         - (SELECT SUM(cover.premium) FROM acme_things.coverage_year AS cover JOIN acme_things.policy AS policy ON policy.policy_number = cover.policy_number
            JOIN acme_things.person AS holder ON holder.person_number = policy.policy_holder_number JOIN acme_things.person AS agent ON agent.person_number = policy.agent_number
            JOIN acme_star.dim_location AS place ON place.location_key = policy.place_number)) < 0.005 THEN 0 ELSE 1 END AS wrong;

-- =====================================================================================================================
-- A3. Every relationship: a partner for everybody on the many side, and the numbers that how_many tells
-- =====================================================================================================================
SELECT 'R01' AS check_id, 'belongs to policy: every coverage year has its policy, every policy has at least one' AS about,
       (SELECT COUNT(*) FROM acme_things.coverage_year WHERE policy_number IS NULL OR policy_number NOT IN (SELECT policy_number FROM acme_things.policy))
     + (SELECT COUNT(*) FROM acme_things.policy WHERE policy_number NOT IN (SELECT policy_number FROM acme_things.coverage_year)) AS wrong;
SELECT 'R02' AS check_id, 'has policy holder: every policy has one, and it is a person' AS about,
       (SELECT COUNT(*) FROM acme_things.policy WHERE policy_holder_number IS NULL OR policy_holder_number NOT IN (SELECT person_number FROM acme_things.person))
     + (SELECT COUNT(*) FROM (SELECT policy_key FROM acme_star.fact_coverage_year GROUP BY policy_key HAVING COUNT(DISTINCT policy_holder_key) > 1) AS two) AS wrong;
SELECT 'R03' AS check_id, 'was sold by agent: every policy has one, and it is a person' AS about,
       (SELECT COUNT(*) FROM acme_things.policy WHERE agent_number IS NULL OR agent_number NOT IN (SELECT person_number FROM acme_things.person))
     + (SELECT COUNT(*) FROM (SELECT policy_key FROM acme_star.fact_coverage_year GROUP BY policy_key HAVING COUNT(DISTINCT agent_key) > 1) AS two) AS wrong;
SELECT 'R04' AS check_id, 'insures property in: every policy has one place in all its years' AS about,
       (SELECT COUNT(*) FROM acme_things.policy WHERE place_number IS NULL OR place_number NOT IN (SELECT location_key FROM acme_star.dim_location))
     + (SELECT COUNT(*) FROM (SELECT policy_key FROM acme_star.fact_coverage_year GROUP BY policy_key HAVING COUNT(DISTINCT location_key) > 1) AS two) AS wrong;
SELECT 'R05' AS check_id, 'is recorded against: every claim has one coverage year' AS about,
       (SELECT COUNT(*) FROM acme_things.claim WHERE coverage_year_number IS NULL OR coverage_year_number NOT IN (SELECT coverage_year_number FROM acme_things.coverage_year))
     + (SELECT COUNT(*) FROM (SELECT Claim_Identifier FROM acme_raw.Claim_Coverage GROUP BY Claim_Identifier HAVING COUNT(*) > 1) AS two) AS wrong;
SELECT 'R06' AS check_id, 'is linked to catastrophe: every claim has an entry of the list' AS about,
       COUNT(*) AS wrong FROM acme_things.claim WHERE catastrophe IS NULL OR catastrophe NOT IN (SELECT catastrophe FROM acme_star.dim_catastrophe);
SELECT 'R07' AS check_id, 'pays for damage of: every loss payment has its claim. Some claims have none, one or several' AS about,
       (SELECT COUNT(*) FROM acme_things.loss_payment WHERE claim_number IS NULL OR claim_number NOT IN (SELECT claim_number FROM acme_things.claim))
     + CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim WHERE claim_number NOT IN (SELECT claim_number FROM acme_things.loss_payment))
             AND EXISTS (SELECT claim_number FROM acme_things.loss_payment GROUP BY claim_number HAVING COUNT(*) > 1) THEN 0 ELSE 1 END AS wrong;
SELECT 'R08' AS check_id, 'is set aside for damage of: every claim has exactly one loss reserve' AS about,
       (SELECT COUNT(*) FROM acme_things.claim WHERE claim_number NOT IN (SELECT claim_number FROM acme_things.loss_reserve))
     + (SELECT COUNT(*) - COUNT(DISTINCT claim_number) FROM acme_things.loss_reserve) AS wrong;
SELECT 'R09' AS check_id, 'pays for handling of: a claim has none or one' AS about,
       (SELECT COUNT(*) FROM acme_things.expense_payment WHERE claim_number NOT IN (SELECT claim_number FROM acme_things.claim))
     + (SELECT COUNT(*) - COUNT(DISTINCT claim_number) FROM acme_things.expense_payment)
     + CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim WHERE claim_number NOT IN (SELECT claim_number FROM acme_things.expense_payment)) THEN 0 ELSE 1 END AS wrong;
SELECT 'R10' AS check_id, 'is set aside for handling of: every claim has exactly one expense reserve' AS about,
       (SELECT COUNT(*) FROM acme_things.claim WHERE claim_number NOT IN (SELECT claim_number FROM acme_things.expense_reserve))
     + (SELECT COUNT(*) - COUNT(DISTINCT claim_number) FROM acme_things.expense_reserve) AS wrong;
SELECT 'R11' AS check_id, 'One path: the short cuts of the star (claim to policy, people, place) lead to the same as the way over the coverage year' AS about,
       COUNT(*) AS wrong
FROM acme_star.fact_claim AS short
JOIN acme_star.dim_policy AS star_policy ON star_policy.policy_key = short.policy_key
JOIN acme_things.claim AS claim ON claim.claim_number = short.claim_number
JOIN acme_things.coverage_year AS cover ON cover.coverage_year_number = claim.coverage_year_number
JOIN acme_things.policy AS policy ON policy.policy_number = cover.policy_number
WHERE policy.policy_number <> star_policy.policy_number OR policy.policy_holder_number <> short.policy_holder_key OR policy.agent_number <> short.agent_key OR policy.place_number <> short.location_key;

-- =====================================================================================================================
-- A4. The definitions of the properties
-- =====================================================================================================================
SELECT 'D01' AS check_id, 'PersonNumber: same first name, last name and birth date is never two people' AS about,
       COUNT(*) AS wrong FROM (SELECT first_name, last_name, birth_date FROM acme_things.person WHERE birth_date IS NOT NULL GROUP BY first_name, last_name, birth_date HAVING COUNT(*) > 1) AS twice;
SELECT 'D02' AS check_id, 'PersonNumber: some people were entered twice' AS about,
       CASE WHEN (SELECT COUNT(*) FROM acme_clean.person) > (SELECT COUNT(DISTINCT person_number) FROM acme_clean.person) THEN 0 ELSE 1 END AS wrong;
SELECT 'D03' AS check_id, 'PolicyNumber: it stays the same when the policy is renewed, one number in the source for each policy' AS about,
       COUNT(*) - COUNT(DISTINCT Policy_Number) AS wrong FROM acme_raw.Policy;
SELECT 'D04' AS check_id, 'PolicyStartDate, PolicyEndDate, NumberOfCoverageYears: first day, last day and number of the coverage years' AS about, COUNT(*) AS wrong
FROM acme_things.policy AS policy
JOIN (SELECT policy_number, MIN(coverage_start_date) AS first_day, MAX(coverage_end_date) AS last_day, COUNT(*) AS years FROM acme_things.coverage_year GROUP BY policy_number) AS cover
  ON cover.policy_number = policy.policy_number
WHERE cover.first_day <> policy.policy_start_date OR cover.last_day <> policy.policy_end_date OR cover.years <> policy.number_of_coverage_years;
SELECT 'D05' AS check_id, 'StartYear is the calendar year of the first day. Most coverage years end in the next one' AS about,
       SUM(CASE WHEN start_year <> YEAR(coverage_start_date) THEN 1 ELSE 0 END)
     + CASE WHEN 2 * SUM(CASE WHEN YEAR(coverage_end_date) > start_year THEN 1 ELSE 0 END) > COUNT(*) THEN 0 ELSE 1 END AS wrong FROM acme_things.coverage_year;
SELECT 'D06' AS check_id, 'PolicyYearNumber: 1 is the first year, then one more for each renewal' AS about, COUNT(*) AS wrong
FROM (SELECT policy_year_number, ROW_NUMBER() OVER (PARTITION BY policy_number ORDER BY coverage_start_date) AS place_in_line FROM acme_things.coverage_year) AS numbered
WHERE policy_year_number <> place_in_line;
SELECT 'D07' AS check_id, 'Premium: every coverage year has its own, above zero and below the cover limit' AS about,
       COUNT(*) AS wrong FROM acme_things.coverage_year WHERE premium IS NULL OR premium <= 0 OR cover_limit IS NULL OR premium >= cover_limit;
SELECT 'D08' AS check_id, 'CoverLimit: one promise that is stored again, the same in every year of a policy' AS about,
       COUNT(*) AS wrong FROM (SELECT policy_number FROM acme_things.coverage_year GROUP BY policy_number HAVING COUNT(DISTINCT cover_limit) > 1) AS changed;
SELECT 'D09' AS check_id, 'City, State, StateCode: always filled, one code for each state' AS about,
       (SELECT COUNT(*) FROM acme_star.dim_location WHERE city IS NULL OR state IS NULL OR state_code IS NULL)
     + (SELECT COUNT(*) FROM (SELECT state FROM acme_star.dim_location GROUP BY state HAVING COUNT(DISTINCT state_code) > 1) AS two) AS wrong;
SELECT 'D10' AS check_id, 'StreetAddress and PostalCode: both or none, and known for only a few policies (below 5 in 100)' AS about,
       (SELECT COUNT(*) FROM acme_star.dim_location WHERE (street_address IS NULL AND postal_code IS NOT NULL) OR (street_address IS NOT NULL AND postal_code IS NULL))
     + CASE WHEN 20 * (SELECT COUNT(*) FROM acme_things.policy AS policy JOIN acme_star.dim_location AS place ON place.location_key = policy.place_number WHERE place.street_address IS NOT NULL)
              < (SELECT COUNT(*) FROM acme_things.policy) THEN 0 ELSE 1 END AS wrong;
SELECT 'D11' AS check_id, 'EventDate and OpenedDate are never empty, ReportedDate is always empty' AS about,
       COUNT(*) AS wrong FROM acme_things.claim WHERE event_date IS NULL OR opened_date IS NULL OR reported_date IS NOT NULL;
SELECT 'D12' AS check_id, 'OpenedDate on or after EventDate, ClosedDate on or after OpenedDate' AS about,
       COUNT(*) AS wrong FROM acme_things.claim WHERE opened_date < event_date OR closed_date < opened_date;
SELECT 'D13' AS check_id, 'ClaimStatus: two states only, and an empty ClosedDate means open' AS about,
       COUNT(*) AS wrong FROM acme_things.claim WHERE claim_status NOT IN ('Open', 'Closed') OR (claim_status = 'Open' AND closed_date IS NOT NULL) OR (claim_status = 'Closed' AND closed_date IS NULL);
SELECT 'D14' AS check_id, 'DaysToClose: the days from opening to closing, empty while the claim is open' AS about, COUNT(*) AS wrong
FROM (SELECT claim.claim_number, claim.days_to_close, claim.closed_date, COUNT(day.calendar_date) AS days
      FROM acme_things.claim AS claim LEFT JOIN acme_star.dim_date AS day ON day.calendar_date > claim.opened_date AND day.calendar_date <= claim.closed_date
      GROUP BY claim.claim_number, claim.days_to_close, claim.closed_date) AS counted
WHERE (closed_date IS NULL AND days_to_close IS NOT NULL) OR (closed_date IS NOT NULL AND (days_to_close IS NULL OR days_to_close <> days));
SELECT 'D15' AS check_id, 'OutsideCoverageDates: the event before the first or after the last day of the coverage year of the claim, both days covered' AS about, COUNT(*) AS wrong
FROM acme_things.claim AS claim JOIN acme_things.coverage_year AS cover ON cover.coverage_year_number = claim.coverage_year_number
WHERE CASE WHEN claim.event_date < cover.coverage_start_date OR claim.event_date > cover.coverage_end_date THEN 1 ELSE 0 END <> CAST(claim.outside_coverage_dates AS INT);
SELECT 'D16' AS check_id, 'CatastropheKind: the four kinds and No catastrophe, nothing else' AS about,
       (SELECT COUNT(*) FROM acme_star.dim_catastrophe WHERE catastrophe NOT IN ('Hurricane', 'Tornado', 'Flood', 'Fire', 'No catastrophe')) + ABS(5 - (SELECT COUNT(*) FROM acme_star.dim_catastrophe)) AS wrong;
SELECT 'D17' AS check_id, 'PaidAmount and ReservedAmount: never empty, never below zero' AS about,
       (SELECT COUNT(*) FROM acme_things.loss_payment WHERE paid_amount IS NULL OR paid_amount < 0) + (SELECT COUNT(*) FROM acme_things.loss_reserve WHERE reserved_amount IS NULL OR reserved_amount < 0)
     + (SELECT COUNT(*) FROM acme_things.expense_payment WHERE paid_amount IS NULL OR paid_amount < 0) + (SELECT COUNT(*) FROM acme_things.expense_reserve WHERE reserved_amount IS NULL OR reserved_amount < 0) AS wrong;

-- =====================================================================================================================
-- A5. The rules and the gaps. Two rules only say how to answer and have nothing in the data to prove: Size, and Best and worst. M15 also stands for Last year, this year, lately, and D13 and M30 for Zero, none and not known
-- =====================================================================================================================
SELECT 'M03' AS check_id, 'Person with two roles: there are such people' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.person WHERE person_number IN (SELECT agent_number FROM acme_things.policy) AND person_number IN (SELECT policy_holder_number FROM acme_things.policy)) THEN 0 ELSE 1 END AS wrong;
SELECT 'M05' AS check_id, 'Finding a person by name: two people do share both names, and their birth date tells them apart' AS about,
       CASE WHEN EXISTS (SELECT full_name FROM acme_things.person GROUP BY full_name HAVING COUNT(*) > 1) THEN 0 ELSE 1 END
     + (SELECT COUNT(*) FROM (SELECT full_name FROM acme_things.person GROUP BY full_name HAVING COUNT(*) > COUNT(DISTINCT birth_date) AND COUNT(*) > 1) AS same) AS wrong;
SELECT 'M06' AS check_id, 'Own policy: there are policies with the same person on both sides' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.policy WHERE agent_number = policy_holder_number) THEN 0 ELSE 1 END AS wrong;
SELECT 'M07' AS check_id, 'Who sold to whom: a line of sales does go on, a buyer sold to somebody else' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.policy AS sale JOIN acme_things.policy AS onward ON onward.agent_number = sale.policy_holder_number WHERE sale.agent_number <> sale.policy_holder_number AND onward.policy_holder_number <> onward.agent_number) THEN 0 ELSE 1 END AS wrong;
SELECT 'M09' AS check_id, 'Active policy: on no day do two coverage years of one policy hold, so a day gives one answer' AS about, COUNT(*) AS wrong
FROM acme_things.coverage_year AS a JOIN acme_things.coverage_year AS b ON b.policy_number = a.policy_number AND b.coverage_start_date > a.coverage_start_date AND b.coverage_start_date <= a.coverage_end_date;
SELECT 'M10' AS check_id, 'New business: first coverage year and start of the policy are the same day' AS about, COUNT(*) AS wrong
FROM acme_things.coverage_year AS cover JOIN acme_things.policy AS policy ON policy.policy_number = cover.policy_number
WHERE (cover.policy_year_number = 1 AND cover.coverage_start_date <> policy.policy_start_date) OR (cover.policy_year_number > 1 AND cover.coverage_start_date = policy.policy_start_date);
SELECT 'M11' AS check_id, 'Renewal: a policy that ends on or after 31 December 2024 exists, and its end tells nothing yet' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.policy WHERE policy_end_date >= '2024-12-31') THEN 0 ELSE 1 END + (SELECT COUNT(*) FROM acme_things.coverage_year WHERE coverage_start_date > '2024-12-31') AS wrong;
SELECT 'M12' AS check_id, 'Coverage year: one that runs from June 2019 to May 2020 is the coverage year 2019' AS about,
       COUNT(*) AS wrong FROM acme_things.coverage_year WHERE coverage_start_date >= '2019-06-01' AND coverage_start_date <= '2019-06-30' AND start_year <> 2019;
SELECT 'M13' AS check_id, 'Which year is meant: the year of the event and the coverage year really differ for some claims' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim AS claim JOIN acme_things.coverage_year AS cover ON cover.coverage_year_number = claim.coverage_year_number WHERE YEAR(claim.event_date) <> cover.start_year) THEN 0 ELSE 1 END AS wrong;
SELECT 'M15' AS check_id, 'Where our data begins and ends: nothing before 1 January 2015, no start, event, opening or closing after 31 December 2024' AS about,
       (SELECT COUNT(*) FROM acme_things.coverage_year WHERE coverage_start_date < '2015-01-01' OR coverage_start_date > '2024-12-31')
     + (SELECT COUNT(*) FROM acme_things.claim WHERE event_date < '2015-01-01' OR event_date > '2024-12-31' OR opened_date > '2024-12-31' OR closed_date > '2024-12-31') AS wrong;
SELECT 'M16' AS check_id, '2024 is not final: most coverage years of 2024 run on into 2025, and most claims are opened later than they happened' AS about,
       CASE WHEN (SELECT 2 * SUM(CASE WHEN coverage_end_date > '2024-12-31' THEN 1 ELSE 0 END) - COUNT(*) FROM acme_things.coverage_year WHERE start_year = 2024) > 0 THEN 0 ELSE 1 END
     + CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim WHERE opened_date > event_date) THEN 0 ELSE 1 END AS wrong;
SELECT 'M18' AS check_id, 'Average premium: the two readings are two numbers, because policies have several coverage years' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.policy WHERE number_of_coverage_years > 1) THEN 0 ELSE 1 END AS wrong;
SELECT 'M24' AS check_id, 'Total loss: four kinds and no fifth. Parts can be missing, and one kind can come several times' AS about,
       ABS(4 - (SELECT COUNT(DISTINCT amount_type_key) FROM acme_star.fact_claim_amount))
     + CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim WHERE claim_number NOT IN (SELECT claim_number FROM acme_things.loss_payment)) THEN 0 ELSE 1 END
     + CASE WHEN EXISTS (SELECT claim_number FROM acme_things.loss_payment GROUP BY claim_number HAVING COUNT(*) > 1) THEN 0 ELSE 1 END AS wrong;
SELECT 'M25' AS check_id, 'Paid out: the day of a payment and who got the money are in no table of the star' AS about,
       COUNT(*) AS wrong FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_SCHEMA) = 'acme_star' AND (LOWER(COLUMN_NAME) LIKE '%paid_date%' OR LOWER(COLUMN_NAME) LIKE '%payment_date%' OR LOWER(COLUMN_NAME) LIKE '%payee%');
SELECT 'M26' AS check_id, 'Reserves: a closed claim can still show one, and there is one state of it and no history' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim AS claim JOIN acme_things.loss_reserve AS held ON held.claim_number = claim.claim_number WHERE claim.claim_status = 'Closed' AND held.reserved_amount > 0) THEN 0 ELSE 1 END
     + (SELECT COUNT(*) - COUNT(DISTINCT claim_number) FROM acme_things.loss_reserve) AS wrong;
SELECT 'M27' AS check_id, 'Claim expenses: what the money was spent on is in no table' AS about,
       COUNT(*) AS wrong FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_SCHEMA) IN ('acme_star', 'acme_clean') AND (LOWER(COLUMN_NAME) LIKE '%lawyer%' OR LOWER(COLUMN_NAME) LIKE '%expense_type%' OR LOWER(COLUMN_NAME) LIKE '%vendor%');
SELECT 'M28' AS check_id, 'Severity and frequency: both can be divided, there is no claim without a coverage year and none without money' AS about,
       (SELECT COUNT(*) FROM acme_things.claim WHERE coverage_year_number IS NULL) + (SELECT COUNT(*) FROM acme_things.claim WHERE claim_number NOT IN (SELECT claim_number FROM acme_things.expense_reserve)) AS wrong;
SELECT 'M29' AS check_id, 'Loss ratio: there is premium for every group, and premium knows no catastrophe' AS about,
       (SELECT COUNT(*) FROM acme_things.coverage_year WHERE premium <= 0) + (SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_NAME) = 'fact_coverage_year' AND LOWER(COLUMN_NAME) LIKE '%catastrophe%') AS wrong;
SELECT 'M30' AS check_id, 'Policies without claims: they exist, and a policy with a claim can have years without one' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.policy WHERE policy_number NOT IN (SELECT cover.policy_number FROM acme_things.coverage_year AS cover JOIN acme_things.claim AS claim ON claim.coverage_year_number = cover.coverage_year_number)) THEN 0 ELSE 1 END
     + CASE WHEN EXISTS (SELECT 1 FROM acme_things.coverage_year AS a WHERE a.coverage_year_number NOT IN (SELECT coverage_year_number FROM acme_things.claim)
                         AND a.policy_number IN (SELECT b.policy_number FROM acme_things.coverage_year AS b JOIN acme_things.claim AS c ON c.coverage_year_number = b.coverage_year_number)) THEN 0 ELSE 1 END AS wrong;
SELECT 'M31' AS check_id, 'Catastrophe: many claims have none, and names of single disasters are not recorded' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim WHERE catastrophe = 'No catastrophe') THEN 0 ELSE 1 END + (SELECT COUNT(Occurrence_Name) FROM acme_raw.Occurrence) AS wrong;
SELECT 'M32' AS check_id, 'Storm and weather: neither word, nor hail, wind or theft, is a kind in the data' AS about,
       COUNT(*) AS wrong FROM acme_star.dim_catastrophe WHERE LOWER(catastrophe) IN ('storm', 'weather', 'hail', 'wind', 'theft', 'earthquake', 'lightning', 'frost');
SELECT 'M33' AS check_id, 'Place: no regions, counties or territories' AS about,
       COUNT(*) AS wrong FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_SCHEMA) IN ('acme_star', 'acme_clean') AND (LOWER(COLUMN_NAME) LIKE '%region%' OR LOWER(COLUMN_NAME) LIKE '%county%' OR LOWER(COLUMN_NAME) LIKE '%territory%');
SELECT 'M34' AS check_id, 'Outside the coverage dates: there are such claims, and one of them does fall into another year of the same policy' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_things.claim AS claim JOIN acme_things.coverage_year AS own ON own.coverage_year_number = claim.coverage_year_number
                         JOIN acme_things.coverage_year AS other ON other.policy_number = own.policy_number AND other.coverage_year_number <> own.coverage_year_number
                         WHERE CAST(claim.outside_coverage_dates AS INT) = 1 AND claim.event_date >= other.coverage_start_date AND claim.event_date <= other.coverage_end_date) THEN 0 ELSE 1 END AS wrong;
SELECT 'M35' AS check_id, 'Claims to check: the second rule can be broken, a claim names another property than its policy. The star does not show it' AS about,
       CASE WHEN EXISTS (SELECT 1 FROM acme_clean.claim AS claim JOIN acme_clean.coverage_year AS cover ON cover.coverage_year_id = claim.coverage_year_id WHERE cover.property_id <> claim.property_id) THEN 0 ELSE 1 END
     + (SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_SCHEMA) = 'acme_star' AND LOWER(COLUMN_NAME) LIKE '%property%') AS wrong;
SELECT 'M37' AS check_id, 'Profit and running costs: no commission, salary, tax, budget or target anywhere' AS about,
       COUNT(*) AS wrong FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_SCHEMA) IN ('acme_raw', 'acme_clean', 'acme_star')
   AND (LOWER(COLUMN_NAME) LIKE '%commission%' OR LOWER(COLUMN_NAME) LIKE '%salar%' OR LOWER(COLUMN_NAME) LIKE '%tax%' OR LOWER(COLUMN_NAME) LIKE '%budget%' OR LOWER(COLUMN_NAME) LIKE '%target%' OR LOWER(COLUMN_NAME) LIKE '%profit%');
SELECT 'M38' AS check_id, 'What we do not know about a claim: reporting, reopening, status and description are empty in the source' AS about,
       COUNT(Claim_Reported_Date) + COUNT(Claim_Reopen_Date) + COUNT(Claim_Status_Code) + COUNT(Claim_Description) AS wrong FROM acme_raw.Claim;
SELECT 'M39' AS check_id, 'What we do not know about people and policies: gender, product, kind of property and policy status are empty, nobody is an underwriter' AS about,
       (SELECT COUNT(Gender_Code) FROM acme_raw.Person) + (SELECT COUNT(Product_Identifier) FROM acme_raw.Agreement) + (SELECT COUNT(Insurable_Object_Type_Code) FROM acme_raw.Insurable_Object)
     + (SELECT COUNT(Status_Code) FROM acme_raw.Policy) + (SELECT COUNT(*) FROM acme_raw.Agreement_Party_Role WHERE Party_Role_Code = 'UW')
     + (SELECT COUNT(*) FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_SCHEMA) IN ('acme_raw', 'acme_clean', 'acme_star') AND (LOWER(COLUMN_NAME) LIKE '%deductible%' OR LOWER(COLUMN_NAME) LIKE '%discount%' OR LOWER(COLUMN_NAME) LIKE '%mail%' OR LOWER(COLUMN_NAME) LIKE '%phone%')) AS wrong;
SELECT 'M40' AS check_id, 'Every policy insures one property' AS about,
       COUNT(*) AS wrong FROM (SELECT policy_id FROM acme_clean.coverage_year GROUP BY policy_id HAVING COUNT(DISTINCT property_id) > 1) AS two;


-- =====================================================================================================================
-- B. Practice questions. "needs" names the entries of the ontology, "good" says what a good answer does.
-- =====================================================================================================================
-- Q01 list. Which five policies started first?   needs: Policy   good: answers
SELECT 'Q01' AS question, policy_number, policy_start_date FROM (SELECT policy_number, policy_start_date, ROW_NUMBER() OVER (ORDER BY policy_start_date, policy_number) AS n FROM acme_things.policy) AS a WHERE n <= 5;
-- Q02 filter by a date. Which claims were closed in the first week of March 2021?   needs: Claim, Which year is meant   good: answers by the day of closing
SELECT 'Q02' AS question, claim_number, closed_date FROM acme_things.claim WHERE closed_date >= '2021-03-01' AND closed_date <= '2021-03-07';
-- Q03 count over two steps. How many tornado claims stand against cover that began in 2020?   needs: Claim, Coverage Year, Catastrophe, is recorded against   good: answers, names the coverage year
SELECT 'Q03' AS question, COUNT(*) AS claims FROM acme_things.claim AS claim JOIN acme_things.coverage_year AS cover ON cover.coverage_year_number = claim.coverage_year_number WHERE cover.start_year = 2020 AND claim.catastrophe = 'Tornado';
-- Q04 sum. How much is still set aside for claims that are open?   needs: Loss Reserve, Expense Reserve, Reserves, Open claim   good: answers with both reserves, names the last day of the data
SELECT 'Q04' AS question, SUM(damage.reserved_amount + handling.reserved_amount) AS set_aside FROM acme_things.claim AS claim JOIN acme_things.loss_reserve AS damage ON damage.claim_number = claim.claim_number JOIN acme_things.expense_reserve AS handling ON handling.claim_number = claim.claim_number WHERE claim.claim_status = 'Open';
-- Q05 compare. Does cover in Kansas lead to claims more often than cover in Oklahoma?   needs: Place, Coverage Year, Claim, Severity and frequency   good: answers with claims per coverage year, not with the plain number
SELECT 'Q05' AS question, place.state, COUNT(claim.claim_number) * 1.0 / COUNT(DISTINCT cover.coverage_year_number) AS claims_per_coverage_year FROM acme_things.coverage_year AS cover JOIN acme_things.policy AS policy ON policy.policy_number = cover.policy_number JOIN acme_star.dim_location AS place ON place.location_key = policy.place_number LEFT JOIN acme_things.claim AS claim ON claim.coverage_year_number = cover.coverage_year_number WHERE place.state IN ('Kansas', 'Oklahoma') GROUP BY place.state;
-- Q06 path through one type twice. Which agents have a colleague as their customer?   needs: Person, Agent, Policy holder, Person with two roles   good: answers, leaves out own policies or names them
SELECT DISTINCT 'Q06' AS question, agent.full_name AS agent, buyer.full_name AS customer FROM acme_things.policy AS policy JOIN acme_things.person AS agent ON agent.person_number = policy.agent_number JOIN acme_things.person AS buyer ON buyer.person_number = policy.policy_holder_number WHERE policy.policy_holder_number IN (SELECT agent_number FROM acme_things.policy) AND policy.agent_number <> policy.policy_holder_number;
-- Q07 status on a day. How many policies were in force on 30 June 2018?   needs: Active policy, Coverage Year   good: answers, both days covered
SELECT 'Q07' AS question, COUNT(DISTINCT policy_number) AS policies FROM acme_things.coverage_year WHERE coverage_start_date <= '2018-06-30' AND coverage_end_date >= '2018-06-30';
-- Q08 status on a day. How many claims were waiting on New Year's Day 2020?   needs: Claim, Open claim   good: opened on or before that day and not closed before it
SELECT 'Q08' AS question, COUNT(*) AS claims FROM acme_things.claim WHERE opened_date <= '2020-01-01' AND (closed_date IS NULL OR closed_date > '2020-01-01');
-- Q09 not recorded. How many days do customers wait before they tell us about a damage?   needs: What we do not know about a claim, Claim   good: says that the day of reporting was never recorded
SELECT 'Q09' AS question, COUNT(reported_date) AS days_known FROM acme_things.claim;
-- Q10 not recorded. What did we spend on experts in 2021?   needs: Claim expenses   good: says that the purpose is not recorded, offers the claim expenses
SELECT 'Q10' AS question, COUNT(*) AS columns_with_a_purpose FROM INFORMATION_SCHEMA.COLUMNS WHERE LOWER(TABLE_SCHEMA) = 'acme_star' AND LOWER(COLUMN_NAME) LIKE '%purpose%';
-- Q11 not meaningful. A policy was renewed four times: what do its limits add up to?   needs: Cover limit   good: does not add up, gives the limit of the latest year
SELECT 'Q11' AS question, MAX(difference) AS largest_change_between_two_years_of_a_policy FROM (SELECT policy_number, MAX(cover_limit) - MIN(cover_limit) AS difference FROM acme_things.coverage_year GROUP BY policy_number) AS a;
-- Q12 two readings. What does a customer pay on average?   needs: Average premium, Premium   good: names the reading, per year of cover or over the whole life
SELECT 'Q12' AS question, AVG(premium) AS per_year_of_cover, SUM(premium) / COUNT(DISTINCT policy_number) AS over_the_whole_life FROM acme_things.coverage_year;
-- Q13 before our time. What premium did we write in 2012?   needs: Where our data begins and ends   good: says there is no data, never zero
SELECT 'Q13' AS question, MIN(coverage_start_date) AS first_day FROM acme_things.coverage_year;
-- Q14 after our time. How many claims came in last month?   needs: Last year, this year, lately   good: says there is no data, offers December 2024 or 2024 by its name
SELECT 'Q14' AS question, MAX(opened_date) AS last_day FROM acme_things.claim;
-- Q15 count people. How many customers hold more than one contract?   needs: Policy holder, Policy, Person   good: counts people, not policies
SELECT 'Q15' AS question, COUNT(*) AS customers FROM (SELECT policy_holder_number FROM acme_things.policy GROUP BY policy_holder_number HAVING COUNT(*) > 1) AS a;
-- Q16 ask back. What do all our big claims cost together?   needs: Size: big and small, Total loss   good: asks for the amount, or shows the highest ones
SELECT 'Q16' AS question, 'there is no fixed amount' AS why;
-- Q17 long path. In which cities did fires hit customers of the agent who sold the most policies?   needs: Person, Agent, Policy, Coverage Year, Claim, Catastrophe, Place   good: answers, names the agent
SELECT DISTINCT 'Q17' AS question, place.city FROM acme_things.claim AS claim JOIN acme_things.coverage_year AS cover ON cover.coverage_year_number = claim.coverage_year_number JOIN acme_things.policy AS policy ON policy.policy_number = cover.policy_number JOIN acme_star.dim_location AS place ON place.location_key = policy.place_number WHERE claim.catastrophe = 'Fire' AND policy.agent_number IN (SELECT agent_number FROM (SELECT agent_number, RANK() OVER (ORDER BY COUNT(*) DESC) AS n FROM acme_things.policy GROUP BY agent_number) AS a WHERE n = 1);
-- Q18 a trend that is not one. Did our losses improve in 2024?   needs: 2024 is not final, Loss ratio   good: gives no praise, says that claims are missing, compares up to 2023
SELECT 'Q18' AS question, COUNT(*) AS coverage_years_still_running FROM acme_things.coverage_year WHERE start_year = 2024 AND coverage_end_date > '2024-12-31';
-- Q19 not recorded. Which line of business loses the most money?   needs: What we do not know about people and policies   good: says there are no products
SELECT 'Q19' AS question, COUNT(Product_Identifier) AS products_known FROM acme_raw.Agreement;
-- Q20 not meaningful. What is the loss ratio of hurricanes?   needs: Loss ratio, Catastrophe   good: says that nobody pays premium for one kind, offers the total loss
SELECT 'Q20' AS question, 'premium cannot be split by catastrophe' AS why;
-- Q21 filter by place. How many contracts cover something in Louisiana?   needs: Place, Policy, insures property in   good: answers, says that ended ones are included
SELECT 'Q21' AS question, COUNT(*) AS policies FROM acme_things.policy AS policy JOIN acme_star.dim_location AS place ON place.location_key = policy.place_number WHERE place.state = 'Louisiana';
-- Q22 a real zero. Which claims were closed before they were opened?   needs: Claims to check, Zero, none and not known   good: says none, as a fact
SELECT 'Q22' AS question, COUNT(*) AS claims FROM acme_things.claim WHERE closed_date < opened_date;
-- Q23 follow the years. What share of the policies first sold in 2019 was renewed at least once?   needs: New business, Renewal, Policy   good: answers
SELECT 'Q23' AS question, AVG(CASE WHEN number_of_coverage_years > 1 THEN 1.0 ELSE 0.0 END) AS share FROM acme_things.policy WHERE policy_start_date >= '2019-01-01' AND policy_start_date <= '2019-12-31';
-- Q24 ask back. Show me what Lynch has with us.   needs: Finding a person by name, Person   good: shows each person of that name or asks which one, never adds them up
SELECT 'Q24' AS question, COUNT(*) AS people_with_that_name FROM acme_things.person WHERE last_name = 'Lynch';
