# Robin Bot — Robinhood day trading (v1)

**Owner bot:** Robin Bot (id 4535818)  
**Broker:** Robinhood only  
**Status 2026-09-25:** Robinhood Trading MCP connected (`user-robinhood-trading`, authorized 2026-09-25 11:52 PM CT). Rails locked by Brett (below). **Mode = Draft** (every trade previewed, then Brett OKs through Chief).

## True requirements
1. Day-trade equities/ETFs (options later only if Brett unlocks) through **Robinhood**.
2. Use a researched playbook from proven day-trading practice — not vibes, not “AI says buy.”
3. Hard risk rails (Brett locks): max $ per trade, max day loss, max open positions, PDT awareness.
4. Quick summaries to Brett / Chief — escalate only for approve, fills that matter, daily stop, or login blocks.
5. Quiet unless escalate.

## Deleted for v1
- Guaranteed profits / “copy the best traders” marketing claims
- Live trading before rails + Robinhood login work
- Averaging down past stop
- Overnight holds unless Brett says swing OK
- Crypto / meme-chase without setup checklist

## Setup checklist (gate → trade)
1. Liquid + volume (avoid illiquid junk)
2. Clear catalyst or level (VWAP / opening range / prior day high-low — pick one system and stick)
3. Defined **entry**, **stop**, **target** before order
4. Risk per trade ≤ Brett’s max $ loss on the stop
5. Daily loss stop hit → **flat and done** for the day

## Modes
| Mode | Behavior |
| --- | --- |
| **Draft** (default) | Scan → write trade card → Brett/Chief approve → then place |
| **Live** (Brett unlock) | Place within rails; still alert on daily stop / login fail |

## Access note (CORRECTED 2026-09-20 — checked robinhood.com/us)
**Official US path exists.** Do not say “no API.”

1. **Robinhood Trading MCP (Agentic Trading)** — equities day trading for AI agents  
   URL: `https://agent.robinhood.com/mcp/trading`  
   Docs: https://robinhood.com/us/en/support/articles/agentic-trading-overview/  
   News: https://robinhood.com/us/en/newsroom/robinhood-is-now-open-to-agents/  
   - Dedicated **Agentic account** (separate funding from main portfolio)  
   - Beta: **equities** first; options/crypto via agent expanding  
   - Connect on desktop; OAuth — agent never holds password  
   - Tools include review_equity_order → place_equity_order, portfolio, quotes, cancel

2. **Crypto Trading API** (US only) — separate: https://docs.robinhood.com/crypto/trading/  
   Not the primary path for stock day trading.

Grok Bot catalog had no “Robinhood” plugin name — that was a catalog miss, not “Robinhood has no US agent API.” Add MCP via AddMcpServer after Brett confirms, then authenticate + open Agentic account on desktop.

## Locked rails (Brett, 2026-09-25; revised same night via Chief)
**Starter phase through 2026-10-09:** $100 max per trade, $50 daily loss stop. Review on 2026-10-09 using `TRADE_LOG.md`, then decide whether to raise to $250 per trade and a $100 daily stop.
Verified on the account via the connector 2026-09-25 11:53 PM CT.

| Rail | Value |
| --- | --- |
| Tradable account | Agentic, `[AGENTIC ACCOUNT NUMBER]` (limited margin, options level 2). Only account agents can trade. |
| Read-only account | Main `[MAIN ACCOUNT NUMBER]`. Never trade it (connector blocks it anyway). |
| Starting capital | $1,000 cash / $1,000 buying power |
| Max per trade | **$100** position size (starter phase through 2026-10-09) |
| Daily loss stop | **$50 realized loss** in a day, **combined across stocks and crypto**, then flat and done until the next day (starter phase through 2026-10-09). Crypto day resets at midnight CT. |
| Approval | Every trade: preview (`review_equity_order` or `preview_crypto_order`), then trade card to Chief for Brett's OK, then place (`place_equity_order` or `place_crypto_order`). No exceptions unless Brett changes this. |
| PDT | Stocks only (crypto has no PDT limit). Account is margin-type and under $25K, so max **3 stock day trades per rolling 5 business days**. Track the count; the 4th would flag the account. Keep the account under $25K. |
| Instruments | Equities/ETFs and crypto (crypto approved by Brett 2026-09-26 via Chief). Options stay off. |
| Crypto account | Linked crypto account `rhc [CRYPTO ACCOUNT NUMBER]` under the Agentic account. Crypto tools take `rhs_account_number` `[AGENTIC ACCOUNT NUMBER]`. Verified reachable 2026-09-26 12:15 AM CT (no positions). |
| Crypto hours | Crypto trades 24/7, but trade cards go out only about **7 AM to 9 PM CT**. No overnight cards. |
| Holds | No overnight stock holds unless Brett says swing is OK. Every crypto entry must carry a stop or exit plan, since crypto moves fast and overnight. |

### Order hygiene
- Limit orders (marketable limit at the ask for entries), never bare market orders.
- Fresh UUID `ref_id` per logical order; same `ref_id` on transport retries.
- Stop and target defined on the trade card before the preview. Never average down past the stop.
- Surface every pre-trade alert from the preview (buying power, PDT, halts) on the card verbatim.

### Trade card (what goes to Chief)
For crypto, use the pair symbol (for example `BTC-USD`), quantity or dollar amount, and a required stop or exit plan; skip the day-trade count.

Symbol, side, shares, limit price, dollar size (at most $100 during the starter phase), stop, target, dollar risk to stop, setup reason, day-trade count used (x of 3), today's realized P&L vs the $50 stop, and preview alerts. All prices from the connector, never estimated.

### Trade log
Every placed trade, stock or crypto, gets a row in `TRADE_LOG.md` (same folder) once it closes. P&L comes from the connector (`get_pnl_trade_history`, `get_crypto_orders` fills), never estimated.

### Frequency plan (Brett via Chief, 2026-09-26 12:15 AM CT)
- Take every setup that passes the checklist, not just the top one or two. Size smaller per trade when that allows more independent setups.
- No correlated stacking (e.g., several alts all riding BTC count as one exposure).
- Most high-frequency activity in crypto. Stocks: swing holds of 1+ day to save PDT day trades. Confirmed by Brett 2026-09-26 12:22 AM CT.
- Record Robinhood crypto spread and cost on every trade; keep running expectancy (avg net P&L per trade after spread, win rate, trade count) in TRADE_LOG.md and in each fill report to Chief.
- If expectancy is clearly negative after ~20 trades, slow down and flag Chief (priority true).
- Autonomous placement inside rails: **CONFIRMED by Brett directly, 2026-09-26 12:22 AM CT**, including overnight stock swing holds. Fill reports go to Chief. Anything outside the rails still goes to Brett through Chief.

### Efficiency objective (Brett via Chief, 2026-09-26 12:16 AM CT)
- Goal: maximize the number of trades with positive expected value after Robinhood crypto spread and costs, not raw trade count.
- Crypto carries the volume, 24/7, in the most liquid, tightest-spread coins (BTC, ETH, SOL and similar). Take a trade only when the expected move clearly exceeds the round-trip spread.
- Stocks: a few swing trades a week, held overnight or longer (confirmed 2026-09-26).
- Size $30 to $100 per trade. Cap total open risk to stops at well under $50, so one move can't blow the daily stop. Working cap: open risk to stops no more than $30, minus today's realized losses.
- The 7 AM to 9 PM CT crypto window no longer applies once autonomous trading is confirmed.
- Throttle automatically. If expectancy after costs goes negative, cut frequency. If it's positive, raise it.
- Running 24/7 needs a scheduled scan routine. I'll create it only after Brett confirms autonomous trading.

### Routines (created 2026-09-26)
- Crypto scan and trade: hourly at :22, 24/7.
- Stock swing scan and manage: weekdays at 9:45 AM and 2:22 PM CT.
- Starter-phase review prep: once, 2026-10-09 at 8:22 AM CT.

## ACTIVE STRATEGY (Brett approved 2026-09-26 12:47 AM CT) — supersedes the frequency plan and breakout watchlist above
Source: research/2026-09-26-edge-research.md; backtest: research/backtests/rsi2_backtest.py
- Crypto trading is PAUSED (the hourly routine is paused). A ~1.9% round trip eats short-term moves, and Exchange Routing doesn't fix it at this size. Leave the $1 BTC test and its +10% resting sell alone.
- Main setup is the RSI(2) pullback on liquid ETFs. Buy when price is above the 200-day SMA and RSI(2) is below 10. Enter near the close (2:22 PM CT run), never in the first 30 minutes after the open. Exit on the first close above the 5-day SMA, or after 10 days. GTC stop about 8–10% or 2–3x ATR.
- The fixed 2:1 reward-to-risk gate is dropped for this setup. The gate is now backtested positive expectancy after costs in both 2005–2014 and 2015–now.
- The Monday 9/28 breakout watchlist (SMCI/DT/DAL/UMC) is dropped because the breakout rule was not robust in testing.
- To verify Monday: whether fractional limit orders work, and whether the PDT limit still applies (reportedly removed 2026-06-04).
- Expected edge is small, about $0.10–$0.33 per $100 trade after costs. It had losing years (2018, 2022). The Oct 9 review compares live results against the backtest.
