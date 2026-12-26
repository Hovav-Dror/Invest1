"""Static images for the young-couples blog post. Run from anywhere; needs Google Chrome.

Numbers are computed with invest_core, using the site's published defaults (data to January 2026).
The notebook page loads the "Gveret Levin" handwriting font from Google Fonts when rendered.
young-couples-3-calculator.png is a screenshot of the live site (#young-equity), not made here.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from invest_core import calculations as c  # noqa: E402
from invest_core.data import load_data  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TEAL, ORANGE, INK, MUTED, GRID, GRAY = "#00897b", "#c0582b", "#1f2328", "#5f6670", "#e3e5e8", "#9aa1a9"
W = 760


def text(x, y, s, size=18, fill=INK, weight=400, anchor="middle", ltr=False):
    d = ' direction="ltr"' if ltr else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}"{d}>{s}</text>'


def rect(x, y, w, h, fill):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"/>'


def page(title, body, h):
    return f"""<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><style>
body{{margin:0;background:#fff;color:{INK};font-family:"Arial Hebrew",Arial,sans-serif}}
.w{{width:{W}px;height:{h}px;box-sizing:border-box;padding:24px 24px 0}}
h1{{font-size:27px;margin:0 0 14px;line-height:1.25}} svg{{display:block;overflow:visible}}
svg text{{font-family:"Arial Hebrew",Arial,sans-serif}}</style>
<div class="w"><h1>{title}</h1>{body}</div></html>"""


def notebook():
    qs = [
        ("כמה שמים בצד כל חודש?", 0), ("כמה דמי ניהול אנחנו משלמים בפנסיה??", 0),
        ("החיסכון: מניות או משהו סולידי?", 0), ("דירה: עכשיו? עוד 4 שנים?", 0),
        ("כמה משכנתא ייתנו לנו", 0), ("מה אם הבורסה יורדת שבוע לפני?", 1),
        ("לשכור זה באמת לזרוק כסף?", 0), ("לשאול את ההורים...", 0),
    ]
    rows = "".join(
        f'<div class="q" style="margin-right:{(i*37)%23 + ind*46}px;transform:rotate({((i*7)%5-2)*0.22:.2f}deg)">{"" if ind else "–&nbsp; "}{q}</div>'
        for i, (q, ind) in enumerate(qs))
    return f"""<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gveret+Levin&display=block"><style>
body{{margin:0}} .p{{position:relative;width:{W}px;height:560px;box-sizing:border-box;overflow:hidden;background:#f6f3ec;
background-image:linear-gradient(#d5dfe6 1px,transparent 1px);background-size:100% 52px;background-position:0 38px;
font-family:"Gveret Levin";color:#1d2b6b;padding:40px 96px 0 30px}}
.p:before{{content:"";position:absolute;top:0;bottom:0;right:72px;border-right:1.5px solid #dba6a0}}
.t{{font-size:44px;line-height:52px;height:52px;margin-bottom:0}} .q{{font-size:35px;line-height:52px;height:52px;white-space:nowrap}}
</style><div class="p"><div class="t">כסף, דברים שצריך להחליט</div>{rows}</div></html>"""


def pension():
    s = c.pension_fees_steps().set_index("step").balance_loss
    p = c.pension_fees()
    end = p[p.age == p.age.max()].set_index("scenario").balance
    rows = [("עוד 1% מכל הפקדה", s["deposit_1"], GRAY), ("עוד 0.1% בשנה מהצבירה", s["balance_01"], ORANGE),
            ("התקרה בחוק, במקום הממוצע בשוק", end["yours"] - end["cap"], ORANGE)]
    w = W - 48
    k = (w - 110) / max(v for _, v, _ in rows)
    out = [f'<svg width="{w}" height="250">']
    for i, (label, v, col) in enumerate(rows):
        y = i * 82
        out += [text(w, y + 20, label, 19, anchor="start"), rect(w - v * k, y + 32, v * k, 28, col),
                text(w - v * k - 10, y + 53, f"{v/1000:.0f} אלף ש״ח", 19, weight=700, anchor="start")]
    return page("כמה דמי הניהול בפנסיה עולים עד הפרישה", "".join(out) + "</svg>", 340)


def before_after():
    def at(q):
        r = c.affordability(equity=q, renovation=100000)
        return r[r.point == "now"].iloc[0]
    w, base = W - 48, 332
    k = 300 / 1.112e6
    out = [f'<svg width="{w}" height="400">']
    tops = []
    for cx, r, name in ((w - 150, at(400000), "לפני הירידה"), (w - 440, at(280000), "אחרי ירידה של 30%")):
        own = r.max_price - r.mortgage
        hm, ho = r.mortgage * k, own * k
        out += [rect(cx - 85, base - hm, 170, hm, GRAY), rect(cx - 85, base - hm - ho, 170, ho - 2, TEAL),
                text(cx, base - hm / 2, "משכנתא", 18, "#fff", 700), text(cx, base - hm / 2 + 24, f"{r.mortgage/1000:.0f} אלף", 19, "#fff", 700),
                text(cx, base - hm - ho / 2 + 6, f"מהחיסכון {own/1000:.0f} אלף", 18, "#fff", 700),
                text(cx, base + 30, name, 19, weight=700),
                text(cx, base + 56, f"מתוך חיסכון של {r.equity/1000:.0f} אלף", 16, MUTED),
                text(cx, base - hm - ho - 12, f"דירה של {r.max_price/1e6:.2f} מיליון", 21, weight=700)]
        tops.append((cx, base - hm - ho))
        prev = r.max_price if cx == w - 150 else prev - r.max_price
    x = tops[1][0] - 112
    out += [f'<path d="M{x+10} {tops[0][1]}H{x}V{tops[1][1]}H{x+10}" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>',
            text(x - 10, (tops[0][1] + tops[1][1]) / 2 + 6, f"פחות {round(prev/1e4)*10} אלף", 21, ORANGE, 700, "start")]
    return page("הפסד של 120 אלף, דירה זולה ב-440 אלף", "".join(out) + "</svg>", 480)


def down():
    data = load_data()
    fund = c.down_payment(data, years=4, stock_share=0.0)
    mix = c.down_payment(data, years=4, stock_share=0.6)
    w, top, h = W - 48, 8, 350
    left = 48
    t = fund.start.dt.year + (fund.start.dt.month - 1) / 12
    lo, hi = 0.4, 2.0
    X = lambda v: left + (v - 1986) / (2022.2 - 1986) * (w - left)
    Y = lambda v: top + (hi - v) / (hi - lo) * h
    assert mix.apartment.max() < hi and fund.apartment.max() < hi, (mix.apartment.max(), fund.apartment.max())
    out = [f'<svg width="{w}" height="{top+h+62}">']
    for g in (0.6, 0.8, 1.2, 1.4, 1.6, 1.8):
        out += [f'<path d="M{left} {Y(g):.1f}H{w}" stroke="{GRID}"/>']
    for g in (0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8):
        out += [text(0, Y(g) + 6, f"{g*100:.0f}%", 16, MUTED, anchor="start", ltr=True)]
    out += [f'<path d="M{left} {Y(1):.1f}H{w}" stroke="{INK}" stroke-width="1.6"/>',
            text(X(2007.4), Y(1) - 9, "הדירה שתכננו", 16)]
    for r, col, sw in ((fund, TEAL, 3), (mix, ORANGE, 3)):
        pts = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in zip(t, r.apartment))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>')
    for yr in range(1990, 2021, 5):
        out.append(text(X(yr), top + h + 24, yr, 16, MUTED, ltr=True))
    out.append(text(left + (w - left) / 2, top + h + 52, "מתי התחילו לחסוך (קנייה אחרי 4 שנים)", 17, MUTED))
    out += ["@@LABELS@@", "</svg>"]
    f = fund.set_index("start").apartment
    m = mix.set_index("start").apartment
    lab = [text(X(1987.75), Y(f["1987-10"].iloc[0]) + 28, "57%: גל העלייה", 17, TEAL, 700),
           f'<circle cx="{X(1987.75):.1f}" cy="{Y(f["1987-10"].iloc[0]):.1f}" r="5" fill="{TEAL}"/>',
           text(X(2007.5), Y(m["2007-07"].iloc[0]) + 28, "56%: משבר 2008", 17, ORANGE, 700),
           f'<circle cx="{X(2007.5):.1f}" cy="{Y(m["2007-07"].iloc[0]):.1f}" r="5" fill="{ORANGE}"/>',
           text(X(2001), Y(1.52), "הכול בקרן כספית", 18, TEAL, 700),
           text(X(1990.2), Y(1.62), "60% ב-S&amp;P 500", 18, ORANGE, 700)]
    return page("כמה מהדירה שתכננו החיסכון הספיק לקנות", "".join(out).replace("@@LABELS@@", "".join(lab)), 500)


def crises():
    eps = [("1987", "ת״א", -55, -3), ("1989", "S&amp;P 500", -24, 25), ("1994", "ת״א", -59, 11), ("2000", "ת״א", -45, -9),
           ("2007", "S&amp;P 500", -52, 7), ("2020", "ת״א", -22, 0), ("2022", "ת״א", -26, 0)]
    w = W - 48
    zero, k, rh = 415, 5.0, 48
    out = [f'<svg width="{w}" height="{44+rh*len(eps)+10}">',
           text(zero + 12, 16, "דירות", 18, TEAL, 700, "end"), text(zero - 12, 16, "מניות", 18, MUTED, 700, "start")]
    for i, (yr, mk, s, h) in enumerate(eps):
        y = 34 + i * rh
        out += [text(w, y + 21, yr, 19, weight=700, anchor="start"), text(w - 52, y + 21, mk, 16, MUTED, anchor="start"),
                rect(zero + s * k, y, -s * k, 30, GRAY), text(zero + s * k - 8, y + 21, f"−{-s}%", 18, anchor="end", ltr=True)]
        num = f"+{h}%" if h > 0 else (f"−{-h}%" if h < 0 else "0%")
        # Homes: rises go right of zero; falls are drawn over the stock bar, on the losing side.
        if h > 0:
            out.append(rect(zero, y, h * k, 30, TEAL))
        elif h < 0:
            out.append(rect(zero + h * k, y, -h * k, 30, TEAL))
        out.append(text(zero + max(h, 0) * k + 8, y + 21, num, 18, TEAL, 700, "start", True))
    out.append(f'<path d="M{zero} 26V{34+rh*len(eps)-10}" stroke="{INK}" stroke-width="1.6"/></svg>')
    return page("שבע ירידות בבורסה, ומה קרה אז למחירי הדירות", "".join(out), 460)


IMAGES = {"young-couples-1-notebook": (notebook, 560), "young-couples-2-pension": (pension, 340), "young-couples-4-before-after": (before_after, 480),
          "young-couples-5-down": (down, 500), "young-couples-6-crises": (crises, 460)}

if __name__ == "__main__":
    only = sys.argv[1:]
    for name, (make, h) in IMAGES.items():
        if only and name not in only:
            continue
        src = HERE / f"{name}.html"
        src.write_text(make())
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                        f"--window-size={W},{h}", "--virtual-time-budget=6000", f"--screenshot={HERE/name}.png", src.as_uri()],
                       check=True, capture_output=True, timeout=50)
        src.unlink()
        print(name)
