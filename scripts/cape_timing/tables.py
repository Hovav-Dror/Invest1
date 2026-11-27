# computes everything the page needs, writes JSON
import sys, json; sys.path.insert(0,sys.argv[2])
from load import load
import pandas as pd, numpy as np
d=load(sys.argv[1]).loc['1881':'2024-06']; R=pd.read_pickle(sys.argv[3])
out={}
# scatter
z=R[['CAPE','s10']].dropna()
out['scatter']=[[round(c,2),round(s*100,2),i.year] for i,(c,s) in z.iterrows()]
a,b=np.polyfit(1/z.CAPE,z.s10,1); out['fit']=[a,b]
# R2
r2={}
for h in (1,3,5,10):
    y=(d.realTR.shift(-12)/d.realTR-1) if h==1 else R[f's{h}']
    q=pd.concat([1/R.CAPE,y],axis=1).dropna(); r2[h]=float(np.corrcoef(q.iloc[:,0],q.iloc[:,1])[0,1]**2)
out['r2']=r2
# bucket crash table
bins=[0,10,15,20,25,30,35,50]; lab=['מתחת ל-10','10–15','15–20','20–25','25–30','30–35','35 ומעלה']
R['b']=pd.cut(R.CAPE,bins,labels=lab)
rows=[]
for l in lab:
    x=R[R.b==l]; x3=x.dropna(subset=['bear20_3'])
    eps=sorted(set(x3.index.year)); 
    rows.append(dict(b=l,months=len(x3),years=len(eps),first=int(min(eps)) if eps else None,
      bear1=x.bear20_1.mean()*100,bear3=x.bear20_3.mean()*100,below3=x.below20_3.mean()*100,below5=x.below20_5.mean()*100,
      s10=x.s10.median()*100,lose10=x.lose10.mean()*100,n10y=len(set(x.dropna(subset=['s10']).index.year))))
out['buckets']=rows
out['all']={k:float(R[k].mean()*100) for k in ['bear20_1','bear20_3','bear20_5','below20_3','below20_5','lose10']}
# ECY
eb=[-1,0.01,0.02,0.03,0.05,1]; el=['עד 1%','1%–2%','2%–3%','3%–5%','מעל 5%']
R['e']=pd.cut(R.ECY,eb,labels=el)
out['ecy']=[dict(b=l,n=int(R[R.e==l].lose10.count()),yrs=int(R[R.e==l].dropna(subset=['lose10']).index.year.nunique()),
   lose10=float(R[R.e==l].lose10.mean()*100),lose5=float(R[R.e==l].lose5.mean()*100),s10=float(R[R.e==l].s10.median()*100),b10=float(R[R.e==l].b10.median()*100)) for l in el]
# backtests
rs=(d.realTR.shift(-1)/d.realTR-1).values; rb=(d.realBondTR.shift(-1)/d.realBondTR-1).values
C=d.CAPE.values; P=d.P.values; idx=d.index; n=len(d)-1
def stats(w,start):
    m=(idx[:-1]>=start)
    r=w[:n][m]*rs[:n][m]+(1-w[:n][m])*rb[:n][m]
    v=np.cumprod(1+r); return [float((v[-1]**(12/len(r))-1)*100), float(((v/np.maximum.accumulate(v)).min()-1)*100), float((1-w[:n][m]).mean()*100)]
def rule(T,X,L,rearm):
    w=np.ones(n+1); out_=False; armed=True; t0=0; px=0; evs=[]
    for t in range(n+1):
        if out_:
            if P[t]<=(1-X)*px or t-t0>=12*L:
                out_=False; armed=False; evs[-1].update(back=t,why='drop' if P[t]<=(1-X)*px else 'time')
        else:
            if not armed and (rearm is None or C[t]<T-rearm): armed=True
            if armed and C[t]>T: out_=True; t0=t; px=P[t]; evs.append(dict(out=t))
        w[t]=0 if out_ else 1
    return w,evs
def simple(T,Tb):
    w=np.ones(n+1); o=False
    for t in range(n+1):
        if not o and C[t]>T: o=True
        elif o and C[t]<Tb: o=False
        w[t]=0 if o else 1
    return w
strategies=[
 ('קנייה והחזקה: 100% מניות',np.ones(n+1)),
 ('תמהיל קבוע: 60% מניות, 40% אג"ח',np.full(n+1,.6)),
 ('יוצאים מעל 30, חוזרים מתחת ל-25',simple(30,25)),
 ('יוצאים מעל 35, חוזרים מתחת ל-30',simple(35,30)),
 ('הכלל המוצע: מעל 30, עד 3 שנים או ירידה של 20%',rule(30,.2,3,None)[0]),
 ('אותו כלל, עם סף 25',rule(25,.2,3,None)[0]),
 ('אותו כלל, עם סף 35 ועד 5 שנים',rule(35,.2,5,None)[0]),
 ('הטיה הדרגתית: 100% מניות במכפיל 20, יורד עד 50% במכפיל 40',np.clip(1-(C-20)/20*.5,.5,1)),
]
wt=np.clip(1-(C-20)/20*.5,.5,1); avg=wt[idx>='1881'].mean()
strategies.append((f'תמהיל קבוע עם אותו ממוצע מניות ({avg*100:.0f}%)',np.full(n+1,avg)))
out['bt']=[dict(name=nm,p=[stats(w,s) for s in ('1881','1950','1990')]) for nm,w in strategies]
# grid: how many of 27 variants beat B&H by period
bh=[stats(np.ones(n+1),s)[0] for s in ('1881','1950','1990')]
cnt=[0,0,0]; tot=0; diffs=[[],[],[]]
for T in (25,30,35):
  for X in (.1,.2,.3):
    for L in (2,3,5):
      for rearm in (None,5):
        w=rule(T,X,L,rearm)[0]; tot+=1
        for k,s in enumerate(('1881','1950','1990')):
            r=stats(w,s)[0]; diffs[k].append(r-bh[k]); cnt[k]+= r>bh[k]+0.0001
out['grid']=dict(tot=tot,beat=cnt,best=[max(x) for x in diffs],worst=[min(x) for x in diffs],median=[float(np.median(x)) for x in diffs])
# episodes for proposed rule
w,evs=rule(30,.2,3,None); ep=[]
for e in evs:
    o=e['out']; b=e.get('back',n)
    ep.append(dict(out=idx[o].strftime('%m/%Y'),cape=float(C[o]),pout=float(P[o]),back=idx[b].strftime('%m/%Y') if 'back' in e else None,why=e.get('why'),pback=float(P[b]) if 'back' in e else None,
       st=float(np.prod(1+rs[o:b])),bo=float(np.prod(1+rb[o:b]))))
out['episodes']=ep
json.dump(out,open(sys.argv[4],'w'),ensure_ascii=False,indent=0)
print(json.dumps({k:out[k] for k in ['r2','all','grid','ecy','episodes']},ensure_ascii=False,indent=0)); 
for r in out['bt']: print(r['name'],[[round(v,1) for v in p] for p in r['p']])
for r in out['buckets']: print({k:(round(v,0) if isinstance(v,float) else v) for k,v in r.items()})
