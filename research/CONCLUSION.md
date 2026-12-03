# Robin Bot — Research Conclusion and Decision (2026-09-26)

**Decision:** Brett approved at 12:47 AM CT to switch to the research-backed plan.

## Conclusions
1. **Crypto short-term trading is paused.** Robinhood Market Maker Routing spread is about 1.9% round trip, measured on 15 pairs 2026-09-26 12:15–12:17 AM CT. BTC's typical daily move is about 3%, so the cost eats most of a short move. Exchange Routing is also about 1.9% for immediate fills, about 1.0% only if both sides rest as limit orders, and stops always pay 0.95%. Not viable at this size.
2. **Main stock setup is the RSI(2) pullback on liquid ETFs.** Rule: close above the 200-day SMA and RSI(2) < 10. Enter near the close; exit on the first close above the 5-day SMA or after 10 days. Wide stop, 8–10%.
   - Backtest, 18 ETFs, 5 bps/side: 2005–2014, 1372 trades, 70.8% win, +0.30%/trade. 2015–2026, 1661 trades, 69.0% win, +0.33%/trade.
   - At 15 bps/side the result drops to +0.13%/trade. On 7 ETFs under $100 at 15 bps it's -0.05%, so fractional shares matter.
   - Losing years: 2018 and 2022. Worst trade: -27%.
3. **The breakout setup was dropped.** It swung between periods (-0.26%/trade in 2005–2014, +0.44% not significant in 2015–2026).
4. **The fixed 2:1 reward-to-risk gate is replaced** by "positive backtested expectancy after costs in both periods."
5. **Timing:** enter near the close, never in the first 30 minutes after the open, and hold overnight. Lou–Polk–Skouras (JFE 2019) find these profits come mostly overnight.
6. **Expected edge is small**, about $0.10–$0.33 per $100 trade. The purpose of the starter phase is to validate the method, not to make meaningful money.

## Open items to verify (Monday 2026-09-28)
- Do fractional-share limit orders pass Robinhood preview? The tool text says no; a GitHub repo reports yes.
- Does the PDT limit still apply? Robinhood reportedly removed it 2026-06-04 after the FINRA 4210 change.

## Avoid
- Intraday day trading as the core activity (Barber, Lee, Liu, Odean; Chague et al.).
- Chasing Robinhood top-movers (Barber et al., JF 2022: about -4.7% over 20 days).
- Large-cap post-earnings drift (gone since about 2006).
- Turn-of-month as a setup.
- Unvalidated GitHub bots.

## Rails (unchanged)
Agentic account only. $100 max per trade. $50 daily loss stop. No options. Through 2026-10-09, then review.

## Caveats
- Backtest fills are idealized (exact close/open prices).
- Overlapping trades overstate significance.
- No position cap in the test.
- The large-cap list has survivorship bias.
- Data comes from Yahoo daily bars through 2026-09-25.

## Files in this package
- research/2026-09-26-edge-research.md — full research write-up with sources.
- research/backtests/ — backtest code and raw output. Rerun with Python + yfinance.
- scans/2026-09-26-weekend-scan.md — crypto spread scan and the original (dropped) breakout watchlist.
- PLAYBOOK.md — rails and active strategy.
- TRADE_LOG.md — trades so far (one $1 BTC test).
