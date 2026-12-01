# Interview and portfolio guide

## Honest introduction
“I built three reproducible analytics case studies using synthetic datasets. I used Python for validation, aggregation and visualization, and SQLite to cross-check important metrics. The recommendations are proposed business experiments, not outcomes from a real company.”

Before presenting these as your own work, run the projects, inspect the inputs, and be comfortable explaining the calculations. Disclose assistance if asked or if an assessment requires it.

## 1. E-commerce: 60-second explanation
“I analyzed order and customer tables, removed exact duplicates, and checked join cardinality. I calculated net sales by month, category and region while excluding cancellations and full returns. I measured repeat buying among customers with at least one delivered purchase and evaluated delivery against promised dates. The report identifies a leading category and a region for a delivery-service pilot.”

Questions to practice:
- **Why exclude returned orders?** They are assumed fully refunded, so retained revenue is zero; their deliveries still count in shipping performance.
- **Why not call repeat purchases retention?** It is a calendar-window purchase count, without an equal follow-up period or cohort survival denominator.
- **Can you infer profitability?** No: costs, margin and shipping income are missing.
- **What would you do next?** Use real records, model partial refunds, compare regions on product mix and run a controlled repeat-purchase campaign.

## 2. Churn: 60-second explanation
“I used a longitudinal customer-month panel. Churn is cancellation within a month among customers active at its start. I compared segments using features measured before the outcome month and built a cohort retention matrix that leaves future periods blank. I proposed onboarding and payment-recovery experiments for higher-risk groups.”

Questions to practice:
- **What is right censoring here?** Later cohorts have fewer observable months; future retention is unknown and must not be entered as zero.
- **Why is month 0 below 100%?** The matrix shows end-of-month survival, including cancellations during the first month.
- **Is weighted monthly churn annual churn?** No. Its denominator is customer-months; customers can contribute several rows.
- **Do sessions cause churn?** This descriptive association does not establish causality. The synthetic generator intentionally creates the relationship.
- **How would you evaluate an intervention?** Randomize customers, fix an outcome horizon, compare churn and costs, and account for repeated measures when estimating uncertainty.

## 3. Marketing: 60-second explanation
“I aggregated campaign-day data to compare channel and audience performance using conversion rate, CPA and ROAS. I calculated ratios from total counts rather than averaging daily ratios. I separated owned Email from paid media and constructed a budget-neutral scenario with marginal-return sensitivity. I recommended a limited experiment before changing the full budget.”

Questions to practice:
- **Why not average daily CPA?** Days have different conversion volumes; total spend divided by total conversions gives the correct blended ratio.
- **What is the difference between ROAS and profit?** ROAS measures attributed revenue per spend; it ignores cost of goods, operating expenses and incrementality.
- **Why exclude Email from reallocations?** Its audience and delivery-cost structure differ from paid channels, so observed efficiency does not imply scalable reach.
- **What happens with zero conversions?** CPA is undefined (missing), not zero.
- **Is CPA customer acquisition cost?** Not here: purchases can come from returning customers.

## Resume wording after reviewing and understanding the work

**E-commerce Sales & Customer Insights — Python, SQL, pandas, Matplotlib (synthetic case study)**
- Analyzed 10,500 simulated orders to compare sales trends, product categories, regional demand and repeat purchases.
- Built delivery-service metrics and visual reports; reconciled key results between Python and SQLite.

**Customer Retention & Churn Analysis — Python, SQL (synthetic case study)**
- Analyzed monthly observations for 1,600 simulated customers to compare churn by engagement, plan and contract.
- Built cohort retention analysis with unobserved future periods excluded and proposed targeted retention tests.

**Marketing Campaign Performance Analysis — Python, SQL (synthetic case study)**
- Evaluated 736 campaign-day records using conversion rate, CPA and ROAS across four channels.
- Built a budget-neutral paid-media scenario with sensitivity analysis and documented attribution limitations.

Do not claim Power BI, Tableau, machine learning, real client data or percentage improvements delivered by these projects. The included work uses Python, SQLite and browser reports.
