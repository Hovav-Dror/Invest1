import json,sys
D=json.load(open(sys.argv[1]))
def scatter():
    W,H=640,380; L,Rm,T,B=48,16,16,44
    x0,x1,y0,y1=4,46,-8,20
    X=lambda c:L+(c-x0)/(x1-x0)*(W-L-Rm); Y=lambda v:T+(y1-v)/(y1-y0)*(H-T-B)
    s=[f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="מכפיל שילר בתחילת התקופה מול התשואה הריאלית השנתית ב-10 השנים שאחריה">']
    s.append(f'<rect x="{X(39):.1f}" y="{T}" width="{X(41)-X(39):.1f}" height="{H-T-B}" class="today"/>')
    for v in range(-5,21,5):
        s.append(f'<line x1="{L}" x2="{W-Rm}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="{"zero" if v==0 else "grid"}"/><text x="{L-6}" y="{Y(v)+4:.1f}" class="tick" text-anchor="end">{v}%</text>')
    for c in range(5,46,5):
        s.append(f'<text x="{X(c):.1f}" y="{H-B+18}" class="tick" text-anchor="middle">{c}</text>')
    s.append(f'<text x="{(L+W-Rm)/2}" y="{H-6}" class="axis" text-anchor="middle">מכפיל שילר בתחילת התקופה</text>')
    for c,v,yr in D['scatter']:
        cls='pt hi' if c>=30 else 'pt'
        s.append(f'<circle cx="{X(c):.1f}" cy="{Y(v):.1f}" r="2.2" class="{cls}"/>')
    a,b=D['fit']; pts=' '.join(f'{X(c):.1f},{Y((a/c+b)*100):.1f}' for c in [5+i*0.5 for i in range(83)])
    s.append(f'<polyline points="{pts}" class="fit"/>')
    s.append(f'<line x1="{L}" x2="{W-Rm}" y1="{Y(2.75):.1f}" y2="{Y(2.75):.1f}" class="tips"/>')
    s.append(f'<text x="{X(27):.1f}" y="{Y(2.75)-6:.1f}" class="lbl tipsl" text-anchor="middle">אג"ח צמודות ל-10 שנים היום: כ-2.7%</text>')
    s.append(f'<text x="{X(40):.1f}" y="{T+14}" class="lbl" text-anchor="middle">היום</text>')
    s.append(f'<text x="{X(36.5):.1f}" y="{Y(-6.5):.1f}" class="lbl hil" text-anchor="middle">1929, 1997–2002</text>')
    s.append('</svg>'); return '\n'.join(s)
def ecybars():
    rows=D['ecy']; W,H=640,250; L,Rm,T,B=40,16,24,52
    n=len(rows); bw=(W-L-Rm)/n
    Y=lambda v:T+(60-v)/60*(H-T-B)
    s=[f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="שיעור החודשים שבהם מניות הניבו פחות מאג״ח ב-10 השנים שאחריהם, לפי פער התשואות">']
    for v in (0,20,40,60):
        s.append(f'<line x1="{L}" x2="{W-Rm}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="{"zero" if v==0 else "grid"}"/><text x="{L-6}" y="{Y(v)+4:.1f}" class="tick" text-anchor="end">{v}%</text>')
    # RTL: first bucket on the right
    for i,r in enumerate(rows):
        x=W-Rm-(i+1)*bw+bw*0.2; w=bw*0.6; v=r['lose10']
        cls='bar now' if i==0 else 'bar'
        s.append(f'<rect x="{x:.1f}" y="{Y(v):.1f}" width="{w:.1f}" height="{Y(0)-Y(v):.1f}" class="{cls}"/>')
        s.append(f'<text x="{x+w/2:.1f}" y="{Y(v)-6:.1f}" class="val" text-anchor="middle">{v:.0f}%</text>')
        s.append(f'<text x="{x+w/2:.1f}" y="{H-B+18}" class="tick" text-anchor="middle">{r["b"]}</text>')
        if i==0: s.append(f'<text x="{x+w/2:.1f}" y="{H-B+36}" class="lbl" text-anchor="middle">כאן היום</text>')
    s.append('</svg>'); return '\n'.join(s)
json.dump({'scatter':scatter(),'ecy':ecybars()},open(sys.argv[2],'w'),ensure_ascii=False)
