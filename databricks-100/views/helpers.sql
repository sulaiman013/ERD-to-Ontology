CREATE OR REPLACE VIEW acme_parts.policies AS
SELECT policy.*, whole_life.whole_life_premium,
       CASE WHEN policy.policy_key IN (SELECT policy_key FROM acme_star.fact_claim)
            THEN 'Yes' ELSE 'No' END AS has_claims
FROM acme_star.dim_policy AS policy
JOIN (SELECT policy_key, SUM(premium) AS whole_life_premium
      FROM acme_star.fact_coverage_year
      GROUP BY policy_key) AS whole_life ON whole_life.policy_key = policy.policy_key;

CREATE OR REPLACE VIEW acme_parts.policy_holders AS
WITH shared_names AS (
SELECT full_name
FROM (SELECT full_name, birth_date FROM acme_star.dim_agent
      UNION SELECT full_name, birth_date FROM acme_star.dim_policy_holder) AS people
GROUP BY full_name
HAVING COUNT(DISTINCT birth_date) > 1)
SELECT holder.*,
       CASE WHEN holder.full_name IN (SELECT full_name FROM shared_names)
            THEN CONCAT(holder.full_name, ' (born ', CAST(holder.birth_date AS STRING), ')')
            ELSE holder.full_name END AS unique_name,
       CASE WHEN holder.person_number IN (SELECT person_number FROM acme_star.dim_agent)
            THEN 'Yes' ELSE 'No' END AS sold_a_policy
FROM acme_star.dim_policy_holder AS holder;

CREATE OR REPLACE VIEW acme_parts.agents AS
WITH shared_names AS (
SELECT full_name
FROM (SELECT full_name, birth_date FROM acme_star.dim_agent
      UNION SELECT full_name, birth_date FROM acme_star.dim_policy_holder) AS people
GROUP BY full_name
HAVING COUNT(DISTINCT birth_date) > 1)
SELECT agent.*,
       CASE WHEN agent.full_name IN (SELECT full_name FROM shared_names)
            THEN CONCAT(agent.full_name, ' (born ', CAST(agent.birth_date AS STRING), ')')
            ELSE agent.full_name END AS unique_name,
       CASE WHEN agent.person_number IN (SELECT person_number FROM acme_star.dim_policy_holder)
            THEN 'Yes' ELSE 'No' END AS bought_a_policy
FROM acme_star.dim_agent AS agent;

CREATE OR REPLACE VIEW acme_parts.amounts AS
SELECT amount.*, kind.amount_type, kind.paid_or_reserved, kind.loss_or_expense
FROM acme_star.fact_claim_amount AS amount
JOIN acme_star.dim_amount_type AS kind ON kind.amount_type_key = amount.amount_type_key;
