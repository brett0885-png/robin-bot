# Edge research: what raises positive-EV odds for the $1K Robinhood Agentic setup
Date: Sat 2026-09-26, ~12:41–12:46 AM CT. Research only: no orders placed, previewed, or canceled.
Routing (multi-ai-free-first SKILL): stakes = medium-high (money). Primary = web search then primary sources (Robinhood support pages and fee PDF, SSRN/journal pages). GitHub via cursor-github MCP. Numbers come from my own backtest on this box. I didn't use outside chatbots; every claim below links to a primary or near-primary source.

---
## DecisionPack (short version)

### Top changes, ranked by expected impact
1. **Stop the hourly crypto scalping. Crypto only on multi-day trends, or pause it.** Round-trip cost is about 1.9% on Market Maker Routing. Exchange Routing at our volume tier costs about the same or more for takers (0.95%/side), and about 1.0% round trip only if BOTH legs fill as resting maker limits. Stops always pay taker. With BTC daily ATR around 3%, a 1.9% hurdle eats most of a 1-day move. Expected impact: largest, because it removes a near-certain negative-EV activity.
2. **Put a validation gate on every rule: backtest it on this box first, then track live expectancy.** No setup goes live unless a fixed-rule backtest shows positive average net return per trade in BOTH 2005–2014 and 2015–now at realistic costs. The harness exists: `research/backtests/*.py`, runs in about 15 s. The current breakout rule failed this gate in my simple version (below).
3. **Add RSI(2)-pullback-in-uptrend on the most liquid ETFs as the primary stock setup. Replace the fixed "R:R ≥ 2:1" gate with a "backtested expectancy > 0 after costs" gate.** RSI(2) wins about 65–70% of trades with average win smaller than average loss, so a 2:1 R:R filter would reject a setup that is positive-EV on history. Evidence: small, positive, survived after publication (2008) in my test, but it is thin and very cost-sensitive (see backtest).
4. **Execution hygiene. This is where most of the small edge lives or dies.**
   - Enter near the close (the 2:22 PM CT check fits), not in the first 15–30 min after the open.
   - Trade only the tightest-spread names (SPY/QQQ/IWM/XLF-class ETFs, mega-caps).
   - Always hold overnight, never intraday round-trips.
   - My backtest: going from 5 to 15 bps/side cost cut the RSI(2) edge by about two-thirds (0.33% → 0.13% per trade, broad ETFs 2015+).
   - Research: Robinhood's measured round-trip execution cost averaged about 31 bps in a controlled study (Schwarz et al. 2025, JF). Much lower in penny-wide ETFs.
5. **Re-check two stale mechanics in the playbook (they change the universe and the risk math):**
   - (a) **PDT is gone.** Robinhood removed PDT restrictions on 2026-06-04 (FINRA Rule 4210 intraday-margin change). The "3 day trades / 5 days" rail is probably obsolete. Verify on the Agentic account: a `review_equity_order` alert, or ask Robinhood. The limited-margin agentic account may have its own rules, and the $2,000 margin-minimum equity note may matter. Keep day trades rare anyway, since the evidence says intraday trading is where retail loses.
   - (b) **Fractional limit orders.** The MCP tool text says fractional only with market orders. But the public repo `Oft3r/agentic-trading-desk` reports a fractional LIMIT order (DIA 0.4 sh) passed `review_equity_order` with no checks. If true, the $100 cap can trade SPY/QQQ/sector ETFs over $100 by limit. That matters: RSI(2) on only the sub-$100 ETFs was weaker and not significant after 2015. Worth one preview test in regular hours (your call; I didn't run it).

### What to avoid (evidence-backed)
- Intraday day trading as the core activity. More than 80% of Taiwan day traders lost money in a typical 6-month period, and under 1% were predictably profitable net of fees. In Brazil, 97% of those who persisted 300+ days lost money.
- Chasing "top movers" or attention stocks. Heavy Robinhood-user herding predicted about −4.7% over the next 20 days (Barber, Huang, Odean, Schwarz 2022).
- Trading post-earnings drift in large caps. It has been essentially gone for large stocks since about 2006 (Martineau, Critical Finance Review 2022). Keep "skip earnings."
- Short-horizon crypto at a 1.9% round-trip cost. Also avoid alt stacking; it is one BTC-beta bet.
- Tight % stops on mean-reversion trades. In my test a 5% hard stop lowered RSI(2) expectancy; a 10% stop cost less. If a GTC stop is required, make it wide (catastrophe stop, e.g. about 2–3× ATR or 8–10%) and exit on the rule (close > 5-day SMA or 10-day time stop).
- Treating GitHub "AI trading agents" as evidence. None of the Robinhood-MCP repos publish a validated backtest; one explicitly says "No Backtest."
- Optimizing parameters on the same data you judge with (curve fitting). Fix rules first, then test.

### Pay trigger? No. Everything here is free (yfinance + pandas on the box).

---
## 1. Robinhood crypto: Exchange Routing vs Market Maker Routing (official pages)
Sources: [Crypto fee tiers](https://robinhood.com/us/en/support/articles/crypto-fee-tiers/), [Crypto order routing](https://robinhood.com/us/en/support/articles/crypto-order-routing/), [RHC Fee Schedule PDF](https://cdn.robinhood.com/assets/robinhood/legal/rhc-fee-schedule.pdf) (PDF dated 2026-06-22).

| 30-day exchange-routed volume | Taker | Maker |
|---|---|---|
| $0–$10K | 0.95% | 0.50% |
| $10K–$50K | 0.75% | 0.35% |
| $50K–$250K | 0.25% | 0.125% |
| $250K–$500K | 0.15% | 0.075% |
| $500K–$1M | 0.125% | 0.06% |
| $1M–$5M | 0.10% | 0.04% |
| $5M–$10M | 0.04% | 0.02% |
| $10M–$25M / $25M+ | 0.03% | 0.01% / 0.00% |

- Market Maker Routing: no fee, but Robinhood gets a 0.95% rebate from market makers (routing page table). That matches the ~1.9% bid/ask we measured (~0.95% each side of mid).
- Exchange Routing goes to EDX Markets / Bitstamp USA; fee per side as above.
- Market and stop orders are always taker. Limits are maker only if they rest and aren't matched immediately.
- Maker/taker is "rolling out gradually and may not be available to all customers yet." API v2 orders are charged taker until rollout completes.
- The toggle is in the app: Account → Settings → Crypto → Fee tiers. The agent MCP has no routing parameter. The `preview_crypto_order` schema mentions "fee-priced accounts," so the account-level setting probably applies to agent orders. Verify with a preview after toggling (the `routing` field should change).
- Robinhood itself says all-in costs "may be higher or lower" with exchange routing, and neither setting guarantees better execution.

**Math for us ($100 trades, $0–$10K tier):**
- Taker both ways: 0.95% + 0.95% = 1.90%, plus the exchange's own spread. No better than market maker.
- Maker entry + taker exit (e.g. a stop): 1.45% plus spread.
- Maker both ways: 1.00% plus spread.
- To reach the $10K tier needs about 100 × $100 trades per 30 days. Even that tier is 0.75% taker (1.5% round trip).
- **Verdict:** Exchange Routing does not make short-term crypto viable at this size. At best it roughly halves cost, only when both legs are patient resting limits, and a protective stop is a taker. Crypto only makes sense for multi-day/week trend moves that are several times larger than a 1–2% hurdle. A daily-close BTC trend filter (e.g. above the 50/100-day average) with wide stops is the one crypto style with decent evidence (time-series momentum, below). Not hourly scans.

## 2. Evidence on short-horizon strategies (what survives costs)
| Effect | Evidence | Status for us |
|---|---|---|
| Retail day trading | [Barber, Lee, Liu, Odean, Taiwan](https://faculty.haas.berkeley.edu/odean/papers/Day%20Traders/Day%20Trade%20040330.pdf): >80% lose in a typical 6 months; heavy day traders' gross profits don't cover costs. [Barber et al. 2014, JFM](https://doi.org/10.1016/j.finmar.2013.05.006): <1% predictably profitable net of fees. [Chague, De-Losso, Giovannetti](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101): 97% of Brazilian day traders who persisted 300+ days lost money; no evidence of learning. | Strong evidence against. Keep swing (overnight) holds. |
| Robinhood attention trading | [Barber, Huang, Odean, Schwarz 2022 JF](https://onlinelibrary.wiley.com/doi/10.1111/jofi.13183): intense RH-user buying → about −4.7% over 20 days. | Avoid top-movers / hype names. |
| Retail execution cost | [Schwarz, Barber, Huang, Jorion, Odean 2025 JF](https://onlinelibrary.wiley.com/doi/full/10.1111/jofi.13467): Robinhood avg round-trip execution cost about 31 bps in their controlled trades (TD about 7 bps). | Cost is a first-order issue at small edges. Use the most liquid names; model 5–15 bps/side. |
| Time-series momentum | [Moskowitz, Ooi, Pedersen 2012 JFE](https://doi.org/10.1016/j.jfineco.2011.11.003): own past 12-mo return predicts next month across 58 futures markets. | Real, but a monthly-horizon effect. Use as a trend FILTER (e.g. above the 200-day), not a 1–5 day signal. |
| Short-term reversal | [de Groot, Huij, Zhou 2012 JBF](https://ideas.repec.org/a/eee/jbfina/v36y2012i2p371-382.html): weekly reversal survives costs only in the largest stocks with low-turnover rules (about 40–70 bps/week gross of their cost model). | Supports mean-reversion entries (RSI(2)-type) in large, liquid names only. |
| Overnight vs intraday | [Lou, Polk, Skouras 2019 JFE](https://personal.lse.ac.uk/polk/research/TugOfWar.pdf): momentum and reversal profits accrue essentially all OVERNIGHT. My SPY 2015–2026 check: overnight growth ×2.23 vs intraday ×1.67. | Buy near the close and hold overnight; don't day-trade them. |
| Intraday timing | [Gao, Han, Li, Zhou 2018 JFE](https://www.sciencedirect.com/science/article/abs/pii/S0304405X18301351): SPY first half-hour predicts last half-hour (small R² 1.6%). Spreads are widest in the first minutes. | Avoid entering at 9:30–10:00 ET. The 2:22 PM CT check is a good entry time for close-based rules. |
| Post-earnings drift | [Martineau, "Rest in Peace PEAD"](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3111607): gone for large stocks since about 2006, recently for microcaps too. | Don't build on it. Keep "skip earnings." |
| Turn of month | [McConnell & Xu 2008 FAJ](https://doi.org/10.2469/faj.v64.n2.11): 1926–2005, last day + first 3 days carried the market's return. My SPY 2015–2026 check: 0.063%/day TOM vs 0.048% other days, much weaker now. | Weak. At most a tie-breaker, not a setup. |
| RSI(2) / Connors pullbacks | Published 2008 (Connors & Alvarez). Independent re-tests are mixed: decay after publication, still modestly positive in some ([Quantitativo](https://www.quantitativo.com/p/the-holy-grail-still-works), [Connors Research](https://connorsresearch.com/connors-research-traders-journal-volume-1-does-mean-reversion-still-work/)). No peer-reviewed paper found for RSI(2) itself; the academic cousin is short-term reversal (above). | Best-supported swing setup for this account, with honest caveats (my backtest below). |

## 3. My backtests (run on this box, 2026-09-26; code + raw output in `research/backtests/`)
Data: Yahoo daily bars via yfinance 1.7.0, adjusted, through 2026-09-25. Rules were fixed before testing, with no parameter tuning. Returns are per trade on fixed $100 notional. Commission $0; slippage applied on both sides.

### A. RSI(2) pullback in uptrend (`rsi2_backtest.py`)
Buy when Close > SMA200 and RSI(2) < 10. Exit at the first close > SMA5, or after 10 trading days. Entry at the signal close (proxy for the 2:22 PM CT check) or the next open (proxy for 9:45 AM). Every exit is at least one overnight later: no day trades.

18 liquid ETFs (SPY QQQ IWM DIA XLF XLE XLK XLV XLI XLP XLU XLY XLB EFA EEM SMH XBI KRE):
| Period | Entry | Slip/side | Trades | Win % | Avg/trade | PF | Worst | t |
|---|---|---|---|---|---|---|---|---|
| 2005–2014 | close | 5 bps | 1372 | 70.8 | +0.30% | 1.53 | −20.2% | 5.0 |
| **2015–2026** | close | 5 bps | 1661 | 69.0 | **+0.33%** | 1.58 | −27.1% | 6.5 |
| 2015–2026 | close | 15 bps | 1661 | 64.1 | +0.13% | 1.21 | −27.3% | 2.6 |
| 2015–2026 | next open | 5 bps | 1661 | 66.9 | +0.26% | 1.45 | −23.4% | 5.1 |
| 2015–2026 | next open | 15 bps | 1661 | 60.4 | +0.06% | 1.09 | −23.6% | 1.2 |
| 2015–2026 | close + 5% stop | 5 bps | 1679 | 68.8 | +0.20% | 1.27 | −12.1% | 3.5 |
| 2015–2026 | close + 10% stop | 5 bps | 1661 | 69.0 | +0.25% | 1.39 | −12.1% | 4.5 |
- Baseline: any day above SMA200, 4-day hold, no costs = +0.18% avg (56% win). So the RSI(2) excess is roughly +0.1–0.15% per trade at low cost.
- Year by year, 2015+ (close, 5 bps): 2018 −0.74%, 2022 −0.32%, 2023 −0.02%; other years positive. Losing years happen.
- **Only the 7 ETFs under $100 today (whole shares under the $100 cap: XLU XLB XLF XLE EEM KRE XLP):** 2005–14 +0.32%/trade (t 3.2). **2015–26 +0.15% (t 1.5, not significant)** at 5 bps, and **−0.05% at 15 bps**. The whole-share limit pushes us into the weaker part of the universe. That's why the fractional-limit question matters.
- 40 current large caps (survivorship-biased, so flattering): 2015–26 +0.24%/trade at 10 bps (close entry). With an 8% stop, +0.09%.
- **In dollars:** +$0.10 to +$0.33 per $100 trade before bad fills. Even 100 trades/yr ≈ $10–$33/yr. The edge is statistically detectable over thousands of trades, but at this size it's about proving the process, not income.

### B. Current-playbook-style breakout comparator (`breakout_backtest.py`)
Close > SMA50, close above the prior 20-day high, prior 10-day range ≤ 2×ATR14 (tight base). Entry next open, stop at the base low, target 2R, 5-day max hold. Stop assumed first if both hit the same day.
| Universe | Period | Trades | Win % | Avg/trade | PF | t |
|---|---|---|---|---|---|---|
| ETFs (5 bps) | 2005–14 | 116 | 51.7 | −0.26% | 0.76 | −1.1 |
| ETFs (5 bps) | 2015–26 | 112 | 60.7 | +0.44% | 1.56 | 1.9 |
| Large caps, biased (10 bps) | 2005–14 | 279 | 50.5 | −0.07% | 0.95 | −0.3 |
| Large caps, biased (10 bps) | 2015–26 | 255 | 51.8 | +0.09% | 1.07 | 0.4 |
- Not consistent across periods and not significant. This one simple version is not evidence that the discretionary breakout setup has an edge. It isn't proof it lacks one either: discretionary level choice differs. But it hasn't earned "primary setup" status.

### Caveats (read before using any number above)
- Daily bars: fills at the exact close/open are idealized. Real fills at 2:22 PM CT differ from the 3:00 PM CT close.
- Stops are checked on daily lows. Gaps are filled at the open.
- Trades overlap across symbols (the t-stat is overstated); there's no portfolio/position cap. A $1K account can't take every signal.
- The large-cap list is today's survivors (biased up). The ETF universe is less biased but chosen with hindsight about what is liquid today.
- Yahoo data can have errors. Dividends are included via adjusted prices.
- The 2015+ window is out-of-sample relative to the 2008 publication of RSI(2), which is the main reason to trust it at all.

## 4. GitHub repos (stars / last push as of 2026-09-26, via cursor-github search)
**Backtesting frameworks / data (useful):**
| Repo | Stars | Last push | Use |
|---|---|---|---|
| [freqtrade/freqtrade](https://github.com/freqtrade/freqtrade) | 54.8k | 2026-09-24 | Crypto bot + backtester (+hyperopt: overfitting risk). Not wired to Robinhood; good for testing crypto rules on exchange data. |
| [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader) | 29.4k | 2026-09-26 | Pro-grade event-driven engine; overkill here. |
| [ranaroussi/yfinance](https://github.com/ranaroussi/yfinance) | 25.4k | 2026-09-25 | Free daily data. Used here; works from the box. |
| [mementum/backtrader](https://github.com/mementum/backtrader) | 23.3k | 2024-08-19 | Classic event-driven; unmaintained since 2024. |
| [QuantConnect/Lean](https://github.com/QuantConnect/Lean) | 21.8k | 2026-09-25 | Robust engine, survivorship-free data in their cloud; heavier setup. |
| [polakowo/vectorbt](https://github.com/polakowo/vectorbt) | 9.2k | 2026-09-25 | Fast vectorized parameter sweeps; good next step if we test many rules. |
| [kernc/backtesting.py](https://github.com/kernc/backtesting.py) | 9.0k | 2026-08-05 | Simple single-symbol backtests. |
| [pst-group/pysystemtrade](https://github.com/pst-group/pysystemtrade) | 3.5k | 2026-09-21 | Rob Carver's trend-following framework (futures); good reference for position sizing and costs. |
| zipline-reloaded (stefan-jansen) | not surfaced in search | n/a | Maintained fork of zipline; needs a data bundle. Not needed for us. |

**Curated strategy lists:**
- [wilsonfreitas/awesome-quant](https://github.com/wilsonfreitas/awesome-quant) (29.8k)
- [paperswithbacktest/awesome-systematic-trading](https://github.com/paperswithbacktest/awesome-systematic-trading) (14.5k)
- [je-suis-tm/quant-trading](https://github.com/je-suis-tm/quant-trading) (10.8k, educational strategy implementations, no cost-aware validation)
- [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies) (5.5k; community strategies. Their README results are mostly in-sample; treat as hype until re-tested).

**Robinhood Agentic MCP bots (useful for engineering patterns, not proof of edge):**
- [Oft3r/agentic-trading-desk](https://github.com/Oft3r/agentic-trading-desk) (300★, 2026-09-03): deterministic scoring scripts + hard "mandate" limits. README says explicitly "**No Backtest**." Useful finding: reports that a fractional limit order passed `review_equity_order`. It uses market orders and "never stop orders," which is a different risk style from ours.
- [YizhiSong/FriesTrader](https://github.com/YizhiSong/FriesTrader) (178★, 2026-09-11): fully automated; risk rules in JSON, vol-scaled stops, daily/weekly loss limits, wash-sale guard. Says its news-reasoning step can't be honestly backtested.
- [hpagni/rsi2bot](https://github.com/hpagni/rsi2bot) (0★, 2026-07): RSI(2) + 200-day filter on the official Robinhood MCP; paper-by-default, 2×ATR stop, 7-day time stop, marketable limits only, kill switch, backtest command. Low stars, so unvetted; it's the closest match to recommendation #3.
- [OpenTradeOSS/OpenTrade](https://github.com/OpenTradeOSS/OpenTrade) (220★): agent harness with order approvals.
- Robinhood *Chain* repos (merrymen, ai-robinhood-chain, etc.) are for on-chain tokens, not our account. Ignore.

**Strategy-specific repos:** RSI(2)/Connors, VCP/Minervini (e.g. [shiyu2011/cookstock](https://github.com/shiyu2011/cookstock), 99★), and PEAD searches turned up only small, mostly unvalidated screeners. No well-starred repo publishes a credible out-of-sample, cost-aware result. The credible evidence is in the papers above, not on GitHub.

## 5. Practical: validating rules on this box
- Setup done: venv `/workspace/bt` (pandas, numpy, yfinance). Run `/workspace/bt/bin/python /home/box/moc-roofing/ops/robinhood/research/backtests/rsi2_backtest.py` (about 15 s).
- Proposed gate for any new rule:
  - (1) Write the rules down before testing.
  - (2) Test 2005–2014 and 2015–now separately at 5 and 15 bps/side.
  - (3) Require avg net > 0 in both periods at 5 bps, and ≥ 0 at 15 bps.
  - (4) Then paper-log live signals ~20 trades before sizing up.
  - (5) Live: keep the running expectancy in TRADE_LOG.md. Compare live avg/trade to the backtest; if live is below backtest minus 2 standard errors after 20–30 trades, stop.
- Next upgrade if wanted: vectorbt for sweeps (with walk-forward only), and a proper position cap (max open positions / open risk) to simulate the $1K account.

## Claim pack (typed, per SKILL)
- Robinhood PDT restrictions removed 2026-06-04 | high | https://robinhood.com/us/en/support/articles/day-trading/ + SEC order 34-105226. Agentic-account application: verify.
- Exchange Routing $0–10K tier = 0.95% taker / 0.50% maker | high | fee schedule PDF + fee-tiers page.
- MM routing embeds ~0.95% rebate per side | high | crypto-order-routing page table; matches the measured 1.9% spread.
- Fractional limit orders may work via MCP | low-med | one repo README; conflicts with the MCP tool text. Test with a preview.
- RSI(2)/SMA200 on liquid ETFs had +0.26–0.33% net/trade 2015–2026 at 5 bps; +0.06–0.13% at 15 bps | high (for this code/data) | research/backtests/rsi2_results.txt
- Simple breakout rule not robust | med | research/backtests/breakout_results.txt
- Retail day traders overwhelmingly lose | high | Barber et al.; Chague et al.
- PEAD gone in large caps | high | Martineau 2022.
