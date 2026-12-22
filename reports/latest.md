# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-22T16:13:54+00:00 | Runs: 4 | Inception: 2026-12-21T18:36:57.529862+00:00
- 10 strategies x $5,000 paper. Leader: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,006.37**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,006.37 | $+6.37 | +0.13% | -0.05% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 9 威科夫 Wyckoff 吸筹代理 | $5,005.14 | $+5.14 | +0.10% | -0.05% | $3.68 | 35% | $3,246.62 | VNQ +35% | 1 |
| 3 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,003.09 | $+3.09 | +0.06% | -0.07% | $3.15 | 90% | $496.85 | TLT +30%, UUP +30%, VNQ +30% | 0 |
| 4 | 6 利弗莫尔 Livermore 关键点突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 5 | 7 达瓦斯 Darvas 箱体突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 6 | 3 罗杰斯 Rogers 商品周期 | $4,999.07 | $-0.93 | -0.02% | -0.02% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 7 | 8 欧奈尔 O'Neil 强势动量 | $4,999.07 | $-0.93 | -0.02% | -0.02% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 8 | 5 达利欧 Dalio 全天候风险平价代理 | $4,993.71 | $-6.29 | -0.13% | -0.13% | $3.36 | 70% | $1,484.89 | UUP +35%, VNQ +35% | 1 |
| 9 | 1 索罗斯 Soros 反身性趋势 | $4,972.01 | $-27.99 | -0.56% | -0.56% | $6.10 | 35% | $3,213.49 | VNQ +35% | 1 |
| 10 | 10 埃尔德 Elder 三重滤网代理 | $4,963.82 | $-36.18 | -0.72% | -0.72% | $4.88 | 0% | $4,963.82 | cash | 1 |

Prices: SPY 726.7400, QQQ 665.8600, GLD 329.8600, TLT 79.9200, UUP 29.6800, EEM 56.4150, VNQ 95.9550, DBC 28.7100, FXE 98.7650, FXY 56.6800

MaxDD = max drawdown from peak (incl. $5,000 start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no leverage (FX 1x gross cap). Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
