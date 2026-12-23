# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-23T01:47:17+00:00 | Runs: 6 | Inception: 2026-12-21T18:36:57.529862+00:00
- 10 strategies x $5,000 paper. Leader: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,008.29**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,008.29 | $+8.29 | +0.17% | -0.05% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 9 威科夫 Wyckoff 吸筹代理 | $5,005.84 | $+5.84 | +0.12% | -0.05% | $4.90 | 70% | $1,492.92 | UUP +35%, VNQ +35% | 1 |
| 3 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,003.99 | $+3.99 | +0.08% | -0.07% | $3.15 | 90% | $496.85 | TLT +30%, UUP +30%, VNQ +30% | 0 |
| 4 | 6 利弗莫尔 Livermore 关键点突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 5 | 7 达瓦斯 Darvas 箱体突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 6 | 3 罗杰斯 Rogers 商品周期 | $4,999.07 | $-0.93 | -0.02% | -0.02% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 7 | 8 欧奈尔 O'Neil 强势动量 | $4,999.07 | $-0.93 | -0.02% | -0.02% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 8 | 5 达利欧 Dalio 全天候风险平价代理 | $4,995.17 | $-4.83 | -0.10% | -0.13% | $3.82 | 83% | $828.00 | QQQ +13%, UUP +35%, VNQ +35% | 1 |
| 9 | 1 索罗斯 Soros 反身性趋势 | $4,972.72 | $-27.28 | -0.55% | -0.56% | $7.32 | 70% | $1,471.39 | QQQ +35%, VNQ +35% | 1 |
| 10 | 10 埃尔德 Elder 三重滤网代理 | $4,962.60 | $-37.40 | -0.75% | -0.75% | $6.09 | 35% | $3,225.27 | QQQ +35% | 1 |

Prices: SPY 728.7000, QQQ 669.1900, GLD 329.6800, TLT 79.8800, UUP 29.6800, EEM 56.6900, VNQ 96.0600, DBC 28.6500, FXE 98.7900, FXY 56.6600

MaxDD = max drawdown from peak (incl. $5,000 start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no leverage (FX 1x gross cap). Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
