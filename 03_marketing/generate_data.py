from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
data=ROOT/'data';data.mkdir(exist_ok=True)
rng=np.random.default_rng(101);rows=[]
channels={'Search':(.045,.05,18,1500),'Social':(.026,.028,9,1200),'Display':(.009,.012,6,1000),'Email':(.075,.075,2,1050)}
for day in pd.date_range('2025-07-01','2025-09-30'):
    for channel,(ctr,cvr,cpc,aov) in channels.items():
        for audience in ['Prospecting','Returning']:
            imps=int(rng.integers(1800,9500));clicks=int(rng.binomial(imps,ctr));conv=int(rng.binomial(clicks,min(cvr*(1.5 if audience=='Returning' else 1),1)))
            spend=round(clicks*cpc*rng.uniform(.8,1.2)+20,2)
            revenue=round(conv*aov*rng.uniform(.8,1.2),2)
            rows.append([str(day.date()),channel+'_'+audience,channel,audience,imps,clicks,conv,spend,revenue])
df=pd.DataFrame(rows,columns=['date','campaign_id','channel','audience','impressions','clicks','conversions','spend','revenue'])
df.to_csv(data/'campaign_daily.csv',index=False)
print(f'Generated {len(df)} campaign-day rows, 8 campaigns, 4 channels. Seed 101.')
