-- The two bugs of Part 0, for its policy 31003000336. Both run without an error. The agreed answer is 15.8 percent (13,600 over 86,000).
-- Run: python evidence/part-0-bugs.py

-- 1. Joined at policy level: 9.9 percent.
-- 5 years of premium meet 8 claim amounts, 40 rows. Every loss counts 5 times, every premium 8 times.
SELECT 'joined at policy level' AS how, COUNT(*) AS joined_rows, SUM(loss.Claim_Amount) AS total_loss, SUM(money.Policy_Amount) AS total_premium,
       ROUND(100 * SUM(loss.Claim_Amount) / SUM(money.Policy_Amount), 1) AS percent
FROM Policy
JOIN Policy_Amount AS money USING (Policy_Identifier)
JOIN Premium USING (Policy_Amount_Identifier)
JOIN Policy_Coverage_Detail AS cover ON cover.Policy_Identifier = Policy.Policy_Identifier
JOIN Claim_Coverage AS link ON link.Policy_Coverage_Detail_Identifier = cover.Policy_Coverage_Detail_Identifier
JOIN Claim_Amount AS loss USING (Claim_Identifier)
WHERE Policy.Policy_Number = '31003000336';

-- 2. Joined at coverage year level: 8.5 percent.
-- Only the year with claims is left, and its premium counts once for each of the 8 claim amounts.
SELECT 'joined at coverage year level' AS how, COUNT(*) AS joined_rows, SUM(loss.Claim_Amount) AS total_loss, SUM(money.Policy_Amount) AS total_premium,
       ROUND(100 * SUM(loss.Claim_Amount) / SUM(money.Policy_Amount), 1) AS percent
FROM Policy
JOIN Policy_Coverage_Detail AS cover USING (Policy_Identifier)
JOIN Policy_Amount AS money ON money.Policy_Coverage_Detail_Identifier = cover.Policy_Coverage_Detail_Identifier
JOIN Premium USING (Policy_Amount_Identifier)
JOIN Claim_Coverage AS link ON link.Policy_Coverage_Detail_Identifier = cover.Policy_Coverage_Detail_Identifier
JOIN Claim_Amount AS loss USING (Claim_Identifier)
WHERE Policy.Policy_Number = '31003000336';
