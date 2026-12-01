# %% Validate the monthly at-risk population
from utils import *
panel=pd.read_csv(ROOT/'data/customer_months.csv')
assert not panel.duplicated(['customer_id','month']).any()
assert panel.churned.isin([0,1]).all()
assert (panel.prior_30d_sessions>=0).all()
assert panel.groupby('customer_id').churned.sum().le(1).all()
for _,g in panel.groupby('customer_id'):
    g=g.sort_values('month')
    assert list(g.tenure_month)==list(range(len(g)))
    assert g.churned.iloc[:-1].eq(0).all()
panel['engagement']=np.where(panel.prior_30d_sessions<5,'Low (<5 sessions)','Engaged (5+ sessions)')
monthly=panel.groupby('month',as_index=False).agg(at_risk=('customer_id','count'),churned=('churned','sum'))
monthly['churn_rate']=monthly.churned/monthly.at_risk
monthly['retention_rate']=1-monthly.churn_rate
print(f'Validated {len(panel):,} customer-months; {panel.customer_id.nunique():,} unique customers.')

# %% Compare segments with uncertainty intervals
def segments(col):
    s=panel.groupby(col,as_index=False).agg(customer_months=('customer_id','count'),churned=('churned','sum'))
    s['churn_rate']=s.churned/s.customer_months
    # Wilson interval; repeated observations mean these are descriptive, not causal inference.
    n=s.customer_months;p=s.churn_rate;z=1.96
    center=(p+z*z/(2*n))/(1+z*z/n);half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    s['approx_ci_low']=center-half;s['approx_ci_high']=center+half
    return s
contract=segments('contract');engagement=segments('engagement');plan=segments('plan');payment=segments('prior_30d_payment_failed')
sizes=panel[panel.tenure_month==0].groupby('cohort').size()
cohort_rows=[]
for cohort,size in sizes.items():
    max_age=12-int(cohort[-2:])
    for age in range(12):
        active=panel[(panel.cohort==cohort)&(panel.tenure_month==age)]
        retention=(len(active)-active.churned.sum())/size if age<=max_age else np.nan
        cohort_rows.append([cohort,age,int(size),retention])
cohorts=pd.DataFrame(cohort_rows,columns=['cohort','month_index','starting_customers','end_month_retention'])
matrix=cohorts.pivot(index='cohort',columns='month_index',values='end_month_retention')
overall=panel.churned.sum()/len(panel)
low=engagement[engagement.engagement.str.startswith('Low')].iloc[0];high=engagement[engagement.engagement.str.startswith('Engaged')].iloc[0]
kpis={'Customer-months':f'{len(panel):,}','Weighted monthly churn':f'{overall:.1%}','Low-engagement churn':f'{low.churn_rate:.1%}','Engaged churn':f'{high.churn_rate:.1%}'}
for name,df in [('monthly',monthly),('contract',contract),('engagement',engagement),('plan',plan),('payment',payment),('cohorts',cohorts)]:df.to_csv(OUT/f'{name}.csv',index=False)
print(json.dumps(kpis,indent=2))

# %% Visualize cohorts and reconcile SQL
chart('monthly.png','Monthly churn among customers at risk',monthly.month,monthly.churn_rate*100,'Monthly churn (%)',True)
chart('segments.png','Churn by prior-period engagement',engagement.engagement,engagement.churn_rate*100,'Customer-month churn (%)')
fig,ax=plt.subplots(figsize=(11,5))
cmap=plt.get_cmap('YlGnBu').copy();cmap.set_bad('#ededed')
im=ax.imshow(np.ma.masked_invalid(matrix.values),vmin=0,vmax=1,cmap=cmap,aspect='auto')
ax.set(xticks=range(12),xticklabels=range(12),yticks=range(len(matrix)),yticklabels=matrix.index,xlabel='Month index (0 = first month)',title='Cohort retention at end of each month')
for i in range(len(matrix)):
    for j in range(12):
        v=matrix.iloc[i,j]
        if pd.notna(v):ax.text(j,i,f'{v:.0%}',ha='center',va='center',fontsize=8,color='white' if v>.6 else '#142337')
fig.colorbar(im,ax=ax,label='Retention');fig.tight_layout();fig.savefig(OUT/'cohorts.png',dpi=150);plt.close(fig)
sql=sql_outputs({'customer_months':panel})
assert np.allclose(sql[0].churn_rate,monthly.churn_rate)
assert np.allclose(sql[1].churn_rate,contract.churn_rate)
assert np.allclose(sql[2].end_month_retention,cohorts.dropna().sort_values(['cohort','month_index']).end_month_retention)
sections=[('Business question','Which customer segments have higher observed monthly churn, and where should a retention experiment focus?'),
('Findings',f'Weighted monthly churn is {overall:.1%}. Customer-months with fewer than five prior-period sessions have {low.churn_rate:.1%} churn versus {high.churn_rate:.1%} for engaged customers, a difference of {(low.churn_rate-high.churn_rate)*100:.1f} percentage points. Segment denominators and approximate intervals are included below.'),
('Recommended actions','Test an onboarding or re-engagement intervention for low-session customers. Separately test payment-recovery reminders for prior failed payments. Randomize at customer level and track next-month churn, service cost, and complaints. Treat contract and engagement differences as associations; annual-plan selection and other confounders prevent a causal conclusion.'),
('Metric definitions','A row represents a customer active at the start of a month (including newly activated customers at that month boundary). Churn means cancellation during that month. Monthly churn = cancellations / customers at risk. Overall weighted rate = total churn events / total customer-months, not annual customer churn. Features summarize the period before the outcome month; new-customer features represent simulated pre-activation trial activity. Cohort retention = customers surviving through the end of age month / initial cohort size.'),
('Censoring and limitations','Observation ends in December 2025. Unobservable future cohort cells are blank, never zero. Churn is absorbing and reactivation is excluded. All data and risk relationships are synthetic (seed 73). Approximate 95% Wilson intervals treat customer-months as independent; repeat observations and synthetic generation mean they are descriptive only. A real study should use customer-clustered uncertainty and randomized tests. No predictive model or realized retention uplift is claimed.'),
('Quality checks','Checked unique customer-month keys, binary churn, non-negative sessions, continuous tenure, and no observations after churn. SQL monthly rates, contract segments and observed cohort retention agree with Python.')]
report('Customer Retention & Churn Analysis','January–December 2025 · Subscription customer panel · Python + SQLite',kpis,sections,[('monthly.png','Each monthly denominator includes customers active at the month boundary.'),('segments.png','Engagement is measured before the outcome month.'),('cohorts.png','Gray cells are future periods not yet observed; month 0 is end-of-first-month retention.')],[('Monthly rates',monthly),('Contract comparison',contract),('Engagement comparison',engagement),('Plan comparison',plan),('Prior payment failure comparison',payment)])
(OUT/'summary.json').write_text(json.dumps({'customer_months':len(panel),'unique_customers':int(panel.customer_id.nunique()),'weighted_monthly_churn':float(overall),'validation':'passed'},indent=2))
print('Report and charts created. SQL reconciliations passed.')
