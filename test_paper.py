import json, os, unittest
import paper
HERE=os.path.dirname(os.path.abspath(__file__))
CFG=json.load(open(os.path.join(HERE,"config.json"),encoding="utf-8"))
def hist(n=260,drift=0.001):
    out={}
    for j,s in enumerate(CFG["symbols"]):
        base=100+j*10; out[s]=[base*((1+drift)**i)*(1+0.01*((i%7)-3)/3) for i in range(n)]
    return out
class T(unittest.TestCase):
    def test_strategies(self):
        self.assertGreaterEqual(len(CFG["strategies"]),18)
        self.assertEqual(len({s["id"] for s in CFG["strategies"]}),len(CFG["strategies"]))
        opts=[s for s in CFG["strategies"] if s["type"].startswith("opt_")]
        self.assertGreaterEqual(len(opts),6)
        self.assertTrue(all(s["initial"]==2000 for s in opts))
        self.assertTrue(any(s.get("allow_short") for s in CFG["strategies"]))
    def test_weights_capped(self):
        h=hist()
        for spec in CFG["strategies"]:
            if spec["type"].startswith("opt_"): continue
            w=paper.target_weights(spec,h)
            self.assertLessEqual(sum(abs(v) for v in w.values()),0.951,spec["id"])
            if not spec.get("allow_short",CFG.get("allow_short")):
                self.assertTrue(all(v>=0 for v in w.values()),spec["id"])
    def test_downtrend_defensive(self):
        h=hist(drift=-0.002)
        for spec in CFG["strategies"]:
            if spec["type"].startswith("opt_"): continue
            w=paper.target_weights(spec,h)
            if spec.get("allow_short",CFG.get("allow_short")) and spec["type"] not in ("rsi_reversion","bollinger_reversion","grid"):
                self.assertLessEqual(sum(w.values()),0.01,spec["id"])
            elif spec.get("allow_short",CFG.get("allow_short")):
                pass  # mean-reversion longs into weakness by design
            elif spec["type"] not in ("discount","rsi_reversion","bollinger_reversion","grid","dca"):
                self.assertLess(sum(w.values()),0.5,spec["id"])
    def test_rebalance_5000(self):
        h=hist(); prices={s:h[s][-1] for s in h}
        acct={"cash":5000.0,"positions":{}}
        w=paper.target_weights(CFG["strategies"][0],h)
        trades=paper.rebalance(acct,prices,w,CFG["fee_bps"],"2026-12-22T00:00:00+00:00",CFG["strategies"][0]["id"])
        self.assertLessEqual(paper.equity(acct,prices),5000.0)
        self.assertGreater(paper.equity(acct,prices),4950.0)
        # second identical rebalance: inside band, no churn
        self.assertEqual(paper.rebalance(acct,prices,w,CFG["fee_bps"],"t",CFG["strategies"][0]["id"]),[])
if __name__=="__main__": unittest.main()

class OptionsT(unittest.TestCase):
    def test_bs_and_defined_risk(self):
        self.assertGreater(paper.bs_price("call",100,100,30,0.2),0)
        self.assertEqual(paper.bs_price("put",90,100,0,0.2),10)
        from datetime import datetime,timezone
        h=hist(); prices={s:h[s][-1] for s in h}; now=datetime(2026,12,23,tzinfo=timezone.utc)
        for spec in CFG["strategies"]:
            if not spec["type"].startswith("opt_"): continue
            acct={"cash":2000.0,"positions":{},"options":[]}
            trades,eq,note=paper.run_options(spec,acct,h,prices,"2026-12-23T00:00:00+00:00",now)
            self.assertGreater(eq,1500,spec["id"])  # fees only on day one
            self.assertLessEqual(eq,2100,spec["id"])
            for leg in acct["options"]:
                if leg["side"]<0:  # short leg must have a long wing (defined risk)
                    self.assertTrue(any(l["side"]>0 and l["kind"]==leg["kind"]
                                        for l in acct["options"]),spec["id"])
    def test_short_weights_negative(self):
        h=hist(drift=-0.002); found=False
        for spec in CFG["strategies"]:
            if spec.get("allow_short") and not spec["type"].startswith("opt_"):
                w=paper.target_weights(spec,h)
                if any(v<0 for v in w.values()): found=True
        self.assertTrue(found)
