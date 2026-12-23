# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-23T21:21:28+00:00 | Runs: 9 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,028.36**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,028.36 | $+28.36 | +0.57% | -0.05% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 9 威科夫 Wyckoff 吸筹代理 | $5,026.16 | $+26.16 | +0.52% | -0.05% | $6.13 | 35% | $3,249.77 | VNQ +35% | 0 |
| 3 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,021.39 | $+21.39 | +0.43% | -0.07% | $3.15 | 90% | $496.85 | TLT +30%, UUP +30%, VNQ +30% | 0 |
| 4 | 5 达利欧 Dalio 全天候风险平价代理 | $5,016.09 | $+16.09 | +0.32% | -0.13% | $4.86 | 86% | $664.55 | QQQ +16%, UUP +35%, VNQ +35% | 1 |
| 5 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,003.13 | $+3.13 | +0.16% | -0.04% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 6 | 3 罗杰斯 Rogers 商品周期 | $5,003.20 | $+3.20 | +0.06% | -0.03% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 7 | 8 欧奈尔 O'Neil 强势动量 | $5,003.20 | $+3.20 | +0.06% | -0.03% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 8 | 6 利弗莫尔 Livermore 关键点突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 9 | 7 达瓦斯 Darvas 箱体突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 10 | 13 期权买Call趋势 Options Long Call $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 11 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 12 | 11 做空动量多空 宏观ETF Short Momentum L/S | $4,998.21 | $-1.79 | -0.04% | -0.06% | $4.20 | 90% | $5,001.60 | QQQ +15%, UUP +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 2 |
| 13 | 18 期权买跨式 Long Straddle $2,000 | $1,998.51 | $-1.49 | -0.07% | -0.21% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 14 | 17 期权铁鹰卖方 Iron Condor $2,000 | $1,996.96 | $-3.04 | -0.15% | -0.15% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 15 | 1 索罗斯 Soros 反身性趋势 | $4,991.20 | $-8.80 | -0.18% | -0.56% | $9.77 | 70% | $1,467.46 | QQQ +35%, VNQ +35% | 1 |
| 16 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $1,993.83 | $-6.17 | -0.31% | -0.31% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 17 | 12 做空趋势多空 宏观ETF Short Trend L/S | $4,977.27 | $-22.73 | -0.45% | -0.45% | $3.15 | 90% | $6,796.83 | SPY -9%, QQQ -9%, GLD -9%, TLT +9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 18 | 10 埃尔德 Elder 三重滤网代理 | $4,970.58 | $-29.42 | -0.59% | -0.75% | $9.75 | 70% | $1,485.14 | QQQ +35%, VNQ +35% | 1 |

Prices: SPY 734.4400, QQQ 677.2600, GLD 331.3600, TLT 79.8900, UUP 29.7500, EEM 56.9400, VNQ 96.9300, DBC 28.4400, FXE 98.5100, FXY 56.5900

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
