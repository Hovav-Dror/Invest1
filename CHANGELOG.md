# Changelog

## [Unreleased]

- Usage tracking receives only the page address and view name, not the calculator values kept in the link (equity, income and so on). Shareable links are unchanged. Takes effect once the AppUsage1 tracker with `data-hash-query` support is deployed too.

- Blog draft for "כמותית" on the young-couples section in `docs/blog/young-couples`: shorter post text covering the whole section, with one topic per heading (monthly saving, expected expenses and emergency fund, pension fees, insurance, home and down payment, rent vs buy, prepaying, concentration, kids), and six images (notebook page, pension fees, calculator screenshot, home price before and after a loss, down-payment outcomes over time, stock falls vs home prices). `make_charts.py` computes the chart numbers with `invest_core`, except the stock-falls list, and renders the PNGs. `make_wordpress.py` turns `post.md` into HTML for the WordPress classic editor (`post-wordpress.html`) and a local `preview.html`.
- Young-couples blog post: clearer sentence on monthly saving, neutral wording instead of addressing the reader, and references to the AI post by topic, since it is no longer the previous post.

## Git history

Reconstructed from 109 commits through `d365d68`. Dates are commit dates. Subjects are shortened or redacted where needed.

### 2026-11

- 2026-11-28 · `d365d68` — Link previews: og and twitter tags with a 1200x630 image
- 2026-11-28 · `c76fcea` — Where to invest: per-broker terms, USSC section, US-purchase footnote
- 2026-11-27 · `c98cc4b` — CAPE timing analysis: scripts, Shiller source data, ignore build/
- 2026-11-23 · `6cb5688` — AI page: opening question compares stocks with a solid investment
- 2026-11-20 · `4cf295f` — Lazy portfolios: show the period in chart titles; year controls only where used
- 2026-11-14 · `f78c9dc` — AI page: notebook images end with "plan by a modest return"; link from intro
- 2026-11-14 · `c029d5b` — AI and passive investing: new page, from the reviewed draft
- 2026-11-13 · `816e854` — Small not-advice note at the bottom of every page
- 2026-11-13 · `3fcf195` — Intro: hero covers savings for a home, third start card for young couples
- 2026-11-13 · `4ca82b9` — Remove the old single-elephant images, no longer used
- 2026-11-13 · `a7b2001` — Where to invest: new page comparing bank, Israeli brokers and foreign brokers
- 2026-11-13 · `86798c0` — Young couples review: clearer conclusions, prepay balance input, consistent numbers
- 2026-11-12 · `6d54d12` — Buy vs rent: how to read the numbers, results table, plainer table headers; stocks page bottom line matches the table
- 2026-11-12 · `244d441` — Down-payment page: one clear measure (how much of the planned home), table of results, plainer wording
- 2026-11-12 · `022f74a` — Down-payment chart: clearer zone labels
- 2026-11-12 · `3c390ef` — Charts: green and orange zones with labels at the line; section 102 on the concentration page
- 2026-11-12 · `38a2bba` — Charts: arrow labels for what above and below the line mean
- 2026-11-12 · `c7d0600` — Young couples: 60% stock default, prepay tracks and shorter term, directive 329 for family loans, sourced insurance prices
- 2026-11-12 · `8675fb2` — Young couples: buy vs rent as two paths to the same home, keep the study fund long, save monthly
- 2026-11-12 · `4f5a743` — Signed numbers keep the sign on the left in RTL text
- 2026-11-12 · `cb553c4` — Young couples: loss page moves to deep dives, fixed chart scale, RTL select labels
- 2026-11-12 · `7a54dea` — Young couples: planned-expenses opening page, cushion folded in, kids page shortened
- 2026-11-12 · `720a228` — Buy vs rent: show the monthly mortgage payment at the top
- 2026-11-12 · `4b042a3` — Buy vs rent: extra equity input, neutral chart titles and labels
- 2026-11-12 · `a100e8f` — Buy vs rent: allow renting a different home; sidebar scrolls on its own
- 2026-11-12 · `9763e2d` — Young couples: loss page as a lead-in, buy vs rent opens with history
- 2026-11-12 · `58b07b7` — Buy vs rent: test against history with real stock returns too
- 2026-11-12 · `6f4feb2` — Young couples: link the 2016 Kamutit post on homes vs stocks
- 2026-11-11 · `0eed48d` — Young couples: stage B pages (2.8-2.12), menu sections, reading paths, questions
- 2026-11-11 · `d2bc12f` — Young couples: buy vs rent (2.6), prepay vs invest (2.7), help from parents (2.13)
- 2026-11-11 · `6232732` — Young couples and Trinity: house style, collapsible tables
- 2026-11-10 · `7bdef2c` — Navigation: next/previous links on every screen; intro links; new email
- 2026-11-09 · `99550fb` — Young couples: monthly makam yields for 1987 and 1991; official sources
- 2026-11-09 · `d9155aa` — Young couples: fixes from the section review
- 2026-11-09 · `5848eaf` — Young couples: polish stage A, data from 1986, pension tracks
- 2026-11-09 · `f74810b` — Young couples: where to hold the cash (2.4) and pension fees (2.5)
- 2026-11-09 · `f55a1bb` — Young couples: do stocks and homes fall together? (2.3)
- 2026-11-09 · `09fbc7c` — Young couples: down-payment stock share page (2.2) with dwelling-price data
- 2026-11-09 · `cad7cbc` — Young couples: family support and inheritance; raw data for the next tools
- 2026-11-09 · `1817225` — Young couples: intro page and down-payment affordability calculator
- 2026-11-08 · `832c7e8` — Trinity: plain-language pass for readers without background; bottom line callout, reading width, table labels and years
- 2026-11-08 · `3b00d58` — Trinity: name it, shekels vs dollars card on the same years, chart tabs and zoom, four controls in one row, tighter text
- 2026-11-07 · `ac868c3` — Trinity: shekel mode, honest labels, results by start year; correct note on the original study
- 2026-11-07 · `bb3d528` — Portfolio comparison: polish wording
- 2026-11-07 · `1c7e108` — Portfolio comparison: Ben Felix five-factor in the defaults; refined note on lazy portfolios and slumps
- 2026-11-07 · `f2cfdb7` — Portfolio scatter: readable point size on a common period; label every point when there are few
- 2026-11-07 · `e72ae8c` — Portfolio comparison: fix underwater years, align fees, compare on a common period
- 2026-11-07 · `12294cd` — Small-cap value: add the less-defined index as a drawback
- 2026-11-07 · `16d77f2` — Small-cap value: polish the essay and heatmap wording
- 2026-11-07 · `4fbeebd` — Small-cap value page: same structure as US vs world
- 2026-11-07 · `dd5eac6` — Tab cross-links on fees, self-trading cost and provident fund pages; callout leads at body size
- 2026-11-07 · `958c6e1` — US vs world: each tab points to the other two, with links that switch tabs
- 2026-11-07 · `c82a3dd` — US vs world: polished wording, "what you see / what we learn" per tab, a tentative take on the 60% rule
- 2026-11-07 · `aa71899` — US vs world: own topic before portfolio comparison; one chart with clear results
- 2026-11-07 · `0ebd974` — Risk page: polish wording; link to portfolio comparison instead of "the last tab"
- 2026-11-07 · `f39292e` — Risk page: balanced, horizon-first
- 2026-11-07 · `fdd92fa` — IRA: pension funds not covered here (not excluded); past tense for the author's transfer
- 2026-11-07 · `807b937` — IRA: clearer advantages for an S&amp;P 500 investor; smoother wording; drop source line
- 2026-11-07 · `883d381` — IRA page: from a list of caveats to a decision guide
- 2026-11-07 · `1dc13d0` — Provident fund: mark the end age as end of data; cap the years wording
- 2026-11-07 · `0d40b23` — Provident fund: spell out the annuity trade-off and the same-withdrawal assumption
- 2026-11-07 · `3ed85b6` — Provident fund page: pension comparison first, with a clear headline
- 2026-11-07 · `943937f` — Cost strip: present values as a realistic example
- 2026-11-07 · `b4f4b9d` — Cost strip shows each step's value from the current cost assumptions
- 2026-11-07 · `eae1000` — Self-trading cost page: cost flow, tabs, fund presets, equivalent annual cost
- 2026-11-07 · `a52fdff` — Rename "עמלות" to "עלות מסחר עצמאי"; link to it from the 0.2% claims
- 2026-11-07 · `f502b06` — Fees: one colour/line style per rate everywhere, clearer comparisons; IRA moves
- 2026-11-07 · `2ea78c8` — Assumptions link beside every chart; "משנה הרבה" as a callout
- 2026-11-07 · `da4aed8` — Fees and taxes: calculator-first layout with two tabs
- 2026-11-07 · `0abd357` — "למה לא?": smoother link from the reassurance to the tax explanation
- 2026-11-07 · `27f4a8b` — "למה לא?": reassure that the main job after starting is to do nothing
- 2026-11-07 · `d3e97dd` — "למה לא?": restore the author's opening, 1% vs 0.2% comparison, revised self-check
- 2026-11-07 · `8d4efcf` — "למה לא?" as its own chapter after the intro
- 2026-11-07 · `6f576d5` — Dark body text on every screen; links stay blue
- 2026-11-07 · `fab010f` — Intro: lede that says what is different, with three short points
- 2026-11-07 · `40542a5` — Intro: drop the route-choice paragraphs the start cards replace
- 2026-11-07 · `d4217a7` — Intro: actions before chart on narrow screens, readable chart, reading column
- 2026-11-07 · `05b6edb` — Intro landing block and six-topic menu
- 2026-11-07 · `839d0e8` — Add result metadata, common-period portfolio option and data notes

### 2026-10

- 2026-10-02 · `7866ad4` — Open the author's text on every screen; colored number tiles across screens
- 2026-10-02 · `6e37eeb` — Story-first layout on the tax-events screen; drop the example screen
- 2026-10-02 · `a16297e` — Update numbers in site texts to the corrected calculations and data
- 2026-10-02 · `b6d3224` — Pension chart: short series names for in-chart labels
- 2026-10-02 · `44adf30` — Add example layered screen: tax timing (answer, chart, basic controls, go deeper)
- 2026-10-02 · `0677ac8` — Translate chart titles, captions and controls to Hebrew
- 2026-10-02 · `b0c006f` — Tax scenarios month/year/5y/10y/end; pension chart shows cumulative annuity; rename Precious Metals to Gold Miners
- 2026-10-02 · `75fc30b` — Use the real ex-US series, upmyinterest SCV, and stop double-charging fund fees
- 2026-10-02 · `5325c83` — Apply sourced data corrections
- 2026-10-02 · `1f0b844` — Restore chart details lost in the migration; convert provident fund at 60
- 2026-10-02 · `e04c24e` — Add CSV download per chart and Hebrew API error messages
- 2026-10-02 · `9b02922` — Add phone menu, gzip responses and per-view page titles
- 2026-10-02 · `9e043e3` — Keep settings in the URL and refetch only what changed
- 2026-10-02 · `81fe388` — Replace hand-rolled chart renderers with a responsive chart core
- 2026-10-02 · `36acab6` — Fix calculation errors and align monthly FX/CPI by data era

### 2026-05

- 2026-05-23 · `e4f1319` — Add more passive portfolio picker options
- 2026-05-23 · `e09917f` — Remember scroll position per tab
- 2026-05-13 · `16806cd` — Add UI/UX review plan and implement collapsible story sections; enhance error handling for calculation inputs and improve navigation flow. Update styles for takeaway and story e…
- 2026-05-13 · `87e0ab3` — Update tracker script path in index.html to reflect new directory structure for usage tracking.
- 2026-05-11 · `5254e5c` — Enhance API argument parsing and calculations; add 'end' and 'year\_end' parameters to various functions for improved date handling. Update frontend to include usage tracking scr…
- 2026-05-11 · `22009cb` — Add gunicorn to requirements
- 2026-05-11 · `a6cac3c` — Add requirements file for project dependencies; include Flask, numpy, pandas, pyarrow, and pytest with specified version constraints.
- 2026-05-11 · `72ef6f7` — Enhance UI styling and structure; add skeleton loading animations for charts and tables, improve responsive design for various components, and update JavaScript to support new s…
- 2026-05-11 · `6b05127` — Enhance UI components for portfolio selection and chart display; add new styles for panel picker options, search functionality, and action buttons. Update chart SVG dimensions w…
- 2026-05-11 · `a56f21a` — Implement manual data refresh system for 2024/2025; add new JSON configuration for refresh values, update scripts for applying and validating data refresh, and enhance README wi…
- 2026-05-11 · `c620add` — Add API endpoint for sources and update app metadata; enhance static content with detailed data source information
- 2026-05-11 · `37652ee` — Update data sources and refresh metadata for 2024/2025; extend SP500 and US Small Cap Value datasets through 2026; adjust date ranges in calculations and UI components; enhance…
- 2026-05-11 · `b31d484` — Update source baseline to reflect S&amp;P 500 in Trinity calculations; enhance CSS for trinity controls and story elements; revise JavaScript content for clarity and structure; add…
- 2026-05-11 · `c52e0cf` — initial commit
- 2026-05-11 · `dce43ea` — first commit
