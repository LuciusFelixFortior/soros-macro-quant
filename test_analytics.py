import csv, os, tempfile, unittest
import analytics

class T(unittest.TestCase):
    def test_drawdown_includes_initial_peak(self):
        # 5000 -> 5100 -> 4590 (-10% from peak) -> 4800
        self.assertAlmostEqual(analytics.max_drawdown([5100,4590,4800]),-0.10,places=6)
        self.assertAlmostEqual(analytics.current_drawdown([5100,4590,4800]),4800/5100-1,places=6)
        # never above start: drawdown measured from $5,000
        self.assertAlmostEqual(analytics.max_drawdown([4900,4800]),-0.04,places=6)
    def test_equity_stats_pnl_and_steps(self):
        s=analytics.equity_stats([5000,5050,4999.5])
        self.assertEqual(s["pnl"],-0.5); self.assertEqual(s["observations"],3)
        self.assertGreater(s["best_step"],0); self.assertLess(s["worst_step"],0)
        self.assertAlmostEqual(s["positive_step_rate"],0.5)
    def test_empty_curve_is_safe(self):
        s=analytics.equity_stats([])
        self.assertEqual(s["equity"],5000.0); self.assertEqual(s["max_drawdown"],0.0)
    def test_exposure_long_short_and_concentration(self):
        e=analytics.exposure({"A":0.35,"B":0.35,"C":-0.20,"D":0.0})
        self.assertAlmostEqual(e["gross"],0.90); self.assertAlmostEqual(e["net"],0.50)
        self.assertEqual(e["positions"],3); self.assertAlmostEqual(e["max_weight"],0.35)
        self.assertGreater(e["effective_positions"],2); self.assertLess(e["effective_positions"],3)
        self.assertEqual(analytics.exposure({})["gross"],0.0)
    def test_parse_ledger_trades_and_summarize(self):
        with tempfile.TemporaryDirectory() as d:
            lp=os.path.join(d,"ledger.csv"); tp=os.path.join(d,"trades.csv")
            with open(lp,"w",newline="") as f:
                w=csv.writer(f); w.writerow(["time","strategy","equity","return","runs"])
                w.writerow(["2026-12-22T00:00:00+00:00","s1",4996.67,-0.000665,1])
                w.writerow(["2026-12-22T01:00:00+00:00","s1",5010.0,0.002,2])
            with open(tp,"w",newline="") as f:
                w=csv.writer(f); w.writerow(["time","strategy","symbol","qty","price","notional","fee"])
                w.writerow(["t","s1","AAA",1,100,1000,0.7])
                w.writerow(["t","s1","BBB",-1,50,-500,0.35])
            out=analytics.summarize(lp,tp)
            self.assertEqual(out["s1"]["pnl"],10.0)
            self.assertEqual(out["s1"]["trades"],2)
            self.assertAlmostEqual(out["s1"]["fees"],1.05)
            self.assertAlmostEqual(out["s1"]["turnover_notional"],1500.0)
            self.assertIn("s1",analytics.format_summary(out))
    def test_missing_files_are_safe(self):
        self.assertEqual(analytics.summarize("/nonexistent/ledger.csv","/nonexistent/trades.csv"),{})
if __name__=="__main__": unittest.main()
