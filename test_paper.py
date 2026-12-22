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
    def test_ten_strategies(self):
        self.assertEqual(len(CFG["strategies"]),10)
        self.assertEqual(len({s["id"] for s in CFG["strategies"]}),10)
    def test_weights_capped(self):
        h=hist()
        for spec in CFG["strategies"]:
            w=paper.target_weights(spec,h)
            self.assertLessEqual(sum(abs(v) for v in w.values()),0.951,spec["id"])
            if not CFG.get("allow_short"):
                self.assertTrue(all(v>=0 for v in w.values()),spec["id"])
    def test_downtrend_defensive(self):
        h=hist(drift=-0.002)
        for spec in CFG["strategies"]:
            w=paper.target_weights(spec,h)
            if CFG.get("allow_short") and spec["type"] not in ("rsi_reversion","bollinger_reversion","grid"):
                self.assertLessEqual(sum(w.values()),0.01,spec["id"])
            elif CFG.get("allow_short"):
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
