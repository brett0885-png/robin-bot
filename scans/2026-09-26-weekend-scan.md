# Weekend scan — Sat 2026-09-26 (run ~12:15–12:40 AM CT)

Mode: **Draft / research only.** Nothing placed, nothing canceled. Only preview tools used (`preview_crypto_order` x2, `preview_scan` x3).
Account: Agentic `[AGENTIC ACCOUNT NUMBER]` (crypto `rhc [CRYPTO ACCOUNT NUMBER]`). Crypto positions: none (`get_crypto_positions` → empty). Realized P&L today: $0 of $50 stop. Stock day-trade count: not re-checked this run; verify before Monday (assumed 0 of 3).
Cards go to Brett's morning review (7 AM–9 PM CT window). **Re-check every price before placing; all numbers below are stale by then.**

Data sources: Robinhood MCP (`get_currency_pairs`, `get_crypto_quotes` w/ account routing, `preview_crypto_order`, `preview_scan`, `get_equity_quotes`, `get_equity_historicals` day/week/30min, `get_earnings_calendar`, option chain/instruments/quotes). Crypto OHLC: Coinbase Exchange public candles API (`api.exchange.coinbase.com/products/<PAIR>/candles`, daily, UTC days) — Robinhood MCP has no crypto historicals.

---

## Task 1 — Crypto: **NOTHING PASSES**

### Why: Robinhood spread ≈ 1.9% on every pair checked
`get_crypto_quotes` (rhs [AGENTIC ACCOUNT NUMBER], Market Maker Routing), 12:15 AM CT (re-checked 12:17 AM, same):

| Pair | Bid | Ask | Spread % |
|---|---|---|---|
| BTC-USD | 83,172.68 | 84,761.55 | 1.89% |
| ETH-USD | 2,662.18 | 2,713.04 | 1.89% |
| SOL-USD | 119.34 | 121.62 | 1.89% |
| XRP-USD | 1.53784 | 1.56737 | 1.90% |
| DOGE-USD | 0.096694 | 0.098548 | 1.90% |
| ADA-USD | 0.252778 | 0.257688 | 1.92% |
| AVAX-USD | 10.5385 | 10.7421 | 1.91% |
| LINK-USD | 13.9668 | 14.2387 | 1.93% |
| LTC-USD | 71.2867 | 72.6678 | 1.92% |
| SUI-USD | 1.14742 | 1.16967 | 1.92% |
| HYPE-USD | 91.0368 | 92.8048 | 1.92% |
| BCH-USD | 333.249 | 339.664 | 1.91% |
| DOT-USD | 1.2131 | 1.23705 | 1.96% |
| XLM-USD | 0.215781 | 0.220031 | 1.95% |
| PAXG-USD | 4,240.89 | 4,322.35 | 1.90% |

Fees from `preview_crypto_order`: **estimated_fee "0"**, routing "Market Maker Routing" — the cost is the spread, not a fee. Round-trip spread cost on $100 ≈ **$1.90**; on $50 ≈ $0.95; on $25 ≈ $0.48 (same % so smaller size doesn't help R:R).
(Exchange Routing can be switched in the Robinhood app under Settings → Crypto → Fee Tiers; it may give a tighter spread plus an explicit fee. Worth checking before any crypto trade. The tool can't switch it.)

### Correlation groups
- **BTC-beta group** (BTC, ETH, SOL, XRP, LINK, SUI, LTC, AVAX, DOGE, ADA…): all in the same 9/15→9/21 up-leg and the same 9/23–26 pullback (Coinbase daily). Count as ONE exposure; best structure = BTC.
- **Independent:** PAXG (gold-backed). Only uncorrelated pair found.

### Best setups tested (net of spread: buy fills at ask, exit at bid)
| Setup | Entry limit | Stop (mid → exit bid) | Target (mid → exit bid) | $ risk | $ reward | Net R:R | Gross (mid) R:R | Verdict |
|---|---|---|---|---|---|---|---|---|
| BTC retest of 9/21 breakout zone (~81.1k mid) | 81,900 (0.001221 BTC, $100) | <80,000 (below 9/20 low 80,085) → ~79,240 | 87,300 (below 87,397 high) → ~86,471 | $3.25 | $5.58 | **1.72** | 5.46 | FAIL (<2:1) |
| ETH pullback to 2,627–2,635 support | 2,660 | <2,560 (9/20 low 2,563.6) → ~2,536 | 2,800 (2,807 high) → ~2,773 | $4.67 | $4.26 | **0.91** | 2.20 | FAIL |
| SOL pullback to 115.5–115.8 support | 116.50 | <112.20 (9/24 low 112.41) → ~111.13 | 122.90 (122.94 high) → ~121.73 | $4.61 | $4.49 | **0.98** | 2.34 | FAIL |
| PAXG bounce off 20d low 4,241.6 | 4,250 | <4,180 → ~4,140 | 4,440 (20d high 4,442) → ~4,398 | $2.58 | $3.48 | **1.35** | 7.67 | FAIL (also downtrend: below 20d 4,333 / 50d 4,408 SMA; ATR 1.4% < spread) |

Context (Coinbase daily, as of 9/26 UTC): BTC 83,975, SMA20 80,139, SMA50 75,703, ATR14 2,482 (2.96%), 20d range 74,888–87,397. ETH 2,688, ATR 3.8%. SOL 120.64, ATR 4.7%, at 20d high 122.94 with no defined level above. Alts +18% to +49% over 30d (LINK, SUI, LTC, AVAX): extended, and no clear overhead target.
Trends are up, but the ~1.9% spread roughly doubles risk-to-stop at any logical stop. Nothing clears 2:1. **No crypto cards.**

### Previews run (fee/spread capture only; NOT candidates, nothing placed)
1. BTC-USD buy limit 81,900, $100, gtc → quantity 0.001221 BTC, estimated_fee "0", net_rounded_estimated_notional "100", routing "Market Maker Routing", crypto_account_number [CRYPTO ACCOUNT NUMBER]. No validation errors or alerts.
2. SOL-USD buy limit 121.62 (ask), $100, gtc → quantity 0.82223 SOL, estimated_fee "0", net_rounded_estimated_notional "100", routing "Market Maker Routing". No validation errors or alerts.

Re-check at 7 AM: if the spread is well under 1% in US daytime hours (or on Exchange Routing), re-run the BTC retest math. At a 0.5% spread it would pass.

---

## Task 2 — Monday watchlist (SWING holds of 1+ day; for the 9:45 AM CT scan)

**Order mechanics constraint:** `review_equity_order` allows fractional shares **only on market orders**. Playbook = limit orders only → **whole shares only**, so names above ~$100 (CRWD, PLTR, SPY, QQQ, MSTR) can't fit the $100 cap. List limited to sub-$100 names.
Entry = after the trigger trades, marketable limit at the ask, capped at the listed max. Protective stop = GTC stop order after the fill. Overnight gap can jump a stop, so $ risk can go above plan. **PDT:** if a stop hits the same day as entry, it's a day trade (1 of 3).
Friday data: close = last regular-session trade 3:00 PM CT (`get_equity_quotes`; the official close field still showed 9/24). Friday O/H/L built from 30-min bars (Friday daily bar came back as a zero-volume placeholder). ATR/SMAs from daily bars through 9/24.
Market: SPY 771.30 (+0.54%), QQQ 744.44 (+0.45%, above 20/50d SMA, near 748.35 high). Tape supportive.

| # | Symbol | Fri close | Setup | Trigger / entry (max) | Stop | Target(s) | Shares / $ | $ risk | $ reward | R:R |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **SMCI** | 43.26 | Breakout from 42.3–42.7 multi-week resistance; Fri +4.2% (O 42.01 H 43.76 L 41.90), closed near high; RSI 63.8, ADX 26.9 | > 43.76; limit 43.85 (max 44.00) | 41.85 (below Fri low, back in range) | T1 48.00; T2 51.40 (Jun-2 swing high) | 2 sh ≈ $87.70 | $4.00 | $8.30 / $15.10 | 2.1 / 3.8 |
| 2 | **DT** | 57.96 | 52-wk-high flag; 3-day tight range 57.39–59.41; RSI 67.6, ADX 26.9 | > 59.41; limit 59.50 (max 59.75) | 57.60 (below 57.69/57.74 lows) | T1 63.40; T2 65.20 (no overhead in 1-yr data) | 1 sh ≈ $59.50 | $1.90 | $3.90 / $5.70 | 2.05 / 3.0 |
| 3 | **DAL** | 84.935 | Reclaimed 50d SMA (84.08) Fri +2.6% (O 84.16 H 85.47 L 82.33); pressing 84.88–85.47 resistance | > 85.47; limit 85.55 (max 85.80) | 82.25 (below Fri low) | T1 92.20 (Aug-13 swing high 92.21); T2 95.00 (Jul/Aug highs 95.0–95.7) | 1 sh ≈ $85.55 | $3.30 | $6.65 / $9.45 | 2.0 / 2.9 |
| 4 | **UMC** | 24.305 | Pullback-and-turn in uptrend (above 20/50d SMA); 25.80 → 23.80 pullback, Fri inside day (H 24.54 L 24.12) | > 24.54; limit 24.58 (max 24.65) | 23.75 (below 9/24 low 23.80) | T1 25.80 (9/22 high); T2 26.78 (Jul swing high) | 4 sh ≈ $98.32 | $3.32 | $4.88 / $8.80 | 1.5 / 2.65 (qualifies only on T2) |

Invalidation at the open:
- **SMCI:** opens > 45.00 (≈0.5 ATR past trigger, a chase; wait for a 43.8–44 retest) or trades back < 42.30 → no trade. Semis weak / QQQ red at 9:45 → pass.
- **DT:** opens < 57.74 (loses flag) or gaps > 60.50 → pass.
- **DAL:** opens < 84.00 (loses 50d SMA) or gaps > 87.00 → pass. Airlines are oil-sensitive; check crude.
- **UMC:** opens < 24.12 (Fri low) → pass. Taiwan ADR, so Asia-session news can gap it. **Correlated with SMCI (semis)**: take at most one of SMCI/UMC.

Watch only (didn't qualify):
- **SWKS** 89.33: range 86.73–92.80 at the 52-wk high. Breakout > 92.80 with a logical stop gives a measured-move target ≈98.9 → R:R 1.0–1.4. Fails. Also semis.
- **PFE** 28.685: closed at the high on 2.68M shares in the last 30 min. The 52-wk high of 29.21 is only $0.31 above a 28.90 entry, so R:R fails.
- **CCL** 22.265: earnings **Tue 9/29 AM** (verified; a tentative 9/28 AM entry also listed). Downtrend below 50d SMA (25.41). Don't hold a starter-phase swing through earnings.
- Other earnings Mon/Tue (high-cap): MTN, IDT, JEF (Mon PM); UEC, KMX (Tue AM); CNXC, AIR (Tue PM). None on the list.

Equity previews: not run (market closed; per instructions).

Scans run (`preview_scan`, nothing saved):
- (a) Liquid, up 3%+ on 1.5x relative volume → 0 results. Live-session fields read as empty on Saturday.
- (b) Price 10–300, avg vol ≥5M, RSI 58–72, ADX ≥25, mcap ≥$5B → 14 results.
- (c) Price 10–95, avg vol ≥3M, RSI 55–72, above 50d SMA, ADX ≥20, mcap ≥$2B → 18 results.

---

## Task 3 — Options idea: **none recommended** (options OFF)
Checked SMCI 2026-10-16 calls (`get_option_quotes`, as of Fri 3:00 PM CT): 50C bid 0.96 / ask 1.00 (= $100 at cap), delta 0.24, IV 74.6%, breakeven 50.98, chance of profit (long) 15.8%, OI 13,049. The breakeven sits almost at the 51.40 target, so it isn't strong enough. 45C ask 2.25 ($225) is over the cap. Skip.

## Data gaps / tool notes
- Robinhood MCP has no crypto historicals; used Coinbase public candles (UTC daily bars, Coinbase prices, not Robinhood's).
- `get_equity_historicals` day bar for Fri 9/25 = zero-volume placeholder (O=H=L=C = 9/24 close); `get_equity_quotes` close field still dated 9/24. Friday values are from the last trade and the 30-min bars.
- Some 30-min bars show odd low volume (e.g. 14:30Z bars); treat intraday volume as approximate.
- `get_option_quotes` param is `instrument_ids` (first call with `ids` errored; fixed).
- Fractional shares only on market orders → conflicts with limit-only rail; whole shares only.
