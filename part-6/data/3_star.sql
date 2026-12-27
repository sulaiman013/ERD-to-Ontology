-- From clean to the star: three fact tables around shared dimensions.
-- "Decision 6" points to ../../part-1/DECISIONS.md.
-- The keys are informational: Databricks shows them but does not check them. test_star.py does.

CREATE OR REPLACE TABLE acme_star.dim_date (
  calendar_date DATE NOT NULL, year INT, quarter INT, month_number INT, month_name STRING, year_month STRING,
  CONSTRAINT pk_dim_date PRIMARY KEY (calendar_date));
INSERT INTO acme_star.dim_date
SELECT day, YEAR(day), QUARTER(day), MONTH(day), DATE_FORMAT(day, 'MMMM'), DATE_FORMAT(day, 'yyyy-MM')
FROM (SELECT EXPLODE(SEQUENCE(DATE'2015-01-01', DATE'2025-12-31')) AS day);

CREATE OR REPLACE TABLE acme_star.dim_policy (
  policy_key BIGINT NOT NULL, policy_number STRING, policy_start_date DATE, policy_end_date DATE,
  number_of_coverage_years INT,
  CONSTRAINT pk_dim_policy PRIMARY KEY (policy_key));
-- Decision 1: a renewal is the same policy, so all coverage years of a policy are one row here.
INSERT INTO acme_star.dim_policy
SELECT policy.policy_id, policy.policy_number, policy.start_date, policy.end_date, COUNT(cover.coverage_year_id)
FROM acme_clean.policy AS policy
LEFT JOIN acme_clean.coverage_year AS cover ON cover.policy_id = policy.policy_id
GROUP BY ALL;

CREATE OR REPLACE TABLE acme_star.dim_policy_holder (
  policy_holder_key BIGINT NOT NULL, person_number BIGINT, full_name STRING, first_name STRING,
  last_name STRING, birth_date DATE,
  CONSTRAINT pk_dim_policy_holder PRIMARY KEY (policy_holder_key));
CREATE OR REPLACE TABLE acme_star.dim_agent (
  agent_key BIGINT NOT NULL, person_number BIGINT, full_name STRING, first_name STRING,
  last_name STRING, birth_date DATE,
  CONSTRAINT pk_dim_agent PRIMARY KEY (agent_key));
-- Decisions 9 and 10: one row per real person in the role. The key is the person number,
-- so the same number in both tables is the same person.
INSERT INTO acme_star.dim_policy_holder
SELECT DISTINCT who.person_number, who.person_number, CONCAT(who.first_name, ' ', who.last_name),
       who.first_name, who.last_name, who.birth_date
FROM acme_clean.person AS who
JOIN acme_clean.policy_role AS link ON link.source_person_number = who.source_person_number
WHERE link.role = 'Policy holder';
INSERT INTO acme_star.dim_agent
SELECT DISTINCT who.person_number, who.person_number, CONCAT(who.first_name, ' ', who.last_name),
       who.first_name, who.last_name, who.birth_date
FROM acme_clean.person AS who
JOIN acme_clean.policy_role AS link ON link.source_person_number = who.source_person_number
WHERE link.role = 'Agent';

CREATE OR REPLACE TABLE acme_star.dim_location (
  location_key BIGINT NOT NULL, city STRING, state STRING, state_code STRING,
  street_address STRING, postal_code STRING,
  CONSTRAINT pk_dim_location PRIMARY KEY (location_key));
INSERT INTO acme_star.dim_location
SELECT location_id, city, state, state_code, street_address, postal_code FROM acme_clean.location;

CREATE OR REPLACE TABLE acme_star.dim_catastrophe (
  catastrophe_key BIGINT NOT NULL, catastrophe STRING,
  CONSTRAINT pk_dim_catastrophe PRIMARY KEY (catastrophe_key));
INSERT INTO acme_star.dim_catastrophe
SELECT 0, 'No catastrophe' UNION ALL SELECT catastrophe_id, catastrophe FROM acme_clean.catastrophe;

CREATE OR REPLACE TABLE acme_star.dim_amount_type (
  amount_type_key BIGINT NOT NULL, amount_type STRING, loss_or_expense STRING, paid_or_reserved STRING,
  CONSTRAINT pk_dim_amount_type PRIMARY KEY (amount_type_key));
INSERT INTO acme_star.dim_amount_type VALUES
  (1, 'Loss payment',    'Loss',    'Paid'),
  (2, 'Loss reserve',    'Loss',    'Reserved'),
  (3, 'Expense payment', 'Expense', 'Paid'),
  (4, 'Expense reserve', 'Expense', 'Reserved');

CREATE OR REPLACE TABLE acme_star.fact_coverage_year (
  coverage_year_key BIGINT NOT NULL, policy_key BIGINT NOT NULL, policy_holder_key BIGINT NOT NULL,
  agent_key BIGINT NOT NULL, location_key BIGINT NOT NULL, coverage_start_date DATE NOT NULL,
  coverage_end_date DATE, policy_year_number INT, premium DECIMAL(15,2), coverage_limit DECIMAL(15,2),
  CONSTRAINT pk_fact_coverage_year PRIMARY KEY (coverage_year_key),
  CONSTRAINT fk_coverage_year_policy FOREIGN KEY (policy_key) REFERENCES acme_star.dim_policy,
  CONSTRAINT fk_coverage_year_policy_holder FOREIGN KEY (policy_holder_key) REFERENCES acme_star.dim_policy_holder,
  CONSTRAINT fk_coverage_year_agent FOREIGN KEY (agent_key) REFERENCES acme_star.dim_agent,
  CONSTRAINT fk_coverage_year_location FOREIGN KEY (location_key) REFERENCES acme_star.dim_location,
  CONSTRAINT fk_coverage_year_start_date FOREIGN KEY (coverage_start_date) REFERENCES acme_star.dim_date);
-- The place is the place of the insured property, because two policies have no place of their own.
INSERT INTO acme_star.fact_coverage_year
SELECT cover.coverage_year_id, cover.policy_id, holder.person_number, agent.person_number,
       property.location_id, cover.start_date, cover.end_date,
       ROW_NUMBER() OVER (PARTITION BY cover.policy_id ORDER BY cover.start_date),
       cover.premium, cover.coverage_limit
FROM acme_clean.coverage_year AS cover
JOIN acme_clean.property AS property ON property.property_id = cover.property_id
JOIN acme_clean.policy_role AS bought ON bought.policy_id = cover.policy_id AND bought.role = 'Policy holder'
JOIN acme_clean.person AS holder ON holder.source_person_number = bought.source_person_number
JOIN acme_clean.policy_role AS sold ON sold.policy_id = cover.policy_id AND sold.role = 'Agent'
JOIN acme_clean.person AS agent ON agent.source_person_number = sold.source_person_number;

CREATE OR REPLACE TABLE acme_star.fact_claim (
  claim_key BIGINT NOT NULL, claim_number STRING, policy_key BIGINT NOT NULL, policy_holder_key BIGINT NOT NULL,
  agent_key BIGINT NOT NULL, location_key BIGINT NOT NULL, coverage_start_date DATE NOT NULL,
  catastrophe_key BIGINT NOT NULL, event_date DATE, opened_date DATE, closed_date DATE,
  claim_status STRING, days_to_close INT, is_outside_coverage_dates BOOLEAN,
  CONSTRAINT pk_fact_claim PRIMARY KEY (claim_key),
  CONSTRAINT fk_claim_policy FOREIGN KEY (policy_key) REFERENCES acme_star.dim_policy,
  CONSTRAINT fk_claim_policy_holder FOREIGN KEY (policy_holder_key) REFERENCES acme_star.dim_policy_holder,
  CONSTRAINT fk_claim_agent FOREIGN KEY (agent_key) REFERENCES acme_star.dim_agent,
  CONSTRAINT fk_claim_location FOREIGN KEY (location_key) REFERENCES acme_star.dim_location,
  CONSTRAINT fk_claim_coverage_start_date FOREIGN KEY (coverage_start_date) REFERENCES acme_star.dim_date,
  CONSTRAINT fk_claim_catastrophe FOREIGN KEY (catastrophe_key) REFERENCES acme_star.dim_catastrophe,
  CONSTRAINT fk_claim_event_date FOREIGN KEY (event_date) REFERENCES acme_star.dim_date,
  CONSTRAINT fk_claim_opened_date FOREIGN KEY (opened_date) REFERENCES acme_star.dim_date,
  CONSTRAINT fk_claim_closed_date FOREIGN KEY (closed_date) REFERENCES acme_star.dim_date);
-- Decision 5: the keys come from the coverage year the claim is recorded against, not from its own property.
-- Decision 11: the day it happened counts, and the first and the last day are covered.
-- Open means there is no closed date, because the status column of the source is empty.
INSERT INTO acme_star.fact_claim
SELECT claim.claim_id, claim.claim_number, cover.policy_key, cover.policy_holder_key, cover.agent_key,
       cover.location_key, cover.coverage_start_date, COALESCE(claim.catastrophe_id, 0),
       claim.event_date, claim.opened_date, claim.closed_date,
       CASE WHEN claim.closed_date IS NULL THEN 'Open' ELSE 'Closed' END,
       DATEDIFF(claim.closed_date, claim.opened_date),
       claim.event_date NOT BETWEEN cover.coverage_start_date AND cover.coverage_end_date
FROM acme_clean.claim AS claim
JOIN acme_star.fact_coverage_year AS cover ON cover.coverage_year_key = claim.coverage_year_id;

CREATE OR REPLACE TABLE acme_star.fact_claim_amount (
  claim_amount_key BIGINT NOT NULL, claim_key BIGINT NOT NULL, policy_key BIGINT NOT NULL,
  policy_holder_key BIGINT NOT NULL, agent_key BIGINT NOT NULL, location_key BIGINT NOT NULL,
  coverage_start_date DATE NOT NULL, catastrophe_key BIGINT NOT NULL, amount_type_key BIGINT NOT NULL,
  amount DECIMAL(15,2),
  CONSTRAINT pk_fact_claim_amount PRIMARY KEY (claim_amount_key),
  CONSTRAINT fk_claim_amount_claim FOREIGN KEY (claim_key) REFERENCES acme_star.fact_claim,
  CONSTRAINT fk_claim_amount_policy FOREIGN KEY (policy_key) REFERENCES acme_star.dim_policy,
  CONSTRAINT fk_claim_amount_policy_holder FOREIGN KEY (policy_holder_key) REFERENCES acme_star.dim_policy_holder,
  CONSTRAINT fk_claim_amount_agent FOREIGN KEY (agent_key) REFERENCES acme_star.dim_agent,
  CONSTRAINT fk_claim_amount_location FOREIGN KEY (location_key) REFERENCES acme_star.dim_location,
  CONSTRAINT fk_claim_amount_coverage_start_date FOREIGN KEY (coverage_start_date) REFERENCES acme_star.dim_date,
  CONSTRAINT fk_claim_amount_catastrophe FOREIGN KEY (catastrophe_key) REFERENCES acme_star.dim_catastrophe,
  CONSTRAINT fk_claim_amount_type FOREIGN KEY (amount_type_key) REFERENCES acme_star.dim_amount_type);
INSERT INTO acme_star.fact_claim_amount
SELECT money.claim_amount_id, claim.claim_key, claim.policy_key, claim.policy_holder_key, claim.agent_key,
       claim.location_key, claim.coverage_start_date, claim.catastrophe_key, kind.amount_type_key, money.amount
FROM acme_clean.claim_amount AS money
JOIN acme_star.fact_claim AS claim ON claim.claim_key = money.claim_id
JOIN acme_star.dim_amount_type AS kind ON kind.amount_type = money.amount_type;
