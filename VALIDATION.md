# Validation record

Executed December 1, 2026 using Python 3.12.14, pandas 2.2.3, NumPy 2.3.5 and Matplotlib 3.10.8.

- All three data generators and full Python analyses completed successfully.
- Every notebook code cell was executed with ordinary Python in its project environment and captured output; no execution errors. A Jupyter browser UI was not used.
- E-commerce: key uniqueness, join integrity, amount/date validity, exact duplicate removal, and SQL/Python agreement for revenue, repeat buying and regional late rates passed.
- Churn: unique customer-months, binary outcomes, continuous tenure, no post-churn rows, SQL/Python monthly/contract/cohort agreement, and monotonically non-increasing observed cohort retention passed.
- Marketing: non-negative values, unique campaign-days, valid funnel counts, SQL/Python ratios, and budget conservation passed.
- Independent raw-CSV reconstructions matched report summary revenue, weighted churn and ROAS.
- Reports contain embedded PNG charts and require no remote assets. Charts were generated at 150 DPI. The reports use a responsive layout and print styles.

These checks validate computational consistency for the bundled synthetic data. They do not validate real-world business assumptions, causal effects, external attribution systems, or arbitrary replacement datasets. Input schemas and missing-value handling must be reviewed before using real data.
