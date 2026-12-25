# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-25T01:09:37+00:00 | Runs: 14 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,044.58**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,044.58 | $+44.58 | +0.89% | -0.05% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 9 威科夫 Wyckoff 吸筹代理 | $5,038.18 | $+38.18 | +0.76% | -0.05% | $10.32 | 70% | $1,510.42 | UUP +35%, VNQ +35% | 3 |
| 3 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,035.99 | $+35.99 | +0.72% | -0.07% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 4 | 5 达利欧 Dalio 全天候风险平价代理 | $5,033.76 | $+33.76 | +0.68% | -0.13% | $7.59 | 86% | $866.81 | QQQ +16%, UUP +35%, VNQ +35% | 2 |
| 5 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,006.91 | $+6.91 | +0.35% | -0.04% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 6 | 18 期权买跨式 Long Straddle $2,000 | $2,002.72 | $+2.72 | +0.14% | -0.21% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 7 | 1 索罗斯 Soros 反身性趋势 | $5,006.40 | $+6.40 | +0.13% | -0.56% | $17.15 | 70% | $1,497.57 | QQQ +35%, VNQ +35% | 2 |
| 8 | 11 做空动量多空 宏观ETF Short Momentum L/S | $5,005.65 | $+5.65 | +0.11% | -0.08% | $8.40 | 90% | $4,994.09 | QQQ +15%, UUP +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 2 |
| 9 | 8 欧奈尔 O'Neil 强势动量 | $5,003.96 | $+3.96 | +0.08% | -0.15% | $3.68 | 35% | $3,253.67 | UUP +35% | 1 |
| 10 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 11 | 3 罗杰斯 Rogers 商品周期 | $4,999.07 | $-0.93 | -0.02% | -0.13% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 12 | 6 利弗莫尔 Livermore 关键点突破 | $4,997.55 | $-2.45 | -0.05% | -0.05% | $2.45 | 0% | $4,997.55 | cash | 1 |
| 13 | 7 达瓦斯 Darvas 箱体突破 | $4,997.55 | $-2.45 | -0.05% | -0.05% | $2.45 | 0% | $4,997.55 | cash | 1 |
| 14 | 10 埃尔德 Elder 三重滤网代理 | $4,991.92 | $-8.08 | -0.16% | -0.75% | $17.54 | 70% | $1,496.56 | QQQ +35%, VNQ +35% | 3 |
| 15 | 13 期权买Call趋势 Options Long Call $2,000 | $1,995.14 | $-4.86 | -0.24% | -0.24% | $4.51 | 0% | $1,995.14 | cash | 1 |
| 16 | 17 期权铁鹰卖方 Iron Condor $2,000 | $1,995.12 | $-4.88 | -0.24% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 17 | 12 做空趋势多空 宏观ETF Short Trend L/S | $4,971.85 | $-28.15 | -0.56% | -0.69% | $3.15 | 90% | $6,796.73 | SPY -9%, QQQ -9%, GLD -9%, TLT +9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 18 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $1,988.21 | $-11.79 | -0.59% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |

Prices: SPY 740.2300, QQQ 680.8400, GLD 332.4400, TLT 79.6700, UUP 29.6800, EEM 57.1100, VNQ 98.0400, DBC 28.3000, FXE 98.8700, FXY 56.5850

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
