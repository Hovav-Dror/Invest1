import sys; sys.path.insert(0,sys.argv[2])
from load import load
import pandas as pd, numpy as np
d=load(sys.argv[1]); d=d.loc['1881':'2024-06']
P=d.P.values; TR=d.realTR.values; B=d.realBondTR.values; C=d.CAPE.values; n=len(d)
def fwd(i,h): 
    j=i+12*h; return j if j<n else None
rows=[]
for i in range(n):
    r={'date':d.index[i],'CAPE':C[i],'ECY':d.ECY.values[i]}
    for h in (1,2,3,5):
        j=fwd(i,h)
        if j is None: continue
        w=P[i:j+1]
        r[f'below20_{h}']=float(w.min()<=0.8*P[i])
        r[f'below30_{h}']=float(w.min()<=0.7*P[i])
        # any peak-to-trough >=20% occurring within window (peak may be start or later)
        dd=(w/np.maximum.accumulate(w)).min()
        r[f'bear20_{h}']=float(dd<=0.8)
        r[f'bear30_{h}']=float(dd<=0.7)
        # real TR worst point vs start
        r[f'minreal_{h}']=TR[i:j+1].min()/TR[i]-1
    for h in (3,5,10):
        j=fwd(i,h)
        if j is None or np.isnan(B[j]): continue
        s=(TR[j]/TR[i])**(1/h)-1; b=(B[j]/B[i])**(1/h)-1
        r[f's{h}']=s; r[f'b{h}']=b; r[f'lose{h}']=float(s<b)
    rows.append(r)
R=pd.DataFrame(rows).set_index('date')
R.to_pickle(sys.argv[3])
bins=[0,10,15,20,25,30,35,50]; lab=['<10','10-15','15-20','20-25','25-30','30-35','35+']
R['b']=pd.cut(R.CAPE,bins,labels=lab)
def yrs(x): return x.index.year.nunique()
g=R.dropna(subset=['CAPE']).groupby('b',observed=True)
out=pd.DataFrame({'months':g.size(),'years':g.apply(yrs,include_groups=False)})
for c in ['bear20_1','bear20_3','bear20_5','below20_1','below20_3','below20_5','below30_3','below30_5']:
    out[c]=g[c].mean()*100
print(out.round(0).to_string())
out2=pd.DataFrame({"n10":g.s10.count()})
for c in ['s10','b10']:
    out2[c+'_med']=g[c].median()*100
out2['s10_min']=g.s10.min()*100; out2['s10_max']=g.s10.max()*100
out2['lose10']=g.lose10.mean()*100; out2['lose5']=g.lose5.mean()*100; out2['lose3']=g.lose3.mean()*100
print(out2.round(1).to_string())
# who are the 35+ and 30-35 months with 10y data
x=R[(R.CAPE>=30)&R.s10.notna()]
print(x.groupby(x.index.year).agg(n=('CAPE','size'),cape=('CAPE','mean'),s10=('s10','mean'),b10=('b10','mean')).round(3))
# overall
print('all', R.bear20_3.mean(), R.below20_3.mean(), R.lose10.mean())
# regression R2 of 1/CAPE vs s10, s1
import numpy.linalg as la
for h in (1,3,10):
    col='s%d'%h if h!=1 else None
