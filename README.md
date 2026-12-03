# Robin Bot — a Robinhood trading agent that actually ran

A working AI trading bot on Robinhood's Agentic Trading (MCP) connection, with
the full paper trail: the playbook it traded under, the research that picked
its strategy, the backtest code, the trade log, and an audit that argues with
all of it.

**Why this is public:** plenty of material about trading bots exists, and most
of it isn't real — no logs, no rails, no losses, nothing that ever touched a
live account. This one did. It sat in a folder gathering dust for weeks. Real
and posted beats fake and famous, so here it is, whole: code, research, and
warts. Nothing here is financial advice.

## How it works — the owner's description

In Brett's words, the bot's news engine works like this: it gets **Benzinga
news early, pre-market**. Every news item is **rated 1 to 10 for buy
strength** — 10 is the strongest buy signal (a new drug approved, one company
acquiring another, that class of positive news). The bot reads the positive
news and **makes buys based on that rating**.

**Archive note, stated plainly:** the Benzinga module — the feed path, the
rating prompt, the buy threshold — is *not* in the recovered files. The bot
ran on a hosted agent platform whose local records were signed out and
emptied; the playbook, research, and logs below are what survived on the
owner's machine. The missing module has been requested back from the platform
(see the project notes). This README will be updated when it lands. What
follows is everything the paper record *does* prove.

## What the record shows

**Connection.** Robinhood's official Agentic Trading MCP — the sanctioned
path for AI agents. The agent connects by OAuth on desktop and never holds
the password. It can trade only a dedicated, separately funded **Agentic
account**; the owner's main account is read-only to it and can never be
traded. Connected and verified September 25, 2026.

**The rails (owner-locked, plain language):**

- Max **$100 per trade**; **$50 daily loss stop** across stocks and crypto —
  hit it and the bot goes flat and done for the day.
- Every trade is **previewed first**, with a trade card: symbol, side, size,
  limit price, stop, target, dollar risk, setup reason, and the preview's own
  warnings copied verbatim. No bare market orders — limit orders only.
- Stop and target are defined **before** the order. Never average down past
  the stop. No overnight stock holds unless the owner says swing is OK.
- **Options off.** Instruments: equities/ETFs and crypto.
- Pattern-day-trade awareness: under $25K the account gets max 3 stock day
  trades per rolling 5 business days, tracked on every card. (Robinhood's
  published standards changed in June 2026; the playbook flags its own PDT
  wording as stale — see the audit.)
- Every closed trade goes in the trade log with P&L taken from the broker's
  own fills, **never estimated**. If expectancy after costs is clearly
  negative after ~20 trades, the bot slows down and flags the owner.

**Routines it ran:** a crypto scan/trade pass hourly, and stock swing
scan/manage passes on weekday mornings and afternoons (Central). The crypto
routine was **paused on day two** — see below.

## The research (this is the real payload)

Before any strategy went live, it had to pass a gate: a fixed-rule backtest
on the owner's machine showing positive average net return per trade in
**both** 2005–2014 **and** 2015–now, at realistic costs. Full write-up in
[`research/2026-09-26-edge-research.md`](research/2026-09-26-edge-research.md);
decision record in [`research/CONCLUSION.md`](research/CONCLUSION.md); code
and raw output in [`research/backtests/`](research/backtests/).

What survived the gate:

- **RSI(2) pullback in an uptrend** — buy liquid ETFs when price is above the
  200-day average and RSI(2) drops below 10; enter near the close; exit on
  the first close above the 5-day average or after 10 days; wide stop.
  Backtest, 18 ETFs: 2015–2026, 1,661 trades, 69% win rate, **+0.33% per
  trade** at 5 bps/side cost — falling to **+0.13%** at 15 bps/side. Losing
  years: 2018, 2022 (2023 ≈ flat). In dollars the expected edge is small —
  roughly **$0.10–$0.33 per $100 trade**. The point was proving the process,
  not income.
- **Crypto scalping: killed by arithmetic.** Robinhood's crypto spread
  measured ~**1.9% round trip** across 15 pairs
  ([`scans/2026-09-26-weekend-scan.md`](scans/2026-09-26-weekend-scan.md))
  against a typical ~3% daily BTC move. Short-horizon crypto at that cost is
  near-certain negative EV, so crypto trading was paused and stayed paused.
- **The breakout setup: dropped.** It flipped sign between test periods
  (−0.26%/trade, then +0.44% not significant). Not robust, not traded.
- The fixed "2:1 reward-to-risk" gate was replaced by the backtest gate
  itself: *positive expectancy after costs, in both periods, or it doesn't
  trade.*

## The trading record — all of it

The trade log ([`TRADE_LOG.md`](TRADE_LOG.md)) contains exactly one trade:
a **$1 Bitcoin test** the owner asked for on September 26, 2026, filled at
$84,684.08, with a resting good-til-cancelled limit sell at +10%
($93,152.49). Zero closed trades; $0.00 realized P&L on paper. In December
2026 the owner reviewed that resting order and decided, in his words,
"Bitcoin's only going to go up from here, so we can leave that." It stays.

The owner's own verdict on the bot, December 2026: **it made him some money
and "works really well."** That is his testimony, recorded as his. The paper
log in this repo neither proves nor contradicts it — the bot's later platform
history didn't survive the platform sign-out, and this repo doesn't print
claims the evidence can't carry. What the paper *does* prove: the connection
was real, the rails were real, the research was real, and the one test trade
it logged filled exactly as designed.

## The audit argues back

[`audit-2026-09-26.md`](audit-2026-09-26.md) is an internal audit of this
very archive, and it does not flatter it: the backtest's same-close fills
can't validate the planned execution time; the headline numbers use no stop
while the live strategy specifies one; the playbook contradicts itself on
approval mode in places; the pooled statistics aren't a simulation of a
$1,000 account. It's included because that's the deal with this repo — the
whole record, including the parts that push back. Read it before running
anything.

## Files

| File | What it is |
|---|---|
| `PLAYBOOK.md` | The operating spec the bot ran under — rails, modes, order hygiene, routines, active strategy |
| `TRADE_LOG.md` | Every placed trade (one), daily totals, running expectancy |
| `research/2026-09-26-edge-research.md` | Full strategy research with primary sources |
| `research/CONCLUSION.md` | The September 26, 2026 decision record |
| `research/backtests/` | Backtest code (Python + yfinance) and raw results — rerunnable |
| `scans/2026-09-26-weekend-scan.md` | The crypto spread scan that paused crypto |
| `audit-2026-09-26.md` | Internal audit of the archive, findings included |

Account numbers and order IDs have been replaced with bracketed labels.
There were never any API keys in these files — the connection was OAuth;
the agent never held a password or a key.

## Status

The lane is **saved, not running**: preserved December 2026 for a possible
revival under the same rails, on the owner's word. If you build on this,
keep the order of operations that made it honest: rails first, backtest
gate second, tiny test third, scale never before the log says so.

*Not financial advice. Trading involves risk of loss, including the loss
described in the sister project, Polybot.*
