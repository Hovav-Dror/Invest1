# CAPE and market timing (draft)

Builds the draft page "לצאת כשהשוק יקר?", published as a private artifact:
https://claude.ai/artifact/MNyeA6h4Xe4eoNcrctL98Q

```bash
sh scripts/cape_timing/run.sh
```

The output goes to `build/cape_timing/cape-timing.html` (git-ignored). Needs pandas, numpy and xlrd.

## Input

`data/raw/shiller_ie_data.xls`: Robert Shiller's monthly data (`ie_data.xls` from https://shillerdata.com/), downloaded 2026-11-15. It covers 1871-01 to 2024-09, with CAPE and bond returns through 2024-06. A newer file wasn't available that day.

The current figures in the text (CAPE of about 39 to 41, 10-year TIPS at about 2.6% to 2.9%, November 2026) are written into `template.html` by hand, from the sources listed on the page.

## Steps

| File | What it does |
| --- | --- |
| `load.py` | Reads the Data sheet: price, dividends, earnings, CPI, GS10, real total return, CAPE, excess CAPE yield, real bond total return. |
| `buckets.py` | For each month from 1881: crashes within 1, 2, 3 and 5 years (20% off the peak; 20% or 30% below the starting price, monthly averages), and 3, 5 and 10-year real returns for stocks and bonds. Prints the tables by CAPE bucket. |
| `tables.py` | Everything the page shows: R² of 1/CAPE by horizon, tables by CAPE and by excess CAPE yield, the backtests (54 versions of the exit-and-return rule, plus comparison strategies) and the list of exits. |
| `svg.py` | Draws the two charts as SVG. |
| `build.py` | Fills `template.html` with the tables and charts. |

## Assumptions

- Real total returns in dollars, before tax and fees. The alternative is 10-year Treasuries (real total return from Shiller's file).
- A decision made with month t's data takes effect from month t+1. Shiller's earnings lag isn't modelled.
- Prices are monthly averages of daily closes, so drawdowns are smaller than daily ones.
