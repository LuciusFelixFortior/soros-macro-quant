# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-29T22:08:47+00:00 | Runs: 33 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,047.73**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,047.73 | $+47.73 | +0.95% | -0.18% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,039.29 | $+39.29 | +0.79% | -0.18% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 3 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,008.80 | $+8.80 | +0.44% | -0.04% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 4 | 9 威科夫 Wyckoff 吸筹代理 | $5,020.89 | $+20.89 | +0.42% | -0.37% | $15.71 | 70% | $1,514.06 | UUP +35%, VNQ +35% | 1 |
| 5 | 5 达利欧 Dalio 全天候风险平价代理 | $5,020.43 | $+20.43 | +0.41% | -0.28% | $10.17 | 86% | $856.41 | QQQ +16%, UUP +35%, VNQ +35% | 0 |
| 6 | 8 欧奈尔 O'Neil 强势动量 | $5,018.52 | $+18.52 | +0.37% | -0.15% | $6.13 | 35% | $3,254.07 | UUP +35% | 0 |
| 7 | 17 期权铁鹰卖方 Iron Condor $2,000 | $2,007.25 | $+7.25 | +0.36% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 8 | 11 做空动量多空 宏观ETF Short Momentum L/S | $5,009.30 | $+9.30 | +0.19% | -0.13% | $12.60 | 90% | $4,983.57 | QQQ +15%, UUP +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 0 |
| 9 | 12 做空趋势多空 宏观ETF Short Trend L/S | $5,005.57 | $+5.57 | +0.11% | -0.69% | $3.46 | 81% | $7,243.58 | SPY -9%, QQQ -9%, GLD -9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 10 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 11 | 3 罗杰斯 Rogers 商品周期 | $4,998.44 | $-1.56 | -0.03% | -0.19% | $2.45 | 70% | $1,495.71 | UUP +35%, VNQ +35% | 0 |
| 12 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $1,998.45 | $-1.55 | -0.08% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 13 | 6 利弗莫尔 Livermore 关键点突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 14 | 7 达瓦斯 Darvas 箱体突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 15 | 1 索罗斯 Soros 反身性趋势 | $4,962.79 | $-37.21 | -0.74% | -1.01% | $22.04 | 70% | $1,493.95 | QQQ +35%, VNQ +35% | 0 |
| 16 | 10 埃尔德 Elder 三重滤网代理 | $4,952.46 | $-47.54 | -0.95% | -0.95% | $23.35 | 70% | $1,487.85 | QQQ +35%, VNQ +35% | 0 |
| 17 | 18 期权买跨式 Long Straddle $2,000 | $1,976.09 | $-23.91 | -1.20% | -1.40% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 18 | 13 期权买Call趋势 Options Long Call $2,000 | $1,960.14 | $-39.86 | -1.99% | -1.99% | $12.68 | 0% | $1,960.14 | cash | 0 |

Prices: SPY 736.2700, QQQ 674.7200, GLD 324.2400, TLT 79.4500, UUP 29.9200, EEM 56.7300, VNQ 97.4400, DBC 27.8000, FXE 98.1000, FXY 56.2500

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
