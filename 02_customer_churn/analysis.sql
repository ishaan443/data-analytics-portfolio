-- Customers at risk at month start; churn during the month.
SELECT month,COUNT(*) AS at_risk,SUM(churned) AS churned,AVG(1.0*churned) AS churn_rate FROM customer_months GROUP BY month ORDER BY month;
SELECT contract,COUNT(*) AS customer_months,SUM(churned) AS churned,AVG(1.0*churned) AS churn_rate FROM customer_months GROUP BY contract ORDER BY contract;
-- Observed end-of-month survival / original cohort size. Future cells omitted.
WITH sizes AS (SELECT cohort,COUNT(*) AS n FROM customer_months WHERE tenure_month=0 GROUP BY cohort)
SELECT p.cohort,p.tenure_month AS month_index,1.0*SUM(1-p.churned)/s.n AS end_month_retention FROM customer_months p JOIN sizes s ON p.cohort=s.cohort GROUP BY p.cohort,p.tenure_month ORDER BY p.cohort,p.tenure_month;
