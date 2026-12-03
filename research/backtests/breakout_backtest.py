"""Comparator: the CURRENT playbook-style breakout (tight range -> breakout, 2:1 target, 1-5 day hold). Rules fixed a priori.
  Setup (day i close): Close > SMA50, Close > prior 20-day high (breakout), prior 10-day high-low range <= 2.0 x ATR14 (tight base)
  Entry: next open (i+1) + slippage. Stop = lowest low of prior 10 days (the base low). Target = entry + 2R.
  Exit: stop (gap-through filled at open), target (filled at target), else close of 5th trading day after entry.
  If stop and target both inside one day's range, assume STOP first (conservative).
"""
import sys; sys.path.insert(0, "/home/box/moc-roofing/ops/robinhood/research/backtests")
import numpy as np, pandas as pd
from rsi2_backtest import load, summarize, ETFS, STOCKS

def bt(df, slip_bps=5, max_hold=5, tight=2.0):
    o,h,l,c = df.Open, df.High, df.Low, df.Close
    tr = pd.concat([h-l, (h-c.shift()).abs(), (l-c.shift()).abs()], axis=1).max(axis=1); atr = tr.rolling(14).mean()
    hi20 = h.rolling(20).max().shift(1); rng10 = (h.rolling(10).max()-l.rolling(10).min()).shift(1); lo10 = l.rolling(10).min().shift(1)
    sig = (c > c.rolling(50).mean()) & (c > hi20) & (rng10 <= tight*atr.shift(1))
    s = slip_bps/1e4; out=[]; i=60; n=len(df); idx=df.index
    while i < n-1:
        if sig.iloc[i]:
            ei=i+1; ep=o.iloc[ei]; stop=lo10.iloc[i]
            if not (stop < ep): i+=1; continue
            R=ep-stop; tgt=ep+2*R; xi=xp=None
            for j in range(ei, min(n, ei+max_hold+1)):
                if j>ei and o.iloc[j]<=stop: xi,xp=j,o.iloc[j]; break
                if j>ei and o.iloc[j]>=tgt: xi,xp=j,o.iloc[j]; break
                if l.iloc[j]<=stop: xi,xp=j,stop; break
                if h.iloc[j]>=tgt: xi,xp=j,tgt; break
                if j==ei+max_hold: xi,xp=j,c.iloc[j]; break
            if xi is None: break
            out.append(dict(entry_date=idx[ei], exit_date=idx[xi], ret=(xp*(1-s))/(ep*(1+s))-1, hold=xi-ei, R=R/ep)); i=xi+1
        else: i+=1
    return pd.DataFrame(out)

if __name__=="__main__":
    for name, tick, slip in [("ETFs", ETFS, 5), ("LargeCaps(survivor-biased)", STOCKS, 10)]:
        data = load(tick)
        for a,b in [("2005-01-01","2014-12-31"),("2015-01-01","2026-12-31")]:
            allt=[]
            for t,df in data.items():
                x=bt(df, slip_bps=slip)
                if not x.empty: allt.append(x[(x.entry_date>=a)&(x.entry_date<=b)])
            at=pd.concat(allt)
            print(summarize(at, f"  BREAKOUT {name} {a[:4]}-{b[:4]} slip={slip}bps") + f" sameday_exits={100*(at.hold==0).mean():.0f}% avg_stop_dist={100*at.R.mean():.1f}%")
