# Three Analytics Portfolio Projects

Prepared for Ishaan Dhanda · December 1, 2026

**All datasets are synthetic.** This package contains complete, executed educational projects, not evidence of employment, client work or realized business impact.

## Start here
1. Clone this repository or use **Code → Download ZIP** and extract it.
2. Open `START_HERE.html` in a desktop browser and select a report. No setup or internet connection is needed to view reports.
3. Read `INTERVIEW_GUIDE.md`, then inspect each project’s notebook, SQL and data dictionary.
4. To rerun, follow that project’s `README.md`. Python 3.12 and three packages are required; installing packages needs internet access. Data and executed outputs are already included.

| Folder | Scope | Main analytical decisions |
|---|---|---|
| [E-commerce](01_ecommerce/) | Sales, categories, geography, repeat buyers and delivery | Final order status, discount treatment, repeat-purchase denominator |
| [Customer churn](02_customer_churn/) | Monthly churn, segments and cohort retention | At-risk population, pre-outcome features and right censoring |
| [Marketing](03_marketing/) | Channel efficiency, audiences and budget scenario | Ratios of totals, attribution assumptions and marginal returns |

Every folder is independently runnable and includes CSVs, a fixed-seed generator, Python script, executed notebook, SQL queries, charts, summary tables, business recommendations and validation logs. See `VALIDATION.md` for what was checked. No API keys or external data services are needed. No predictive modeling or implemented business gains are claimed.

The reports are self-contained HTML with embedded charts. Use your browser’s Print → Save as PDF if a recruiter requests a PDF. Notebook markdown chart paths work after extracting the whole folder. On mobile, ZIP extraction and local HTML viewing depend on the file/browser app; a laptop is easiest.

## Report previews

### Sales trends

![Monthly sales](01_ecommerce/outputs/monthly.png)

### Customer retention

![Cohort retention](02_customer_churn/outputs/cohorts.png)

### Marketing efficiency

![Channel ROAS](03_marketing/outputs/roas.png)

GitHub displays notebooks and PNG charts directly. Download the repository to open the HTML reports locally.
