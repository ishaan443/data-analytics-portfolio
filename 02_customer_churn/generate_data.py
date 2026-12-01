from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
data=ROOT/'data';data.mkdir(exist_ok=True)
rng=np.random.default_rng(73);rows=[]
for i in range(1600):
    cohort=int(rng.integers(1,10)); plan=rng.choice(['Basic','Plus','Premium'],p=[.5,.33,.17]); contract=rng.choice(['Monthly','Annual'],p=[.76,.24])
    for m in range(cohort,13):
        sessions=int(rng.poisson({'Basic':7,'Plus':11,'Premium':15}[plan]))
        tickets=int(rng.poisson(.6)); payment_failed=int(rng.random()<.055)
        probability=np.clip(.035+(.045 if contract=='Monthly' else -.02)+(.12 if sessions<5 else 0)+.075*(tickets>=2)+.17*payment_failed,0,.8)
        churn=int(rng.random()<probability)
        rows.append([f'U{i:05}',f'2025-{cohort:02}',f'2025-{m:02}',m-cohort,plan,contract,sessions,tickets,payment_failed,churn])
        if churn:break
df=pd.DataFrame(rows,columns=['customer_id','cohort','month','tenure_month','plan','contract','prior_30d_sessions','prior_30d_tickets','prior_30d_payment_failed','churned'])
df.to_csv(data/'customer_months.csv',index=False)
print(f'Generated {len(df):,} customer-months for 1,600 customers. Seed 73.')
