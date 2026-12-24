-- The same loss ratio, written the way most of us write it the first time:
-- join everything in one query, then add up. Both queries run without an error,
-- both say about 0.22, and both are wrong. The right answer is 0.4324, which is
-- a total loss of 64,223,390 over a premium of 148,532,800.
-- It is not about one policy: both queries take all 3,000 policies, whole life.


-- 1. Joined at policy level. Gives 0.2245.
-- Every loss is repeated for every year of premium of its policy, and every premium
-- for every loss. A policy with 5 years and 8 amounts becomes at least 40 rows.
SELECT SUM(loss.Claim_Amount)                            AS total_loss,
       SUM(money.Policy_Amount)                          AS total_premium,
       SUM(loss.Claim_Amount) / SUM(money.Policy_Amount) AS loss_ratio
FROM Policy
JOIN Policy_Amount AS money USING (Policy_Identifier)
JOIN Premium                USING (Policy_Amount_Identifier)
JOIN Policy_Coverage_Detail AS cover ON cover.Policy_Identifier = Policy.Policy_Identifier
LEFT JOIN Claim_Coverage AS link
       ON link.Policy_Coverage_Detail_Identifier = cover.Policy_Coverage_Detail_Identifier
LEFT JOIN Claim_Amount AS loss ON loss.Claim_Identifier = link.Claim_Identifier;


-- 2. Joined at coverage year level. Gives 0.2254.
-- Now every loss is counted once, so the total loss is right. But the premium of
-- a year is still repeated, once for every amount of every claim in that year.
SELECT SUM(loss.Claim_Amount)                            AS total_loss,
       SUM(money.Policy_Amount)                          AS total_premium,
       SUM(loss.Claim_Amount) / SUM(money.Policy_Amount) AS loss_ratio
FROM Policy_Coverage_Detail AS cover
JOIN Policy_Amount AS money USING (Policy_Coverage_Detail_Identifier)
JOIN Premium                USING (Policy_Amount_Identifier)
LEFT JOIN Claim_Coverage AS link
       ON link.Policy_Coverage_Detail_Identifier = cover.Policy_Coverage_Detail_Identifier
LEFT JOIN Claim_Amount AS loss ON loss.Claim_Identifier = link.Claim_Identifier;
