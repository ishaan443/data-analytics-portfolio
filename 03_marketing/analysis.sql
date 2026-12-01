-- Ratios of totals, not means of ratios. NULLIF prevents division by zero.
SELECT channel,SUM(spend) AS spend,SUM(conversions) AS conversions,1.0*SUM(spend)/NULLIF(SUM(conversions),0) AS cpa,1.0*SUM(revenue)/NULLIF(SUM(spend),0) AS roas FROM campaign_daily GROUP BY channel ORDER BY channel;
SELECT channel,audience,1.0*SUM(conversions)/NULLIF(SUM(clicks),0) AS conversion_rate FROM campaign_daily GROUP BY channel,audience ORDER BY channel,audience;
SELECT month,1.0*SUM(revenue)/NULLIF(SUM(spend),0) AS roas FROM campaign_daily GROUP BY month ORDER BY month;
