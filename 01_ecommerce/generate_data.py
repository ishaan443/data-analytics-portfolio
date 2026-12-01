from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
rng=np.random.default_rng(42)
data=ROOT/'data';data.mkdir(exist_ok=True)
n=1800
customers=pd.DataFrame({'customer_id':[f'C{i:05}' for i in range(n)],'region':rng.choice(['North','South','West','East'],n,p=[.32,.28,.25,.15])})
customers.to_csv(data/'customers.csv',index=False)
weights=rng.gamma(1.2,1,n);weights/=weights.sum()
rows=[]
for i in range(10500):
    c=int(rng.choice(n,p=weights)); category=rng.choice(['Electronics','Fashion','Home','Beauty','Sports'],p=[.22,.28,.21,.18,.11])
    month=int(rng.choice(np.arange(1,13),p=np.array([7,7,8,7,8,7,8,8,9,11,11,9])/100))
    date=pd.Timestamp(2025,month,int(rng.integers(1,28)))
    price={'Electronics':4200,'Fashion':1200,'Home':1800,'Beauty':700,'Sports':1600}[category]
    qty=int(rng.integers(1,4)); gross=round(qty*price*rng.uniform(.65,1.4),2);discount=round(gross*rng.choice([0,.05,.1,.15]),2)
    status=rng.choice(['Delivered','Cancelled','Returned'],p=[.88,.06,.06])
    promised=date+pd.Timedelta(days=int(rng.integers(3,8)))
    delay=int(rng.integers(1,6)) if rng.random()<({'East':.27,'North':.14,'South':.1,'West':.13}[customers.iloc[c].region]) else -int(rng.integers(0,3))
    delivered=promised+pd.Timedelta(days=delay) if status!='Cancelled' else pd.NaT
    rows.append([f'O{i:06}',customers.iloc[c].customer_id,date,category,qty,gross,discount,status,promised,delivered])
df=pd.DataFrame(rows,columns=['order_id','customer_id','order_date','category','quantity','gross_amount','discount','status','promised_date','delivered_date'])
df=pd.concat([df,df.iloc[:25]],ignore_index=True)
df.to_csv(data/'orders.csv',index=False,date_format='%Y-%m-%d')
print('Generated 10,500 unique orders, 25 exact duplicate rows, and 1,800 customers. Seed 42.')
