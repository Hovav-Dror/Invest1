import pandas as pd, numpy as np, sys
S=sys.argv[1] if len(sys.argv)>1 else None
def load(path):
    d=pd.read_excel(path,sheet_name='Data',header=None,skiprows=8)
    d=d.iloc[:,[0,1,2,3,4,6,7,9,12,14,16,17,18]]
    d.columns=['date','P','D','E','CPI','GS10','realP','realTR','CAPE','TRCAPE','ECY','bondM','realBondTR']
    d=d[pd.to_numeric(d['date'],errors='coerce').notna()].copy()
    for c in d.columns: d[c]=pd.to_numeric(d[c],errors='coerce')
    y=np.floor(d.date).astype(int); m=np.round((d.date-y)*100).astype(int)
    d.index=pd.to_datetime(dict(year=y,month=m,day=1)); d=d.drop(columns='date')
    # realBondTR missing last month; fine
    return d
