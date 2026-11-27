import json,sys
D=json.load(open(sys.argv[1])); V=json.load(open(sys.argv[2])); t=open(sys.argv[3]).read()
pc=lambda v:f'{v:.0f}%'
def sg(v): return ('+' if v>0 else '−' if v<0 else '')+f'{abs(v):.1f}'
r={}
for h in ('1','3','5','10'): r[f'r2_{h}']=pc(D['r2'][h]*100)
r['all_bear3']=pc(D['all']['bear20_3']); r['all_bear5']=pc(D['all']['bear20_5'])
b30=[b for b in D['buckets'] if b['b']=='30–35'][0]; r['b30_below3']=pc(b30['below3'])
r['ecy0_lose10']=pc(D['ecy'][0]['lose10'])
g=D['grid']; r['grid_tot']=str(g['tot'])
for k,y in enumerate(('1881','1950','1990')):
    r[f'grid_beat_{y}']=str(g['beat'][k])
    for key,nm in (('best','best'),('median','med'),('worst','worst')):
        r[f'grid_{nm}_{y}']=sg(g[key][k])+' נק\' אחוז'
rows=[]
for b in D['buckets']:
    cls=' class="hot"' if b['b'] in ('30–35','35 ומעלה') else ''
    f=lambda v: '—' if v!=v else pc(v)
    rows.append(f'<tr{cls}><td>{b["b"]}</td><td class="n">{b["months"]}</td><td class="n">{b["years"]}</td><td class="n">{f(b["bear1"])}</td><td class="n">{f(b["bear3"])}</td><td class="n">{f(b["below3"])}</td><td class="n">{f(b["below5"])}</td><td class="n">{b["s10"]:.1f}%</td><td class="n">{f(b["lose10"])}</td></tr>')
a=D['all']
rows.append(f'<tr class="base"><td>כל החודשים</td><td class="n"></td><td class="n"></td><td class="n">{pc(a["bear20_1"])}</td><td class="n">{pc(a["bear20_3"])}</td><td class="n">{pc(a["below20_3"])}</td><td class="n">{pc(a["below20_5"])}</td><td class="n"></td><td class="n">{pc(a["lose10"])}</td></tr>')
r['bucket_rows']='\n'.join(rows)
r['ecy_rows']='\n'.join(('<tr class="hot">' if i==0 else '<tr>')+f'<td>{e["b"]}</td><td class="n">{e["n"]}</td><td class="n">{e["yrs"]}</td><td class="n">{pc(e["lose5"])}</td><td class="n">{pc(e["lose10"])}</td><td class="n">{e["s10"]:.1f}%</td><td class="n">{e["b10"]:.1f}%</td></tr>' for i,e in enumerate(D['ecy']))
bt=[]
for i,s in enumerate(D['bt']):
    p=s['p']; cls=' class="base"' if i==0 else ' class="ref"' if i==1 else ''
    bt.append(f'<tr{cls}><td>{s["name"]}</td><td class="n">{p[0][0]:.1f}%</td><td class="n">{p[0][1]:.0f}%</td><td class="n">{p[0][2]:.0f}%</td><td class="n">{p[1][0]:.1f}%</td><td class="n">{p[1][1]:.0f}%</td><td class="n">{p[2][0]:.1f}%</td><td class="n">{p[2][1]:.0f}%</td><td class="n">{p[2][2]:.0f}%</td></tr>')
r['bt_rows']='\n'.join(bt)
why={'drop':'ירידה של 20%','time':'עברו 3 שנים',None:'עדיין בחוץ'}
ep=[]
for e in D['episodes']:
    win = '<span class="good">היציאה</span>' if e['bo']>e['st'] else '<span class="bad">ההחזקה</span>'
    if e['back'] is None: win+=' (בינתיים)'
    pb='—' if e['pback'] is None else format(e['pback'],',.0f')
    ep.append(f'<tr><td>{e["out"]}</td><td class="n">{e["cape"]:.1f}</td><td class="n">{e["pout"]:,.0f}</td><td>{e["back"] or "—"}</td><td>{why[e["why"]]}</td><td class="n">{pb}</td><td class="n">×{e["st"]:.2f}</td><td class="n">×{e["bo"]:.2f}</td><td>{win}</td></tr>')
r['ep_rows']='\n'.join(ep)
r['svg_scatter']=V['scatter']; r['svg_ecy']=V['ecy']
for k,v in r.items(): t=t.replace('{{'+k+'}}',v)
import re; left=re.findall(r'\{\{\w+\}\}',t); assert not left,left
open(sys.argv[4],'w').write(t)
