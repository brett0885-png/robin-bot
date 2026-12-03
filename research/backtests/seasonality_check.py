"""Quick descriptive check (not a strategy test): SPY overnight vs intraday, and turn-of-month, 2015-present. Unadjusted O/C (dividends ignored; small)."""
import yfinance as yf, numpy as np, pandas as pd
d = yf.download("SPY", start="2015-01-01", auto_adjust=False, progress=False)
d.columns = d.columns.get_level_values(0)
on = d.Open/d.Close.shift() - 1; intra = d.Close/d.Open - 1
print(f"SPY {d.index[0].date()}..{d.index[-1].date()} days={len(d)}")
print(f"  cumulative overnight (close->open) growth x{(1+on.dropna()).prod():.2f}; intraday (open->close) x{(1+intra).prod():.2f}")
print(f"  mean overnight {100*on.mean():.3f}%/day, mean intraday {100*intra.mean():.3f}%/day")
cc = d.Close.pct_change()
ym = d.index.to_period("M"); pos = pd.Series(range(len(d)), index=d.index)
first = pos.groupby(ym).transform("min"); last = pos.groupby(ym).transform("max")
tom = (pos == last) | ((pos - first) <= 2)   # last day + first 3 days
print(f"  turn-of-month (last day + first 3): mean {100*cc[tom].mean():.3f}%/day n={tom.sum()} ; other days {100*cc[~tom].mean():.3f}%/day n={(~tom).sum()}")
