# Free financial data sources, with Python code

38 sources for macro, rates, currencies, stocks and company filings. Each has its limits, its traps, its licence and short Python code. Once a week we open every source and run the first piece of code for most of them; the last time was 2026-12-19: it ran without a fault for 28.

## The list

| Source | What it is | Covers | Key | Last check |
|---|---|---|---|---|
| [FRED](sources/fred.md) | The macro library: 840,000 series, one id each, with the longest histories on the free web. | United States, global | no | code ran |
| [BLS API](sources/bls.md) | CPI, jobs and wages straight from the agency that measures them — before FRED mirrors them. | United States | no | code ran |
| [BEA API](sources/bea.md) | GDP, PCE and personal income from the agency that compiles the national accounts. | United States | yes | needs your own key |
| [US Treasury data](sources/treasury.md) | The daily par yield curve as a CSV, and the debt, interest and auction tables behind it. | United States | no | code ran |
| [NY Fed Markets Data](sources/nyfed.md) | SOFR, EFFR and the repo rates, published by the desk that computes them. | United States | no | code ran |
| [SEC EDGAR APIs](sources/sec.md) | Fundamentals as filed, every filing's index, and insider trades — from the regulator, not a reseller. | United States | no | code ran |
| [Cboe index data](sources/cboe.md) | The VIX and its family, as daily CSVs from the exchange that computes them. | United States, global | no | code ran |
| [CFTC Commitments of Traders](sources/cftc.md) | Who is long and who is short every futures market, weekly, since 1986. | United States, global | no | had a problem |
| [EIA API](sources/eia.md) | Oil, gas and power prices, stocks and production — the energy side of every inflation story. | United States, global | yes | code ran |
| [ECB Data Portal](sources/ecb.md) | The FRED of Europe: euro-area rates, inflation, money and bank lending, SDMX under the hood. | euro area, European Union | no | code ran |
| [Eurostat API](sources/eurostat.md) | GDP, unemployment and prices for every EU member state, one dataset code each. | European Union, euro area | no | code ran |
| [Bank of England Database](sources/boe.md) | Bank Rate since 1694, gilt yields, sterling and UK money and credit — as CSV by series code. | United Kingdom | no | code ran |
| [BOJ Time-Series Data](sources/boj.md) | Japan's policy rate, JGB yields, yen and money — as table CSVs from the Bank of Japan. | Japan | no | code ran |
| [BOK ECOS](sources/bok.md) | Korea's base rate, won, CPI and household credit — the Bank of Korea's own statistics API. | Korea | yes | code ran |
| [China NBS data portal](sources/nbs.md) | China's GDP, CPI, PMI, retail and industrial data — the official portal, browser export only. | China | no | by hand only |
| [SingStat Table Builder API](sources/singstat.md) | Singapore's CPI, GDP, jobs and trade by table id — no key. | Singapore | no | code ran |
| [HKMA API](sources/hkma.md) | HIBOR, the base rate, the aggregate balance and the HKD peg's plumbing — a clean JSON API. | Hong Kong | no | code ran |
| [BNM OpenAPI](sources/bnm.md) | Malaysia's OPR, ringgit rates, KLIBOR and reserves — a documented JSON API with no key. | Malaysia | no | code ran |
| [RBI DBIE](sources/rbi.md) | India's repo rate, rupee, inflation and banking statistics — the RBI's database, browser export. | India | no | by hand only |
| [RBA statistical tables](sources/rba.md) | Australia's cash rate, yields and exchange rates as stable CSV tables. | Australia | no | code ran |
| [Nikkei Indexes](sources/nikkei.md) | The Nikkei 225's daily closes from the index publisher, as a CSV. | Japan | no | code ran |
| [OpenDART](sources/opendart.md) | Korean company filings and financial statements — the EDGAR of Korea, with a free key. | Korea | yes | needs your own key |
| [BIS Data Portal](sources/bis.md) | Policy rates for 38 economies, credit, property prices and effective exchange rates on one SDMX API. | global | no | code ran |
| [IMF Data](sources/imf.md) | Cross-country macro from the IMF's datasets (IFS, WEO, BOP, GFS) on a new SDMX API. | global | no | code ran |
| [World Bank Indicators API](sources/worldbank.md) | Annual macro for every country with one indicator code — the quickest cross-country table on the web. | global | no | had a problem |
| [OECD Data Explorer](sources/oecd.md) | Leading indicators, CPI, unemployment and rates for the OECD's members and partners, harmonised. | global | no | code ran |
| [Stooq](sources/stooq.md) | For scripted prices use a source with published terms: Twelve Data, EODHD or Tiingo. Stooq's decades of daily closes now come by hand, after a 4-character code on its page. | global | yes | had a problem |
| [Twelve Data](sources/twelvedata.md) | Stocks, FX and crypto bars from one tidy API — the cleanest schema among the free tiers. | global | yes | code ran |
| [Alpha Vantage](sources/alphavantage.md) | The best-known free stock API — daily bars, FX, some fundamentals — with a small daily quota. | global | yes | code ran |
| [EODHD](sources/eodhd.md) | End-of-day prices for 150,000 tickers on 60 exchanges, plus fundamentals — a free tier for testing. | global | yes | code ran |
| [Polygon.io](sources/polygon.md) | now called Massive: US stocks, options, FX and crypto from one API; the free plan is end-of-day only. | United States | yes | needs your own key |
| [yfinance](sources/yfinance.md) | The notebook favourite: one line for a ticker's history or option chain — unofficial, throttled, and not for jobs. | global | no | site answers |
| [CoinGecko API](sources/coingecko.md) | Crypto prices, market caps and volumes for 15,000 coins — the free tier needs no key for basic calls. | global | no | code ran |
| [Binance public API](sources/binance.md) | Candles down to one minute for every spot pair on the largest exchange — no key for market data. | global | no | code ran |
| [Kenneth French Data Library](sources/french.md) | The Fama–French factors and portfolios since 1926 — the academic benchmark for 'did this strategy beat the market'. | United States, global | no | code ran |
| [Shiller long-run data](sources/shiller.md) | Stock prices, dividends, earnings, CPI and long rates since 1871 — the CAPE's home. | United States | no | site answers |
| [Frankfurter](sources/frankfurter.md) | ECB reference rates as a clean JSON API — thirty currencies, history to 1999, no key. | global, euro area | no | code ran |
| [Bank of Canada Valet API](sources/boc.md) | Canada's policy rate, CAD exchange rates and yields as a simple JSON/CSV API. | Canada | no | code ran |

**Last check:** *code ran*: we ran the first piece of code and it brought data. *Site answers*: the address works, the code was not run. *Needs your own key*: we did not run it. *By hand only*: the site gives its data to a browser, not to a program. *Had a problem*: the page or the code failed that day.

## Use it

- One page for each source: [`sources/`](sources)
- 114 short Python files: [`recipes/`](recipes). The top of each file says whether our weekly check runs it.
- The list as a table for your own program: [`data/sources.csv`](data/sources.csv) or [`data/sources.json`](data/sources.json)

## What changed

- **2026-12-13, [Polygon.io](sources/polygon.md):** Polygon.io has been called Massive since 30 October 2025; the page here still used the old name. Two facts are corrected as well: the free plan includes minute bars and end-of-day option bars (the page here said both were paid), and no individual plan, free or paid, allows commercial use or redistribution (the page here said a paid plan did). Recipes now call api.massive.com; api.polygon.io still answers.
- **2026-11-29, [Stooq](sources/stooq.md):** The CSV download is now gated. A script gets a browser-check page; a browser on Stooq's own site gets 'Access denied' until it types a 4-character code, and scripts need a free key issued on the historical-data page (first reported by pandas-datareader users, April 2026). The page here said 'no key' and that a browser still gets the file; both are corrected, and the recipes now say they need the key.
- **2026-09-08, [IMF Data](sources/imf.md):** The legacy dataservices.imf.org host no longer resolves; the new api.imf.org SDMX 2.1 endpoint answers. Old code that used CompactData stops working — the page here now points at the new API and the browser export.
- **2026-09-08, [yfinance](sources/yfinance.md):** Yahoo's chart endpoint answered 429 Too Many Requests to a generic scripted user-agent from our program and 200 to a declared one. The throttle is real; the page here stays a notebook tool, not a job.
- **2026-09-08, [Stooq](sources/stooq.md):** The CSV download returns an HTML page (the daily hit limit) to automated pulls from our program; a browser still gets the CSV. Recipes now assert the 'Date' column before trusting the frame.
- **2026-09-08, [FRED](sources/fred.md):** fredgraph.csv timed out for a script pretending to be Chrome, and answered a program that gives its name and a plain python client in seconds. Nothing is walled — identify yourself. The weekly check uses the API host when a key is present and the CSV otherwise.
- **2026-09-08, [China NBS data portal](sources/nbs.md):** data.stats.gov.cn 403s declared bots and scripts alike. The page here is browser-export only, with FRED's mirror for scripted pulls of the headline series.
- **2026-09-08, [RBA statistical tables](sources/rba.md):** RBA table CSVs answer a declared User-Agent but refuse a generic scripted one (403). Recipes send a name and contact address.
- **2026-09-08, [SingStat Table Builder API](sources/singstat.md):** Replaces the Monetary Authority of Singapore's old datastore endpoints, which now 404; MAS moved to an API portal that needs a registration key. SingStat's Table Builder API needs none.
- **2026-09-08, [World Bank Indicators API](sources/worldbank.md):** Multi-country requests (country/KR;JP/…) answer 502 while single-country calls work. Recipe 1 now loops countries; the page here carries the trap.
- **2026-09-08, [Bank of England Database](sources/boe.md):** The CSV endpoint is /boeapps/iadb/fromshowcolumns.asp; the /database/ path returns the HTML page. The page and the code are corrected.
- **2026-09-08, [Nikkei Indexes](sources/nikkei.md):** Cloudflare refuses generic script user-agents (error 1010) on indexes.nikkei.co.jp and sdmx.oecd.org; a user-agent that names you is accepted. Recipes updated.

## Say what is wrong or missing

Open an issue with the name of the source, what you ran and what came back.

## Reuse

- **Code** (everything in `recipes/` and the code inside the pages): [MIT licence](LICENSE). Use it anywhere, also at work.
- **Our text and tables** (`README.md`, `sources/`, `data/`): [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Reuse and change them, and name Financial Literature with a link to <https://financialliterature.com/data/>.
- **The data behind each source** belongs to its publisher and has its own terms. Each page in `sources/` says what we read there.

## Where this comes from

The files are made from the data catalog of [Financial Literature](https://financialliterature.com/data/), where you can also compare sources side by side. The data itself belongs to its publishers; each page names the licence. Nothing here is investment advice.
