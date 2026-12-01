# Data dictionary and provenance

Source: generated locally by `generate_data.py`, NumPy seed 101. All monetary values in INR. 736 campaign-day rows across 92 days (July 1–September 30, 2025), four channels and two audience groups. Eight distinct campaigns.

| Field | Type | Meaning |
|---|---|---|
| date | date | Click-date reporting day |
| campaign_id | text | Channel + audience; repeats across dates |
| channel | category | Search, Social, Display or Email |
| audience | category | Prospecting or Returning |
| impressions | integer | Modeled served impressions |
| clicks | integer | Click events, at most impressions |
| conversions | integer | Attributed purchase events, at most clicks |
| spend | decimal | Paid spend; Email uses allocated delivery/operating costs |
| revenue | decimal | Revenue attributed to purchase events |

Attribution assumption: deduplicated seven-day last-click purchase events assigned once to a campaign, grouped by click date, fully matured through October 7. The generator makes aggregate counts directly; it does not simulate individual journeys or provide evidence that a real attribution system achieved deduplication. Conversions can include returning customers, so CPA is not new-customer CAC. Refunds, tax and margin are not modeled.

CTR = clicks / impressions. CVR = conversions / clicks. CPA = spend / conversions. ROAS = revenue / spend. Aggregate counts and monetary values before computing ratios. Missing ratios for zero denominators are intentional, not zero performance.

The generator intentionally uses different channel CTR, CVR and CPC assumptions and gives returning audiences a higher conversion probability. Email is not directly scalable like paid channels. The budget scenario excludes Email, conserves total spend, caps a transfer at 10% of both affected channels, and varies receiving marginal ROAS. It is an illustrative planning scenario with no causal or profit guarantee.
