#!/usr/bin/env python3
"""Forward paper trading: 10 long strategies x $5,000 + 2 long/short x $5,000
+ 6 options strategies x $2,000 (incl. short-option defined-risk spreads). Pure simulation.
No broker, no real orders, no API key, no leverage (FX 1x gross cap).
Signal from completed daily closes (no lookahead); execution at latest price
when run (GitHub Actions every 15 min). Rebalance band 3% cuts churn/fees.
State: state.json | Ledger: ledger.csv | Trades: trades.csv | Report: reports/latest.md
Main-strategy rule: after >=20 forward trading days, highest equity leads;
a challenger must beat the incumbent by 2% to take over. Losing strategies
get revised with the reason recorded; history is never rewritten.
"""
from __future__ import annotations
import csv, json, math, os, sys, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import analytics  # risk metrics for the report (read-only, simulation only)
CONFIG=json.load(open(os.path.join(HERE,"config.json"),encoding="utf-8"))
INITIAL=5000.0; REBALANCE_BAND=0.03

def sma(xs,n):
    xs=xs[-n:]; return sum(xs)/len(xs) if xs else 0.0
def ema(xs,n):
    if not xs: return 0.0
    k=2/(n+1); e=xs[0]
    for x in xs[1:]: e=x*k+e*(1-k)
    return e
def ret(xs,n): return xs[-1]/xs[-n-1]-1 if len(xs)>n and xs[-n-1] else 0.0
def stdev(xs):
    if len(xs)<2: return 0.0
    m=sum(xs)/len(xs); return math.sqrt(sum((x-m)**2 for x in xs)/len(xs))
def daily_rets(xs,n=20):
    xs=xs[-(n+1):]; return [xs[i]/xs[i-1]-1 for i in range(1,len(xs)) if xs[i-1]]
def rsi(xs,n=14):
    if len(xs)<=n: return 50.0
    gains=losses=0.0
    for i in range(len(xs)-n,len(xs)):
        d=xs[i]-xs[i-1]; gains+=max(d,0); losses+=max(-d,0)
    if losses==0: return 100.0
    rs=(gains/n)/(losses/n); return 100-100/(1+rs)
def macd_hist(xs,fast=12,slow=26,signal=9):
    if len(xs)<slow+signal: return 0.0
    series=[]
    for i in range(slow,len(xs)+1):
        series.append(ema(xs[:i],fast)-ema(xs[:i],slow))
    return series[-1]-ema(series,signal)
def zscore(xs,n=20):
    w=xs[-n:]; sd=stdev(w); return (xs[-1]-sma(xs,n))/sd if sd else 0.0

def score(spec,c):
    """Positive = want long, negative = want short/avoid. Price-based proxy only."""
    t=spec["type"]; p=spec.get("params",{})
    w=int(p.get("window",50)); mom=int(p.get("mom",20))
    if t=="discount":            # value: cheaper vs long trend scores higher
        return sma(c,w)/c[-1]-1
    if t=="quality_trend":       # growth/quality: trend + momentum both required
        return (c[-1]/sma(c,w)-1)+ret(c,mom) if c[-1]>sma(c,w) and ret(c,mom)>0 else -1.0
    if t=="momentum":            # momentum with trend gate
        return ret(c,mom) if c[-1]>sma(c,w) else -1.0
    if t=="trend":
        return ret(c,mom) if (c[-1]>sma(c,w))==(ret(c,mom)>0) else ret(c,mom)*0.5
    if t=="breakout":  # signed: break above prior high = long, below prior low = short, inside box = 0
        prior=c[-(w+1):-1]
        if not prior: return 0.0
        if c[-1]>max(prior): return c[-1]/max(prior)-1
        if c[-1]<min(prior): return c[-1]/min(prior)-1
        return 0.0
    if t=="dual_ma": return sma(c,int(p.get("fast",20)))/sma(c,int(p.get("slow",60)))-1
    if t=="ema_cross": return ema(c,int(p.get("fast",12)))/ema(c,int(p.get("slow",26)))-1
    if t=="macd": return macd_hist(c)/c[-1]
    if t=="rsi_reversion": return (50-rsi(c,int(p.get("window",14))))/50
    if t=="bollinger_reversion": return -zscore(c,w)
    if t=="bollinger_breakout": return zscore(c,w)-1.0
    if t=="grid": return max(-0.5,min(0.5,-zscore(c,w)/2))
    if t=="stage":               # Weinstein stage 2: price>150d>200d
        return 1.0 if c[-1]>sma(c,150)>sma(c,200) else -1.0
    if t=="elder":               # trend + MACD + RSI not overheated
        return 1.0 if c[-1]>sma(c,50) and macd_hist(c)>0 and 40<=rsi(c)<=72 else -1.0
    if t=="wyckoff":             # near highs with momentum (accumulation proxy)
        return ret(c,20) if c[-1]>=0.95*max(c[-60:]) and c[-1]>sma(c,50) else -1.0
    if t=="vol_breakout":
        v=stdev(daily_rets(c,20)); return ret(c,5)/(v*math.sqrt(5)) if v else 0.0
    if t=="dual_timeframe": return ret(c,20)+ret(c,60)
    if t in ("dca","risk_parity","vol_target"): return 1.0 if c[-1]>sma(c,w) else (0.5 if t=="dca" else -1.0)
    raise ValueError(t)

def target_weights(spec,hist):
    syms=list(hist); p=spec.get("params",{})
    gross=float(p.get("gross",0.95)); thr=float(p.get("min_score",0.0))
    allow_short=bool(spec.get("allow_short",CONFIG.get("allow_short"))); w={s:0.0 for s in syms}
    # BTC gate (crypto): BTC below 50d trend halves gross exposure.
    gate=CONFIG.get("gate_symbol")
    if gate and gate in hist and hist[gate][-1]<sma(hist[gate],50): gross*=0.5
    scores={s:score(spec,hist[s]) for s in syms}
    if spec["type"]=="risk_parity":
        ok=[s for s in syms if scores[s]>0]
        inv={s:1/max(stdev(daily_rets(hist[s],20)),1e-6) for s in ok}
        tot=sum(inv.values())
        for s in ok: w[s]=round(gross*inv[s]/tot,4) if tot else 0.0
    elif spec["type"]=="vol_target":
        ok=[s for s in syms if scores[s]>0]
        vol=stdev([sum(daily_rets(hist[s],20)[i] for s in ok)/len(ok) for i in range(20)])*math.sqrt(252) if ok else 0
        scale=min(1.0,float(p.get("target_vol",0.15))/vol) if vol else 0.0
        for s in ok: w[s]=round(gross*scale/len(ok),4)
    elif allow_short and spec["type"]=="momentum":
        ranked=sorted(syms,key=lambda s:scores[s],reverse=True); n=int(p.get("top_n",3))
        for s in ranked[:n]: w[s]=round(gross/(2*n),4)
        for s in ranked[-n:]: w[s]=round(-gross/(2*n),4)
    elif allow_short:
        for s in syms:
            if scores[s]>thr: w[s]=round(gross/len(syms),4)
            elif scores[s]<-thr: w[s]=round(-gross/len(syms),4)
    else:
        ranked=sorted([s for s in syms if scores[s]>thr],key=lambda s:scores[s],reverse=True)
        ranked=ranked[:int(p.get("top_n",len(syms)))]
        if p.get("proportional") and ranked:
            tot=sum(scores[s] for s in ranked)
            for s in ranked: w[s]=round(gross*scores[s]/tot,4) if tot>0 else round(gross/len(ranked),4)
        elif ranked:
            for s in ranked: w[s]=round(gross/len(ranked),4)
    cap=float(p.get("max_weight",0.35))  # single-name cap both sides, remainder cash
    for s in w:
        w[s]=max(-cap,min(cap,w[s]))
    anchor=CONFIG.get("anchor_symbol"); amin=float(CONFIG.get("anchor_min",0))
    if anchor and amin and w.get(anchor,0)>0 and w[anchor]<amin:
        others=sum(v for s,v in w.items() if s!=anchor and v>0); total=w[anchor]+others
        if total>amin and others>0:
            for s in w:
                if s!=anchor and w[s]>0: w[s]=round(w[s]*(total-amin)/others,4)
            w[anchor]=amin
    return w

def equity(acct,prices):
    return acct["cash"]+sum(acct["positions"].get(s,0)*prices[s] for s in prices)
def rebalance(acct,prices,targets,fee_bps,when,strategy_id):
    eq=equity(acct,prices); trades=[]
    for s,price in prices.items():
        cur=acct["positions"].get(s,0)*price/eq if eq else 0
        if abs(targets.get(s,0)-cur)<REBALANCE_BAND: continue
        delta=targets.get(s,0)*eq-acct["positions"].get(s,0)*price
        fee=abs(delta)*fee_bps/10000
        acct["cash"]-=delta+fee
        acct["positions"][s]=acct["positions"].get(s,0)+delta/price
        if abs(acct["positions"][s])<1e-10: acct["positions"].pop(s,None)
        trades.append([when,strategy_id,s,round(delta/price,8),price,round(delta,2),round(fee,4)])
    return trades


# ---------- Options simulation (synthetic Black-Scholes, no chain data, no key) ----------
# Fractional contracts (0.01 steps) so a $2,000 account can size defined-risk
# spreads; disclosed in README. Short options are ONLY defined-risk spreads /
# iron condor: max loss is capped by construction, never naked.
def _ncdf(x): return 0.5*(1+math.erf(x/math.sqrt(2)))
def bs_price(kind,spot,strike,days,vol,r=0.04):
    """European option value per share. days<=0 -> intrinsic."""
    if days<=0: return max(spot-strike,0.0) if kind=="call" else max(strike-spot,0.0)
    vol=max(0.05,min(vol,1.5)); t=days/365.0
    d1=(math.log(spot/strike)+(r+vol*vol/2)*t)/(vol*math.sqrt(t)); d2=d1-vol*math.sqrt(t)
    if kind=="call": return spot*_ncdf(d1)-strike*math.exp(-r*t)*_ncdf(d2)
    return strike*math.exp(-r*t)*_ncdf(-d2)-spot*_ncdf(-d1)
def realized_vol(closes,n=20):
    return stdev(daily_rets(closes,n))*math.sqrt(252)
def option_legs(spec,spot):
    """(kind, side, strike) template; side -1 = short option leg."""
    t=spec["type"]
    if t=="opt_long_call": return [("call",1,spot)]
    if t=="opt_long_put": return [("put",1,spot)]
    if t=="opt_long_straddle": return [("call",1,spot),("put",1,spot)]
    if t=="opt_short_put_spread": return [("put",-1,0.95*spot),("put",1,0.90*spot)]
    if t=="opt_short_call_spread": return [("call",-1,1.05*spot),("call",1,1.10*spot)]
    if t=="opt_iron_condor":
        return [("put",-1,0.95*spot),("put",1,0.90*spot),
                ("call",-1,1.05*spot),("call",1,1.10*spot)]
    raise ValueError(t)
def option_signal(spec,closes):
    """Directional gate from completed closes. True = may open/keep."""
    trend=closes[-1]/sma(closes,50)-1; mom=ret(closes,20)
    t=spec["type"]
    if t=="opt_long_call": return trend>0 and mom>0
    if t=="opt_long_put": return trend<0 and mom<0
    if t=="opt_short_put_spread": return trend>-0.02      # not in freefall
    if t=="opt_short_call_spread": return trend<0.02       # not in melt-up
    if t in ("opt_iron_condor","opt_long_straddle"): return True
    return False
def contract_multiplier(spot):
    """Normalized synthetic contract: ~$10,000 underlying notional per contract
    for every underlying (BTC/SPY/EURUSD alike), so a $2,000 account can size."""
    return 10000.0/spot if spot else 100.0
def options_value(acct,spot,vol,now):
    total=0.0
    for leg in acct.get("options",[]):
        days=(datetime.fromisoformat(leg["expiry"])-now).total_seconds()/86400
        total+=leg["side"]*leg["contracts"]*leg.get("multiplier",100)*bs_price(leg["kind"],spot,leg["strike"],days,vol)
    return total
def options_equity(acct,spot,vol,now): return acct["cash"]+options_value(acct,spot,vol,now)
def _opt_fee(contracts,premium_total):
    return abs(contracts)*0.65+abs(premium_total)*0.02  # $0.65/contract + 2% spread proxy
def run_options(spec,acct,hist,prices,when,now):
    """Roll/close/open one options strategy. Returns (trades, equity, note)."""
    sym=CONFIG.get("options_symbol",CONFIG["symbols"][0]); closes=hist[sym]; spot=prices[sym]
    vol=max(0.12,realized_vol(closes)); trades=[]; acct.setdefault("options",[])
    def close_all(reason):
        nonlocal trades
        for leg in acct["options"]:
            days=(datetime.fromisoformat(leg["expiry"])-now).total_seconds()/86400
            px=bs_price(leg["kind"],spot,leg["strike"],days,vol)
            cashflow=leg["side"]*leg["contracts"]*leg.get("multiplier",100)*px  # long sells +, short buys back -
            fee=_opt_fee(leg["contracts"],cashflow)
            acct["cash"]+=cashflow-fee
            trades.append([when,spec["id"],f"{sym}:{leg['kind']}{leg['strike']:.2f}:{reason}",
                           round(-leg["side"]*leg["contracts"],4),round(px,4),
                           round(cashflow,2),round(fee,4)])
        acct["options"]=[]
    if acct["options"]:
        days_left=min((datetime.fromisoformat(l["expiry"])-now).total_seconds()/86400
                      for l in acct["options"])
        if days_left<=7: close_all("roll<=7d")
        elif not option_signal(spec,closes): close_all("signal-off")
    note="cash"
    if not acct["options"] and option_signal(spec,closes):
        eq=acct["cash"]; days=30; legs=option_legs(spec,spot); mult=contract_multiplier(spot)
        unit=sum(side*mult*bs_price(kind,spot,k,days,vol) for kind,side,k in legs)  # per contract set
        short=any(side<0 for _,side,_ in legs)
        if short:
            width=max(k for _,_,k in legs)-min(k for _,_,k in legs)
            if spec["type"]=="opt_iron_condor": width=0.05*spot
            max_loss_per=max(width*mult+unit,1.0)  # unit<0 is credit received
            contracts=min(0.50*eq/max_loss_per, 2*eq/10000)  # margin cap 50%, notional cap 2x equity
        else:
            contracts=min(0.10*eq/max(unit,1.0), 2*eq/10000)  # premium budget 10%, notional cap 2x
        contracts=math.floor(contracts*100)/100
        if contracts>=0.01:
            expiry=(now+timedelta(days=days)).isoformat(timespec="seconds")
            net_fee=_opt_fee(contracts*len(legs),-contracts*unit)
            for kind,side,k in legs:
                px=bs_price(kind,spot,k,days,vol)
                cashflow=-side*contracts*mult*px  # long pays -, short receives +
                fee=net_fee/len(legs); acct["cash"]+=cashflow-fee
                acct["options"].append({"symbol":sym,"kind":kind,"side":side,
                    "strike":round(k,4),"contracts":contracts,"expiry":expiry,
                    "entry_premium":round(px,4),"multiplier":mult})
                trades.append([when,spec["id"],f"{sym}:{kind}{k:.2f}:open",
                               round(side*contracts,4),round(px,4),
                               round(cashflow,2),round(fee,4)])
    if acct["options"]:
        note=", ".join(f"{'S' if l['side']<0 else 'L'}{l['contracts']:.2f}x{l['kind']}"
                       f"{l['strike']:.0f}" for l in acct["options"])
    return trades,options_equity(acct,spot,vol,now),note
BORROW_RATE=0.01  # 1%/yr proxy on short notional (equity/FX/crypto simulation)
def accrue_borrow(acct,prices,now):
    last=acct.get("last_borrow_ts"); acct["last_borrow_ts"]=now.isoformat(timespec="seconds")
    if not last: return 0.0
    days=max(0.0,(now-datetime.fromisoformat(last)).total_seconds()/86400)
    short_notional=sum(-q*prices[s] for s,q in acct["positions"].items() if q<0)
    cost=short_notional*BORROW_RATE*days/365
    acct["cash"]-=cost; return cost

def fetch(symbol):
    url=f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}?range=2y&interval=1d"
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    d=json.load(urllib.request.urlopen(req,timeout=25))["chart"]["result"][0]
    closes=[float(c) for c in d["indicators"]["quote"][0]["close"] if c]
    price=float(d["meta"].get("regularMarketPrice") or closes[-1])
    if len(closes)<60: raise RuntimeError(f"{symbol}: only {len(closes)} bars")
    return closes,price

def main():
    state_path=os.path.join(HERE,"state.json")
    if os.path.exists(state_path): state=json.load(open(state_path,encoding="utf-8"))
    else: state={"inception":datetime.now(timezone.utc).isoformat(),"runs":0,"accounts":{}}
    for spec in CONFIG["strategies"]:
        state["accounts"].setdefault(spec["id"],{"cash":float(spec.get("initial",INITIAL)),"positions":{}})
    hist,prices={},{}
    for s in CONFIG["symbols"]: hist[s],prices[s]=fetch(s)
    when=datetime.now(timezone.utc).isoformat(timespec="seconds")
    state["runs"]=state.get("runs",0)+1; state["last_run"]=when
    all_trades=[]; rows=[]
    now=datetime.now(timezone.utc)
    for spec in CONFIG["strategies"]:
        acct=state["accounts"][spec["id"]]; initial=float(spec.get("initial",INITIAL))
        if spec["type"].startswith("opt_"):
            trades,eq,note=run_options(spec,acct,hist,prices,when,now)
            targets={}
        else:
            accrue_borrow(acct,prices,now)
            targets=target_weights(spec,hist)
            trades=rebalance(acct,prices,targets,CONFIG["fee_bps"],when,spec["id"])
            eq=equity(acct,prices); note=None
        all_trades+=trades
        rows.append((spec,eq,acct,targets,len(trades),note))
        if trades or abs(eq-acct.get("last_equity",-1))>=0.01:
            with open(os.path.join(HERE,"ledger.csv"),"a",newline="",encoding="utf-8") as f:
                csv.writer(f).writerow([when,spec["id"],round(eq,2),round(eq/initial-1,6),state["runs"]])
        acct["last_equity"]=round(eq,2)
    json.dump(state,open(state_path,"w",encoding="utf-8"),indent=2,ensure_ascii=False)
    if all_trades:
        with open(os.path.join(HERE,"trades.csv"),"a",newline="",encoding="utf-8") as f:
            csv.writer(f).writerows(all_trades)
    rows.sort(key=lambda r:-(r[1]/float(r[0].get('initial',INITIAL))-1))  # rank by return (mixed $5k/$2k)
    lines=[f"# {CONFIG['name']}","",f"- Updated (UTC): {when} | Runs: {state['runs']} | Inception: {state['inception']}",
           f"- {len(rows)} strategies paper (long/short $5,000, options $2,000). Leader by return: **{rows[0][0]['name']} ${rows[0][1]:,.2f}**","",
           "| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |","|---|---|---|---|---|---|---|---|---|---|---|"]
    risk=analytics.summarize(os.path.join(HERE,"ledger.csv"),os.path.join(HERE,"trades.csv"),INITIAL,
        initials={s["id"]:float(s.get("initial",INITIAL)) for s in CONFIG["strategies"]})
    for i,(spec,eq,acct,targets,ntr,note) in enumerate(rows,1):
        initial=float(spec.get("initial",INITIAL))
        pos=note or (", ".join(f"{s} {targets[s]:+.0%}" for s in CONFIG["symbols"] if abs(targets.get(s,0))>=0.01) or "cash")
        r=risk.get(spec["id"],{}); exp=analytics.exposure(targets)
        lines.append(f"| {i} | {spec['name']} | ${eq:,.2f} | ${eq-initial:+,.2f} | {eq/initial-1:+.2%} | "
                     f"{r.get('max_drawdown',0):.2%} | ${r.get('fees',0):,.2f} | {exp['gross']:.0%} | "
                     f"${acct['cash']:,.2f} | {pos} | {ntr} |")
    lines+=["","Prices: "+", ".join(f"{s} {prices[s]:,.4f}" for s in CONFIG["symbols"]),"",
            "MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; "
            "Gross = target gross exposure. Risk detail: python3 analytics.py. "
            "Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; "
            "options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, "
            "no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. "
            "Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice."]
    os.makedirs(os.path.join(HERE,"reports"),exist_ok=True)
    open(os.path.join(HERE,"reports/latest.md"),"w",encoding="utf-8").write("\n".join(lines)+"\n")
    print("\n".join(lines))
def check_config():
    """Offline config sanity check: unique strategies incl. short + options."""
    ids=[s["id"] for s in CONFIG["strategies"]]
    assert len(ids)>=18 and len(set(ids))==len(ids), "need >=18 unique strategies"
    assert any(s.get("allow_short") for s in CONFIG["strategies"]), "need short strategies"
    opts=[s for s in CONFIG["strategies"] if s["type"].startswith("opt_")]
    assert len(opts)>=6 and all(float(s.get("initial",0))==2000 for s in opts), "options = $2,000 each"
    assert any("short" in s["type"] or "condor" in s["type"] for s in opts), "need short-option strategies"
    assert CONFIG["symbols"] and float(CONFIG["fee_bps"])>=0
    for s in CONFIG["strategies"]: assert s.get("name") and s.get("type")
    print(f"OK {CONFIG['name']}: {len(ids)} strategies (options $2,000), {len(CONFIG['symbols'])} symbols, "
          f"fee {CONFIG['fee_bps']}bps, allow_short={bool(CONFIG.get('allow_short'))}. Simulation only.")
if __name__=="__main__":
    if "--check" in sys.argv: check_config()
    elif "--analytics" in sys.argv:
        print(analytics.format_summary(analytics.summarize(),
              {s["id"]:s["name"] for s in CONFIG["strategies"]}))
    else: main()
