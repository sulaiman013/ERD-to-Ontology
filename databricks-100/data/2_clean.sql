-- From raw to clean: right types, empty columns gone, and every known trap taken apart.
-- The same as in Part 6, with one repair: the empty reporting date of a claim stays.
-- "Decision 6" points to ../../part-1/DECISIONS.md.

CREATE OR REPLACE TABLE acme_clean.location AS
-- Eight places are a street address and carry no city of their own. Theirs comes from the address.
-- The source has state codes only, so the full names are added here.
SELECT CAST(place.Geographic_Location_Identifier AS BIGINT) AS location_id,
       COALESCE(place.Location_Name, address.Municipality_Name) AS city,
       place.State_Code AS state_code,
       CASE place.State_Code
         WHEN 'AL' THEN 'Alabama' WHEN 'AR' THEN 'Arkansas'  WHEN 'FL' THEN 'Florida'
         WHEN 'KS' THEN 'Kansas'  WHEN 'LA' THEN 'Louisiana' WHEN 'MS' THEN 'Mississippi'
         WHEN 'OK' THEN 'Oklahoma' WHEN 'TX' THEN 'Texas' END AS state,
       address.Line_1_Address AS street_address,
       address.Postal_Code AS postal_code,
       address.Country_Code AS country_code,
       CAST(point.Latitude_Value AS DOUBLE) AS latitude,
       CAST(point.Longitude_Value AS DOUBLE) AS longitude
FROM acme_raw.Geographic_Location AS place
LEFT JOIN acme_raw.Location_Address AS address
       ON address.Location_Address_Identifier = place.Location_Address_Identifier
LEFT JOIN acme_raw.Physical_Location AS point
       ON point.Physical_Location_Identifier = place.Physical_Location_Identifier;

CREATE OR REPLACE TABLE acme_clean.property AS
SELECT CAST(Insurable_Object_Identifier AS BIGINT) AS property_id,
       CAST(Geographic_Location_Identifier AS BIGINT) AS location_id
FROM acme_raw.Insurable_Object;

CREATE OR REPLACE TABLE acme_clean.person AS
-- Decision 10: same first name, last name and birth date is the same person.
-- Every source record stays. person_number is the lowest number of that person.
SELECT CAST(who.Person_Identifier AS BIGINT) AS source_person_number,
       MIN(CAST(who.Person_Identifier AS BIGINT))
         OVER (PARTITION BY who.First_Name, who.Last_Name, who.Birth_Date) AS person_number,
       who.First_Name AS first_name,
       who.Middle_Name AS middle_name,
       who.Last_Name AS last_name,
       CAST(who.Birth_Date AS DATE) AS birth_date
FROM acme_raw.Person AS who
JOIN acme_raw.Party AS party ON party.Party_Identifier = who.Person_Identifier;

CREATE OR REPLACE TABLE acme_clean.policy AS
-- Agreement repeats the number and the start date of the policy, so the two are one table.
SELECT CAST(policy.Policy_Identifier AS BIGINT) AS policy_id,
       policy.Policy_Number AS policy_number,
       CAST(policy.Effective_Date AS DATE) AS start_date,
       CAST(policy.Expiration_Date AS DATE) AS end_date,
       CAST(policy.Geographic_Location_Identifier AS BIGINT) AS location_id
FROM acme_raw.Policy AS policy
JOIN acme_raw.Agreement AS agreement
  ON agreement.Agreement_Identifier = policy.Policy_Identifier;

CREATE OR REPLACE TABLE acme_clean.policy_role AS
-- Decision 9: AG sold the policy, PH bought it. The code becomes a word.
SELECT CAST(link.Agreement_Identifier AS BIGINT) AS policy_id,
       CAST(link.Party_Identifier AS BIGINT) AS source_person_number,
       CASE role.Party_Role_Name WHEN 'PolicyHolder' THEN 'Policy holder'
                                 ELSE role.Party_Role_Name END AS role,
       CAST(link.Effective_Date AS DATE) AS start_date
FROM acme_raw.Agreement_Party_Role AS link
JOIN acme_raw.Party_Role AS role ON role.Party_Role_Code = link.Party_Role_Code;

CREATE OR REPLACE TABLE acme_clean.coverage_year AS
-- Decision 3: an amount is premium when the table Premium lists it. The other one is the limit.
SELECT CAST(cover.Policy_Coverage_Detail_Identifier AS BIGINT) AS coverage_year_id,
       CAST(cover.Policy_Identifier AS BIGINT) AS policy_id,
       CAST(cover.Insurable_Object_Identifier AS BIGINT) AS property_id,
       CAST(cover.Effective_Date AS DATE) AS start_date,
       CAST(cover.Expiration_Date AS DATE) AS end_date,
       money.premium,
       money.coverage_limit
FROM acme_raw.Policy_Coverage_Detail AS cover
LEFT JOIN (
  SELECT amount.Policy_Coverage_Detail_Identifier, amount.Effective_Date,
         SUM(CASE WHEN premium.Policy_Amount_Identifier IS NOT NULL
                  THEN CAST(amount.Policy_Amount AS DECIMAL(15,2)) END) AS premium,
         SUM(CASE WHEN premium.Policy_Amount_Identifier IS NULL
                  THEN CAST(amount.Policy_Amount AS DECIMAL(15,2)) END) AS coverage_limit
  FROM acme_raw.Policy_Amount AS amount
  LEFT JOIN acme_raw.Premium AS premium
         ON premium.Policy_Amount_Identifier = amount.Policy_Amount_Identifier
  GROUP BY amount.Policy_Coverage_Detail_Identifier, amount.Effective_Date
) AS money ON money.Policy_Coverage_Detail_Identifier = cover.Policy_Coverage_Detail_Identifier
          AND money.Effective_Date = cover.Effective_Date;

CREATE OR REPLACE TABLE acme_clean.catastrophe AS
SELECT CAST(Catastrophe_Identifier AS BIGINT) AS catastrophe_id,
       Catastrophe_Name AS catastrophe
FROM acme_raw.Catastrophe;

CREATE OR REPLACE TABLE acme_clean.claim AS
-- Decision 5: a claim belongs to the coverage year it is recorded against.
-- property_id is the property the claim itself names. For claim 12312702 it is another one.
-- reported_date is empty in every row. In Part 6 it was dropped with the other empty columns, and
-- then the chatbot gave the opening date instead. An empty column is an answer too.
SELECT CAST(claim.Claim_Identifier AS BIGINT) AS claim_id,
       claim.Company_Claim_Number AS claim_number,
       CAST(link.Policy_Coverage_Detail_Identifier AS BIGINT) AS coverage_year_id,
       CAST(claim.Insurable_Object_Identifier AS BIGINT) AS property_id,
       CAST(claim.Catastrophe_Identifier AS BIGINT) AS catastrophe_id,
       CAST(event.Geographic_Location_Identifier AS BIGINT) AS event_location_id,
       CAST(event.Occurrence_Begin_Date AS DATE) AS event_date,
       CAST(claim.Claim_Reported_Date AS DATE) AS reported_date,
       CAST(claim.Claim_Open_Date AS DATE) AS opened_date,
       CAST(claim.Claim_Close_Date AS DATE) AS closed_date
FROM acme_raw.Claim AS claim
LEFT JOIN acme_raw.Claim_Coverage AS link ON link.Claim_Identifier = claim.Claim_Identifier
LEFT JOIN acme_raw.Occurrence AS event ON event.Occurrence_Identifier = claim.Occurrence_Identifier;

CREATE OR REPLACE TABLE acme_clean.claim_amount AS
-- Decision 6 names the four kinds. The source tells them apart by the table that lists the number.
SELECT CAST(amount.Claim_Amount_Identifier AS BIGINT) AS claim_amount_id,
       CAST(amount.Claim_Identifier AS BIGINT) AS claim_id,
       kind.amount_type,
       CAST(amount.Claim_Amount AS DECIMAL(15,2)) AS amount,
       CAST(amount.Event_Date AS DATE) AS recorded_date
FROM acme_raw.Claim_Amount AS amount
LEFT JOIN (
  SELECT Claim_Amount_Identifier, 'Loss payment' AS amount_type FROM acme_raw.Loss_Payment
  UNION ALL SELECT Claim_Amount_Identifier, 'Loss reserve' FROM acme_raw.Loss_Reserve
  UNION ALL SELECT Claim_Amount_Identifier, 'Expense payment' FROM acme_raw.Expense_Payment
  UNION ALL SELECT Claim_Amount_Identifier, 'Expense reserve' FROM acme_raw.Expense_Reserve
) AS kind ON kind.Claim_Amount_Identifier = amount.Claim_Amount_Identifier;
