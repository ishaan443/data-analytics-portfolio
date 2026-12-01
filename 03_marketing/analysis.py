# %% Load and validate campaign-day data
from utils import *
data=pd.read_csv(ROOT/'data/campaign_daily.csv',parse_dates=['date'])
assert not data.duplicated(['date','campaign_id']).any()
assert data[['impressions','clicks','conversions','spend','revenue']].ge(0).all().all()
assert (data.clicks<=data.impressions).all() and (data.conversions<=data.clicks).all()
data['month']=data.date.dt.strftime('%Y-%m')
metrics=['impressions','clicks','conversions','spend','revenue']
def aggregate(col):
    t=data.groupby(col,as_index=False)[metrics].sum()
    t['ctr']=t.clicks/t.impressions.replace(0,np.nan)
    t['conversion_rate']=t.conversions/t.clicks.replace(0,np.nan)
    t['cpa']=t.spend/t.conversions.replace(0,np.nan)
    t['roas']=t.revenue/t.spend.replace(0,np.nan)
    return t
channels=aggregate('channel');campaigns=aggregate(['channel','audience']);monthly=aggregate('month')
tot=data[metrics].sum()
kpis={'Spend':f'INR {tot.spend:,.0f}','Conversions':f'{int(tot.conversions):,}','Blended CPA':f'INR {tot.spend/tot.conversions:,.0f}','Blended ROAS':f'{tot.revenue/tot.spend:.2f}x'}
print(json.dumps(kpis,indent=2))

# %% Conservative, budget-neutral paid-channel scenario
# Exclude Email from paid media budget moves: audience size and delivery costs differ.
paid=channels[channels.channel!='Email'].copy()
best=paid.loc[paid.roas.idxmax()];worst=paid.loc[paid.roas.idxmin()]
transfer=min(worst.spend*.1,best.spend*.1)
scenario=paid[['channel','spend','roas']].copy();scenario['proposed_spend']=scenario.spend
scenario.loc[scenario.channel==worst.channel,'proposed_spend']-=transfer
scenario.loc[scenario.channel==best.channel,'proposed_spend']+=transfer
scenario['spend_change']=scenario.proposed_spend-scenario.spend
assert np.isclose(scenario.proposed_spend.sum(),scenario.spend.sum())
# Sensitivity changes marginal ROAS of the receiving channel only.
sensitivity=pd.DataFrame({'receiving_marginal_roas_factor':[.5,.75,1.]})
sensitivity['incremental_attributed_revenue']=transfer*(best.roas*sensitivity.receiving_marginal_roas_factor-worst.roas)
for name,df in [('channel',channels),('campaign',campaigns),('monthly',monthly),('budget_scenario',scenario),('sensitivity',sensitivity)]:df.to_csv(OUT/f'{name}.csv',index=False)

# %% Charts, findings and SQL reconciliation
chart('roas.png','Attributed return by channel',channels.channel,channels.roas,'Revenue / spend (x)')
chart('cpa.png','Cost per conversion by channel',channels.channel,channels.cpa,'INR / conversion')
chart('monthly.png','Monthly blended ROAS',monthly.month,monthly.roas,'Revenue / spend (x)',True)
sql=sql_outputs({'campaign_daily':data})
assert np.allclose(sql[0].roas,channels.roas)
assert np.allclose(sql[0].cpa,channels.cpa)
assert np.allclose(sql[1].conversion_rate,campaigns.conversion_rate)
assert np.allclose(sql[2].roas,monthly.roas)
sections=[('Business question','Which channels and audiences convert efficiently, and what budget experiment is justified by observed performance?'),
('Findings',f'{best.channel} has the highest paid-channel ROAS at {best.roas:.2f}x, compared with {worst.roas:.2f}x for {worst.channel}. Blended conversion rate is {tot.conversions/tot.clicks:.2%}, and blended CPA is INR {tot.spend/tot.conversions:,.0f}. Email is shown separately as an owned channel and is excluded from paid-budget reallocation.'),
('Budget experiment',f'Test moving INR {transfer:,.0f} from {worst.channel} to {best.channel}, capped at 10% of each channel’s observed spend. Keep total paid budget constant. Run the change on a limited test population and compare incremental conversions with a holdout. The sensitivity table applies 50%, 75%, and 100% of historical ROAS to receiving-channel marginal spend; these are assumptions, not forecasts or measured uplift.'),
('Targeting recommendations','Compare prospecting and returning audiences within each channel before changing targeting. Returning audiences can contain customers who would have purchased anyway. Monitor frequency, new-customer share, refunds and contribution margin; do not allocate budget using attributed ROAS alone.'),
('Metric definitions','CTR = clicks / impressions; conversion rate = conversions / clicks; CPA = spend / conversions; ROAS = attributed revenue / spend. All summary ratios use summed numerators and denominators, never simple averages of row-level ratios. Zero denominators produce missing ratios. Here conversions are purchase events, not necessarily new customers; CPA means cost per acquisition event and is not customer acquisition cost.'),
('Attribution and limitations','Synthetic data (seed 101) assumes deduplicated purchase events assigned to one campaign under a simulated seven-day last-click rule, grouped by click date; outcomes are fully matured through October 7, 2025. This aggregate dataset cannot independently audit attribution, overlap or lag. Email spend represents delivery/operating allocation. Revenue excludes no modeled refunds and contains no margin data; ROAS is neither profit nor causal incremental return. Synthetic relationships were designed into the generator.'),
('Quality checks','Validated campaign-day uniqueness, non-negative measures and impressions ≥ clicks ≥ conversions. SQL channel, audience and month metrics match Python. Budget changes sum to zero.')]
report('Marketing Campaign Performance Analysis','July–September 2025 · Campaign-day measurement · Python + SQLite',kpis,sections,[('roas.png','Attributed revenue divided by total spend; owned Email is not directly comparable with paid media.'),('cpa.png','CPA measures cost per conversion event, not cost per new customer.'),('monthly.png','Monthly ratios are calculated from aggregated revenue and spend.')],[('Channel efficiency',channels),('Campaign and audience comparison',campaigns),('Paid budget experiment (INR)',scenario),('Marginal-return sensitivity (INR)',sensitivity)])
(OUT/'summary.json').write_text(json.dumps({'spend':float(tot.spend),'revenue':float(tot.revenue),'conversions':int(tot.conversions),'roas':float(tot.revenue/tot.spend),'cpa':float(tot.spend/tot.conversions),'validation':'passed'},indent=2))
print('Report and charts created. SQL reconciliations passed.')
