from pathlib import Path
import json, sqlite3, base64, html
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent if '__file__' in globals() else Path.cwd()
OUT=ROOT/'outputs'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'figure.facecolor':'#f5f7fb','axes.facecolor':'#f5f7fb','axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','font.size':10})

def chart(name, title, labels, values, ylabel, line=False):
    fig,ax=plt.subplots(figsize=(10,4.6))
    if line: ax.plot(list(labels),list(values),marker='o',color='#167c80',linewidth=2.5)
    else: ax.bar(list(labels),list(values),color='#167c80',width=.65)
    ax.set(title=title,ylabel=ylabel)
    ax.tick_params(axis='x',rotation=25)
    ax.grid(axis='y',alpha=.15)
    if not line: ax.set_ylim(bottom=0)
    fig.tight_layout(); fig.savefig(OUT/name,dpi=150); plt.close(fig)

def report(title, subtitle, kpis, sections, figures, tables):
    cards=''.join(f'<div class="card"><small>{html.escape(k)}</small><strong>{html.escape(str(v))}</strong></div>' for k,v in kpis.items())
    body=''.join(f'<section><h2>{html.escape(h)}</h2><p>{html.escape(t)}</p></section>' for h,t in sections)
    imgs=''.join('<figure><img alt="'+html.escape(caption)+'" src="data:image/png;base64,'+base64.b64encode((OUT/file).read_bytes()).decode()+'"><figcaption>'+html.escape(caption)+'</figcaption></figure>' for file,caption in figures)
    tabs=''.join(f'<section><h2>{html.escape(title)}</h2><div class="table">{df.to_html(index=False,float_format=lambda x:f"{x:,.3f}",border=0)}</div></section>' for title,df in tables)
    css='body{font:16px/1.6 system-ui,sans-serif;background:#f5f7fb;color:#142337;margin:0}main{max-width:1080px;margin:auto;padding:48px 24px}header{border-top:7px solid #167c80}h1{font-size:42px;line-height:1.1;letter-spacing:-1px}h2{font-size:22px}small,.sub{color:#536277}.badge{color:#985f00;font-weight:700}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin:30px 0}.card,section,figure{background:white;border:1px solid #e0e7ed;border-radius:12px;padding:22px;margin:18px 0}.card strong{display:block;font-size:28px;color:#167c80}.card small{font-size:13px}img{width:100%}figure{margin-left:0;margin-right:0}figcaption{font-size:13px;color:#536277}.table{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13px}th,td{text-align:left;padding:10px;border-bottom:1px solid #e0e7ed}th{background:#edf5f5}a{color:#167c80}@media print{main{padding:0}section,figure{break-inside:avoid}h1{font-size:30px}}'
    (OUT/'report.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><style>{css}</style><main><header><p class="badge">PORTFOLIO CASE STUDY · SYNTHETIC DATA</p><h1>{html.escape(title)}</h1><p class="sub">{html.escape(subtitle)}</p></header><div class="cards">{cards}</div>{body}{imgs}{tabs}<footer>Reproducible educational analysis · All monetary values in INR · No real business outcomes claimed</footer></main></html>')

def sql_outputs(frames):
    with sqlite3.connect(':memory:') as conn:
        for name,df in frames.items(): df.to_sql(name,conn,index=False,if_exists='replace')
        sql_text='\n'.join(line for line in (ROOT/'analysis.sql').read_text().splitlines() if not line.lstrip().startswith('--'))
        statements=[s.strip() for s in sql_text.split(';') if s.strip()]
        results=[]
        for i,s in enumerate(statements,1):
            result=pd.read_sql_query(s,conn); result.to_csv(OUT/f'sql_{i}.csv',index=False); results.append(result)
    return results
