-- Monthly sales; only retained delivered orders count as revenue.
SELECT month, SUM(net_revenue) AS net_revenue FROM orders GROUP BY month ORDER BY month;
-- Within-window repeat buying among purchasing customers.
WITH counts AS (SELECT customer_id, COUNT(*) AS n FROM orders WHERE status='Delivered' GROUP BY customer_id)
SELECT AVG(CASE WHEN n>=2 THEN 1.0 ELSE 0.0 END) AS repeat_buyer_rate FROM counts;
-- Delivery service includes returns, excludes cancellations.
SELECT region, COUNT(*) AS shipments, AVG(CASE WHEN delivered_date>promised_date THEN 1.0 ELSE 0.0 END) AS late_rate FROM orders WHERE status!='Cancelled' GROUP BY region ORDER BY region;
-- Regional product demand.
SELECT region, category, SUM(net_revenue) AS net_revenue FROM orders GROUP BY region,category ORDER BY region,net_revenue DESC;
