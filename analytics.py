#!/usr/bin/env python3
"""Risk analytics for the forward paper simulation (read-only).

Reads ledger.csv / trades.csv produced by paper.py and computes per-strategy
risk numbers: P&L, max/current drawdown, step volatility, Sharpe/Sortino
(per observation step, NOT annualised -- runs are every ~15 min, so
annualising would be misleading), best/worst step, fees paid and turnover.
Also exposure helpers (gross/net/concentration) for target weights.
Pure simulation analytics: no broker, no orders, no API key.
Benchmark label for context only: SPY (not traded as a benchmark here).
价值派看现金比例与集中度：现金高不等于落后，安全边际策略本就留现金。
"""
from __future__ import annotations
import csv, math, os
HERE=os.path.dirname(os.path.abspath(__file__))
BENCHMARK="SPY"
INITIAL=5000.0

def _mean(xs): return sum(xs)/len(xs) if xs else 0.0
def _stdev(xs):
    if len(xs)<2: return 0.0
    m=_mean(xs); return math.sqrt(sum((x-m)**2 for x in xs)/len(xs))

def step_returns(equities):
    return [equities[i]/equities[i-1]-1 for i in range(1,len(equities)) if equities[i-1]]

def max_drawdown(equities, initial=INITIAL):
    """Largest peak-to-trough fall, peak includes the $5,000 start. <=0."""
    peak=initial; worst=0.0
    for eq in equities:
        peak=max(peak,eq)
        if peak: worst=min(worst, eq/peak-1)
    return worst

def current_drawdown(equities, initial=INITIAL):
    if not equities: return 0.0
    peak=max([initial]+list(equities))
    return equities[-1]/peak-1 if peak else 0.0

def equity_stats(equities, initial=INITIAL):
    """Risk stats for one strategy equity curve (chronological)."""
    equities=list(equities); rets=step_returns(equities)
    sd=_stdev(rets); downside=[r for r in rets if r<0]
    dsd=math.sqrt(sum(r*r for r in downside)/len(rets)) if rets else 0.0
    last=equities[-1] if equities else initial
    return {
        "observations": len(equities),
        "equity": round(last,2),
        "pnl": round(last-initial,2),
        "total_return": last/initial-1 if initial else 0.0,
        "max_drawdown": max_drawdown(equities,initial),
        "current_drawdown": current_drawdown(equities,initial),
        "step_volatility": sd,
        "sharpe_step": _mean(rets)/sd if sd else 0.0,
        "sortino_step": _mean(rets)/dsd if dsd else 0.0,
        "best_step": max(rets) if rets else 0.0,
        "worst_step": min(rets) if rets else 0.0,
        "positive_step_rate": (sum(1 for r in rets if r>0)/len(rets)) if rets else 0.0,
    }

def parse_ledger(path=None):
    """ledger.csv -> {strategy_id: [(time, equity), ...]} chronological."""
    path=path or os.path.join(HERE,"ledger.csv"); out={}
    if not os.path.exists(path): return out
    with open(path,encoding="utf-8",newline="") as f:
        for row in csv.DictReader(f):
            try: out.setdefault(row["strategy"],[]).append((row["time"],float(row["equity"])))
            except (KeyError,TypeError,ValueError): continue
    return out

def parse_trades(path=None):
    """trades.csv -> {strategy_id: {trades, fees, turnover_notional}}.
    Columns: time,strategy,symbol,qty,price,notional,fee (no header in file
    after the first row written by the original run; tolerate both)."""
    path=path or os.path.join(HERE,"trades.csv"); out={}
    if not os.path.exists(path): return out
    with open(path,encoding="utf-8",newline="") as f:
        for row in csv.reader(f):
            if len(row)<7 or row[0]=="time": continue
            try: notional,fee=abs(float(row[5])),abs(float(row[6]))
            except ValueError: continue
            d=out.setdefault(row[1],{"trades":0,"fees":0.0,"turnover_notional":0.0})
            d["trades"]+=1; d["fees"]+=fee; d["turnover_notional"]+=notional
    for d in out.values():
        d["fees"]=round(d["fees"],4); d["turnover_notional"]=round(d["turnover_notional"],2)
    return out

def exposure(weights):
    """Gross/net/long/short + concentration for a target-weight dict."""
    vals=[float(v) for v in weights.values()]
    gross=sum(abs(v) for v in vals)
    hhi=sum((abs(v)/gross)**2 for v in vals) if gross else 0.0
    return {
        "gross": round(gross,4),
        "net": round(sum(vals),4),
        "long": round(sum(v for v in vals if v>0),4),
        "short": round(sum(v for v in vals if v<0),4),
        "positions": sum(1 for v in vals if abs(v)>=0.01),
        "max_weight": round(max((abs(v) for v in vals),default=0.0),4),
        "concentration_hhi": round(hhi,4),
        "effective_positions": round(1/hhi,2) if hhi else 0.0,
    }

def summarize(ledger_path=None, trades_path=None, initial=INITIAL, initials=None):
    """{strategy_id: equity_stats + trade stats}, from the CSV ledgers."""
    ledger=parse_ledger(ledger_path); trades=parse_trades(trades_path); out={}
    for sid,points in ledger.items():
        ini=(initials or {}).get(sid,initial)
        stats=equity_stats([eq for _,eq in points],ini)
        stats.update(trades.get(sid,{"trades":0,"fees":0.0,"turnover_notional":0.0}))
        stats["fee_drag"]=stats["fees"]/ini if ini else 0.0
        stats["last_time"]=points[-1][0] if points else ""
        out[sid]=stats
    return out

def format_summary(summary, names=None):
    names=names or {}
    lines=["| Strategy | Equity | P&L | Return | MaxDD | NowDD | Sharpe/step | Fees | Trades |",
           "|---|---|---|---|---|---|---|---|---|"]
    for sid,s in sorted(summary.items(),key=lambda kv:-kv[1]["equity"]):
        lines.append(f"| {names.get(sid,sid)} | ${s['equity']:,.2f} | ${s['pnl']:+,.2f} | "
                     f"{s['total_return']:+.2%} | {s['max_drawdown']:.2%} | {s['current_drawdown']:.2%} | "
                     f"{s['sharpe_step']:.2f} | ${s['fees']:,.2f} | {s['trades']} |")
    lines.append("")
    lines.append("Sharpe/step is per ledger observation (runs ~every 15 min), not annualised. "
                 "MaxDD peak includes the $5,000 start; equity is the last ledger observation. Paper simulation only.")
    return "\n".join(lines)

if __name__=="__main__":
    cfg_names={}
    try:
        import json
        cfg=json.load(open(os.path.join(HERE,"config.json"),encoding="utf-8"))
        cfg_names={s["id"]:s["name"] for s in cfg["strategies"]}
        print(f"# {cfg['name']} risk analytics (benchmark context: {BENCHMARK})\n")
    except Exception:
        pass
    print(format_summary(summarize(),cfg_names))
