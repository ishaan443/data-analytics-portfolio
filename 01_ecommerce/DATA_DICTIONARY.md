# Data dictionary and provenance

Source: generated locally by `generate_data.py`, NumPy seed 42. No downloaded, private, or real customer records. All money is INR. Dates cover calendar 2025 and delivery may occur in early 2026; delivery and final order statuses are assumed fully observed by January 31, 2026.

`customers.csv`: one row per customer, 1,800 rows.

| Field | Type | Meaning |
|---|---|---|
| customer_id | text | Unique synthetic customer key |
| region | category | North, South, East or West; analytical region, not state |

`orders.csv`: one row per order, plus 25 intentionally repeated exact rows to demonstrate cleaning. There are 10,500 unique orders. Each simplified order belongs to one category. No partial returns.

| Field | Type | Meaning |
|---|---|---|
| order_id | text | Unique after exact deduplication |
| customer_id | text | Foreign key to customers |
| order_date | date | Order placed; ISO YYYY-MM-DD |
| category | category | Electronics, Fashion, Home, Beauty or Sports |
| quantity | integer | Units, 1–3 per order |
| gross_amount | decimal | Total before discount, not unit price |
| discount | decimal | Total order discount |
| status | category | Delivered, Cancelled or Returned; mutually exclusive final status |
| promised_date | date | Promised arrival |
| delivered_date | date/null | Actual arrival, including orders later returned; null for Cancelled |

Derived fields: `net_revenue` = gross minus discount only for Delivered; `month` = order month; `late` = delivered date after promised date; `delivery_days` = days between order and delivery. Cancelled rows have a false comparison for `late` but are explicitly excluded from all shipment-rate denominators.

Generation intentionally adds uneven customer purchase propensities, different category price levels, seasonal order volumes and regional late-delivery probabilities. Findings therefore illustrate methods, not empirical market behavior. Repeat-purchase figures are within-window counts; a short observation window and customer selection affect the result.
