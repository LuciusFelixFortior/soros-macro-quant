# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-30T17:34:59+00:00 | Runs: 36 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,033.34**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,033.34 | $+33.34 | +0.67% | -0.40% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 17 期权铁鹰卖方 Iron Condor $2,000 | $2,011.00 | $+11.00 | +0.55% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 3 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,025.08 | $+25.08 | +0.50% | -0.40% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 4 | 8 欧奈尔 O'Neil 强势动量 | $5,021.17 | $+21.17 | +0.42% | -0.15% | $6.13 | 35% | $3,254.07 | UUP +35% | 0 |
| 5 | 12 做空趋势多空 宏观ETF Short Trend L/S | $5,018.54 | $+18.54 | +0.37% | -0.69% | $3.46 | 81% | $7,243.51 | SPY -9%, QQQ -9%, GLD -9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 6 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,006.83 | $+6.83 | +0.34% | -0.13% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 7 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $2,004.17 | $+4.17 | +0.21% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 8 | 11 做空动量多空 宏观ETF Short Momentum L/S | $5,008.59 | $+8.59 | +0.17% | -0.13% | $12.60 | 90% | $4,983.52 | QQQ +15%, UUP +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 0 |
| 9 | 9 威科夫 Wyckoff 吸筹代理 | $5,006.84 | $+6.84 | +0.14% | -0.65% | $15.71 | 70% | $1,514.06 | UUP +35%, VNQ +35% | 0 |
| 10 | 5 达利欧 Dalio 全天候风险平价代理 | $5,003.38 | $+3.38 | +0.07% | -0.62% | $10.28 | 87% | $699.00 | QQQ +17%, UUP +35%, VNQ +35% | 1 |
| 11 | 14 期权买Put做空方向 Options Long Put $2,000 | $1,998.08 | $-1.92 | -0.10% | -0.10% | $1.92 | 0% | $1,914.85 | L0.40xput731 | 1 |
| 12 | 6 利弗莫尔 Livermore 关键点突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 13 | 7 达瓦斯 Darvas 箱体突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 14 | 3 罗杰斯 Rogers 商品周期 | $4,983.30 | $-16.70 | -0.33% | -0.43% | $3.66 | 35% | $3,216.19 | UUP +35% | 1 |
| 15 | 1 索罗斯 Soros 反身性趋势 | $4,934.53 | $-65.47 | -1.31% | -1.58% | $24.46 | 70% | $1,494.20 | UUP +35%, VNQ +35% | 2 |
| 16 | 10 埃尔德 Elder 三重滤网代理 | $4,926.62 | $-73.38 | -1.47% | -1.47% | $23.35 | 70% | $1,487.85 | QQQ +35%, VNQ +35% | 0 |
| 17 | 18 期权买跨式 Long Straddle $2,000 | $1,968.13 | $-31.87 | -1.59% | -1.80% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 18 | 13 期权买Call趋势 Options Long Call $2,000 | $1,960.14 | $-39.86 | -1.99% | -1.99% | $12.68 | 0% | $1,960.14 | cash | 0 |

Prices: SPY 731.3500, QQQ 671.1000, GLD 321.9000, TLT 79.3150, UUP 29.9650, EEM 56.4350, VNQ 96.5100, DBC 27.4350, FXE 97.8730, FXY 56.4000

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
