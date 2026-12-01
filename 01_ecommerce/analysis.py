# %% Load, clean and validate
from utils import *
raw=pd.read_csv(ROOT/'data/orders.csv',parse_dates=['order_date','promised_date','delivered_date'])
customers=pd.read_csv(ROOT/'data/customers.csv')
orders=raw.drop_duplicates().copy()
assert orders.order_id.is_unique and customers.customer_id.is_unique
assert orders.customer_id.isin(customers.customer_id).all()
assert (orders.gross_amount>=orders.discount).all() and (orders.discount>=0).all()
assert orders.status.isin(['Delivered','Cancelled','Returned']).all()
assert orders.loc[orders.status!='Cancelled','delivered_date'].notna().all()
assert (orders.loc[orders.status!='Cancelled','delivered_date']>=orders.loc[orders.status!='Cancelled','order_date']).all()
orders=orders.merge(customers,on='customer_id',validate='many_to_one')
orders['net_revenue']=np.where(orders.status=='Delivered',orders.gross_amount-orders.discount,0)
orders['month']=orders.order_date.dt.strftime('%Y-%m')
orders['late']=orders.delivered_date>orders.promised_date
orders['delivery_days']=(orders.delivered_date-orders.order_date).dt.days
print(f'Rows: {len(raw):,} raw → {len(orders):,} unique; removed {len(raw)-len(orders)} exact duplicates.')

# %% Sales, repeat purchases and delivery performance
completed=orders[orders.status=='Delivered']
monthly=orders.groupby('month',as_index=False).agg(net_revenue=('net_revenue','sum'),orders=('order_id','count'))
category=completed.groupby('category',as_index=False).agg(net_revenue=('net_revenue','sum'),delivered_orders=('order_id','count')).sort_values('net_revenue',ascending=False)
region=completed.groupby('region',as_index=False).agg(net_revenue=('net_revenue','sum'),delivered_orders=('order_id','count'),late_rate=('late','mean'),avg_delivery_days=('delivery_days','mean'))
counts=completed.groupby('customer_id').size()
repeat=(counts>=2).mean()
shipped=orders[orders.status!='Cancelled']
delivery=shipped.groupby('region',as_index=False).agg(shipped_orders=('order_id','count'),late_rate=('late','mean'),avg_delivery_days=('delivery_days','mean'))
cross=completed.pivot_table(index='region',columns='category',values='net_revenue',aggfunc='sum',fill_value=0)
kpis={'Net revenue':f'INR {completed.net_revenue.sum():,.0f}','Delivered orders':f'{len(completed):,}','Repeat buyer rate':f'{repeat:.1%}','On-time shipments':f'{1-shipped.late.mean():.1%}'}
for name,df in [('monthly',monthly),('category',category),('region',region),('delivery',delivery),('region_category',cross.reset_index()),('clean_orders',orders)]:df.to_csv(OUT/f'{name}.csv',index=False)
print(json.dumps(kpis,indent=2))

# %% Visualize and reconcile SQL
chart('monthly.png','Monthly net sales',monthly.month,monthly.net_revenue/100000,'INR lakh',True)
chart('category.png','Revenue by product category',category.category,category.net_revenue/100000,'INR lakh')
chart('delivery.png','Late shipments by region',delivery.region,delivery.late_rate*100,'Late shipments (%)')
sql=sql_outputs({'orders':orders})
assert np.isclose(sql[0].net_revenue.sum(),completed.net_revenue.sum())
assert np.isclose(sql[1].repeat_buyer_rate.iloc[0],repeat)
assert np.allclose(sql[2].late_rate,delivery.sort_values('region').late_rate)
top=category.iloc[0]; peak=monthly.loc[monthly.net_revenue.idxmax()]; slow=delivery.loc[delivery.late_rate.idxmax()]
sections=[('Business question','Which categories and regions drive sales, how common are repeat purchases, and where is delivery service weakest?'),
('Findings',f'{top.category} contributes {top.net_revenue/completed.net_revenue.sum():.1%} of net sales. {peak.month} is the highest sales month at INR {peak.net_revenue:,.0f}. {repeat:.1%} of purchasing customers placed at least two delivered orders during 2025. {slow.region} has the highest late-shipment rate at {slow.late_rate:.1%} across {int(slow.shipped_orders):,} shipments.'),
('Recommended actions',f'Pilot a carrier and promised-date review in {slow.region}; monitor late delivery and cost per shipment weekly. Review stock availability and contribution margin in {top.category} before increasing inventory. Test a post-purchase offer against a randomized holdout and measure 90-day repeat purchase rate; no uplift has been demonstrated.'),
('Metric definitions','Net sales = gross amount minus discount for Delivered orders only. Cancelled and fully Returned orders contribute zero. AOV uses delivered orders. Repeat buyer rate = customers with at least two delivered orders / customers with at least one delivered order in the calendar year. On-time shipments include Delivered and Returned orders with a delivery date; delivery on the promised date is on time. Each order has one category in this simplified dataset.'),
('Limitations and validation',f'All records are synthetic, generated with seed 42. Seasonality and regional delays were intentionally simulated, so findings demonstrate technique, not market evidence. Repeat buying is window-dependent and is not a lifetime retention measure. No tax, shipping income, cost of goods or partial refunds are available. Removed {len(raw)-len(orders)} exact duplicates; checked keys, amounts, dates, join cardinality and SQL/Python agreement.')]
report('E-commerce Sales & Customer Insights','January–December 2025 · Order-level analysis · Python + SQLite',kpis,sections,[('monthly.png','Monthly revenue excludes cancellations and full returns.'),('category.png','Category totals are net of discounts and fully returned orders.'),('delivery.png','Denominator: all shipped orders, including subsequently returned orders.')],[('Category performance',category),('Regional purchasing patterns',region),('Delivery service',delivery),('Region × category revenue (INR)',cross.reset_index())])
(OUT/'summary.json').write_text(json.dumps({'revenue':float(completed.net_revenue.sum()),'aov':float(completed.net_revenue.mean()),'repeat_buyer_rate':float(repeat),'on_time_rate':float(1-shipped.late.mean()),'raw_rows':len(raw),'clean_rows':len(orders),'validation':'passed'},indent=2))
print('Report and charts created. SQL reconciliations passed.')
