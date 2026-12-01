# Data dictionary and provenance

Source: generated locally by `generate_data.py`, NumPy seed 73. Entirely fictional subscription customers. 1,600 customers enter January–September 2025; observations end December 2025. Each activation occurs at the beginning of its month. Churn is absorbing; no reactivation or partial months.

`customer_months.csv`: one row per customer active at a month boundary. Each row contributes one full at-risk observation and a subsequent within-month outcome.

| Field | Type | Meaning |
|---|---|---|
| customer_id | text | Synthetic customer key |
| cohort | YYYY-MM | Initial activation month |
| month | YYYY-MM | Outcome month |
| tenure_month | integer | 0 in first month; increments by one |
| plan | category | Basic, Plus, Premium |
| contract | category | Monthly or Annual commitment; cancellation can occur in either |
| prior_30d_sessions | integer | Sessions observed before the outcome month |
| prior_30d_tickets | integer | Support tickets before the outcome month |
| prior_30d_payment_failed | 0/1 | Payment failure before the outcome month |
| churned | 0/1 | Cancellation in the outcome month |

For activation month, prior-period features represent simulated trial activity before paid activation. Annual contract cancellation means customer cancellation status, not necessarily immediate cessation of billing. This is customer churn, not revenue churn.

Derived engagement: Low = fewer than 5 sessions; Engaged = at least 5. This cutoff was chosen for demonstration, not estimated as an optimal threshold.

Generation deliberately increases churn probability with low sessions, support tickets and payment failure and decreases it for annual commitments. These patterns are built into the synthetic process. They cannot validate real-world causal claims or prediction performance. Cohort retention is measured at month end; month 0 need not be 100%. Future cells remain missing. Confidence intervals shown are approximate Wilson intervals over customer-month observations and ignore within-customer dependence.
