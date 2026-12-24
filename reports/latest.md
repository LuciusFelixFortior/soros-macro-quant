# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-24T07:56:13+00:00 | Runs: 11 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,028.36**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,028.36 | $+28.36 | +0.57% | -0.05% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 9 威科夫 Wyckoff 吸筹代理 | $5,024.93 | $+24.93 | +0.50% | -0.05% | $7.36 | 70% | $1,489.38 | UUP +35%, VNQ +35% | 1 |
| 3 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,020.00 | $+20.00 | +0.40% | -0.07% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 3 |
| 4 | 5 达利欧 Dalio 全天候风险平价代理 | $5,014.96 | $+14.96 | +0.30% | -0.13% | $5.99 | 86% | $689.69 | QQQ +16%, UUP +35%, VNQ +35% | 1 |
| 5 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,003.24 | $+3.24 | +0.16% | -0.04% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 6 | 3 罗杰斯 Rogers 商品周期 | $5,003.20 | $+3.20 | +0.06% | -0.03% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 7 | 8 欧奈尔 O'Neil 强势动量 | $5,003.20 | $+3.20 | +0.06% | -0.03% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 8 | 6 利弗莫尔 Livermore 关键点突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 9 | 7 达瓦斯 Darvas 箱体突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 10 | 13 期权买Call趋势 Options Long Call $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 11 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 12 | 11 做空动量多空 宏观ETF Short Momentum L/S | $4,996.09 | $-3.91 | -0.08% | -0.08% | $6.30 | 90% | $4,999.79 | QQQ +15%, UUP +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 2 |
| 13 | 18 期权买跨式 Long Straddle $2,000 | $1,997.86 | $-2.14 | -0.11% | -0.21% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 14 | 17 期权铁鹰卖方 Iron Condor $2,000 | $1,997.26 | $-2.74 | -0.14% | -0.15% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 15 | 1 索罗斯 Soros 反身性趋势 | $4,988.75 | $-11.25 | -0.22% | -0.56% | $12.21 | 70% | $1,465.87 | QQQ +35%, VNQ +35% | 1 |
| 16 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $1,994.02 | $-5.98 | -0.30% | -0.31% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 17 | 12 做空趋势多空 宏观ETF Short Trend L/S | $4,977.30 | $-22.70 | -0.45% | -0.45% | $3.15 | 90% | $6,796.79 | SPY -9%, QQQ -9%, GLD -9%, TLT +9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 18 | 10 埃尔德 Elder 三重滤网代理 | $4,965.71 | $-34.29 | -0.69% | -0.75% | $14.62 | 70% | $1,488.01 | QQQ +35%, VNQ +35% | 2 |

Prices: SPY 734.4400, QQQ 677.2600, GLD 331.3100, TLT 79.8900, UUP 29.7500, EEM 56.9400, VNQ 96.9300, DBC 28.4400, FXE 98.5100, FXY 56.5900

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
