"""RSI(2) pullback-in-uptrend sanity backtest (Connors-style), daily bars from Yahoo via yfinance.
Research only. Long-only. Each trade = fixed $100 notional (returns in %), no compounding.
Rules (fixed a priori, NOT optimized):
  Setup : Close > SMA200 and RSI(2) (Wilder) < 10
  Entry : variant A 'close'  = buy at that day's close (proxy for acting at ~2:22 PM CT)
          variant B 'nextopen' = buy at next day's open (proxy for 9:45 AM CT check; slightly optimistic)
  Exit  : first close > SMA5 -> sell at that close; time stop 10 trading days; optional hard stop
  Costs : slippage per side (bps) applied to both entry and exit; $0 commission.
Adjusted OHLC used (dividends/splits). One position per symbol at a time.
"""
import sys, numpy as np, pandas as pd, yfinance as yf

ETFS = ["SPY","QQQ","IWM","DIA","XLF","XLE","XLK","XLV","XLI","XLP","XLU","XLY","XLB","EFA","EEM","SMH","XBI","KRE"]
# Large caps: CURRENT members => survivorship bias (flatters results). Secondary check only.
STOCKS = ["AAPL","MSFT","AMZN","GOOGL","META","NVDA","JPM","BAC","WFC","C","XOM","CVX","PFE","MRK","KO","PEP","WMT","HD",
          "INTC","CSCO","ORCL","T","VZ","DIS","NKE","MCD","CAT","BA","GE","F","GM","DAL","UAL","AMD","QCOM","TXN","MU","SBUX","MO","PG"]

def rsi_wilder(c, n=2):
    d = c.diff(); up = d.clip(lower=0); dn = -d.clip(upper=0)
    au = up.ewm(alpha=1/n, adjust=False).mean(); ad = dn.ewm(alpha=1/n, adjust=False).mean()
    return 100 - 100/(1 + au/ad)

def load(tickers, start="2003-01-01"):
    raw = yf.download(tickers, start=start, auto_adjust=True, progress=False, group_by="ticker", threads=True)
    out = {}
    for t in tickers:
        try:
            df = raw[t].dropna()
            if len(df) > 300: out[t] = df
        except Exception: pass
    return out

def backtest(df, entry="close", slip_bps=5, stop_pct=None, rsi_th=10, max_hold=10):
    c, o, l = df["Close"], df["Open"], df["Low"]
    sma200 = c.rolling(200).mean(); sma5 = c.rolling(5).mean(); r = rsi_wilder(c, 2)
    sig = (c > sma200) & (r < rsi_th)
    idx = df.index; n = len(df); s = slip_bps/1e4; trades = []; i = 200
    while i < n-1:
        if sig.iloc[i]:
            if entry == "close": ei, ep = i, c.iloc[i]
            else: ei, ep = i+1, o.iloc[i+1]
            ep_eff = ep*(1+s); xi = None; xp = None
            j = ei if entry == "nextopen" else ei+1
            while j < n:
                if stop_pct is not None:
                    sp = ep*(1-stop_pct)
                    if o.iloc[j] <= sp and j > ei: xi, xp = j, o.iloc[j]; break  # gap through stop
                    if l.iloc[j] <= sp: xi, xp = j, sp; break
                if c.iloc[j] > sma5.iloc[j] and j > ei - (0 if entry=="nextopen" else 0):
                    if not (entry=="nextopen" and j==ei and False): xi, xp = j, c.iloc[j]; break
                if j - ei >= max_hold: xi, xp = j, c.iloc[j]; break
                j += 1
            if xi is None: break
            ret = (xp*(1-s))/ep_eff - 1
            trades.append(dict(entry_date=idx[ei], exit_date=idx[xi], ret=ret, hold=xi-ei))
            i = xi + 1
        else: i += 1
    return pd.DataFrame(trades)

def summarize(tr, label):
    if tr.empty: return f"{label}: no trades"
    r = tr["ret"]; w = r[r>0]; ls = r[r<=0]
    pf = w.sum()/-ls.sum() if len(ls) and ls.sum()<0 else np.inf
    yrs = (tr["exit_date"].max()-tr["entry_date"].min()).days/365.25
    # t-stat of mean trade return (trades not independent across symbols -> overstated)
    t = r.mean()/(r.std(ddof=1)/np.sqrt(len(r))) if len(r)>2 else np.nan
    return (f"{label}: trades={len(r)} ({len(r)/yrs:.0f}/yr) win={100*(r>0).mean():.1f}% avg={100*r.mean():.2f}% "
            f"median={100*r.median():.2f}% avgwin={100*w.mean():.2f}% avgloss={100*ls.mean():.2f}% PF={pf:.2f} "
            f"worst={100*r.min():.1f}% avghold={tr['hold'].mean():.1f}d t={t:.1f}  => per $100 trade: ${100*r.mean():.2f}")

def run(universe_name, data, periods, **kw):
    lines = []
    for (a, b) in periods:
        allt = []
        for t, df in data.items():
            tr = backtest(df, **kw)
            if not tr.empty:
                tr = tr[(tr.entry_date >= a) & (tr.entry_date <= b)]; tr["sym"] = t; allt.append(tr)
        at = pd.concat(allt) if allt else pd.DataFrame()
        lines.append(summarize(at, f"  {universe_name} {a[:4]}-{b[:4]} {kw}"))
    return lines

if __name__ == "__main__":
    etf = load(ETFS); stk = load(STOCKS)
    print(f"loaded ETFs={len(etf)} stocks={len(stk)}; data through {max(d.index.max() for d in etf.values()).date()}")
    periods = [("2005-01-01","2014-12-31"), ("2015-01-01","2026-12-31")]
    configs = [dict(entry="close", slip_bps=5), dict(entry="close", slip_bps=15),
               dict(entry="nextopen", slip_bps=5), dict(entry="nextopen", slip_bps=15),
               dict(entry="close", slip_bps=5, stop_pct=0.05), dict(entry="close", slip_bps=5, stop_pct=0.10)]
    for kw in configs:
        for line in run("ETFs", etf, periods, **kw): print(line)
    for kw in [dict(entry="close", slip_bps=10), dict(entry="nextopen", slip_bps=10), dict(entry="close", slip_bps=10, stop_pct=0.08)]:
        for line in run("LargeCaps(survivor-biased)", stk, periods, **kw): print(line)
    # Baseline: any day above SMA200, hold 4 days close-to-close (what "just being long in uptrend" earns)
    base = []
    for t, df in etf.items():
        c = df["Close"]; up = c > c.rolling(200).mean(); fwd = c.shift(-4)/c - 1
        x = fwd[up & (df.index >= "2015-01-01")].dropna(); base.append(x)
    b = pd.concat(base); print(f"  BASELINE ETFs 2015+: random day above SMA200, 4-day hold, no costs: avg={100*b.mean():.2f}% win={100*(b>0).mean():.1f}% n={len(b)}")
