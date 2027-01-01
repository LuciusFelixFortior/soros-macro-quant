# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2027-01-01T00:40:48+00:00 | Runs: 41 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **14 期权买Put做空方向 Options Long Put $2,000 $2,019.68**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,019.68 | $+19.68 | +0.98% | -0.43% | $1.92 | 0% | $1,914.85 | L0.40xput731 | 0 |
| 2 | 17 期权铁鹰卖方 Iron Condor $2,000 | $2,012.61 | $+12.61 | +0.63% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 3 | 8 欧奈尔 O'Neil 强势动量 | $5,030.31 | $+30.31 | +0.61% | -0.15% | $6.13 | 35% | $3,254.07 | UUP +35% | 0 |
| 4 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $2,010.83 | $+10.83 | +0.54% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 5 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,010.02 | $+10.02 | +0.20% | -0.89% | $3.67 | 35% | $3,233.78 | UUP +35% | 0 |
| 6 | 12 做空趋势多空 宏观ETF Short Trend L/S | $5,008.93 | $+8.93 | +0.18% | -0.69% | $3.46 | 81% | $7,243.39 | SPY -9%, QQQ -9%, GLD -9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 7 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,003.41 | $+3.41 | +0.07% | -0.86% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 8 | 15 期权卖Put价差 Short Put Spread $2,000 | $1,997.24 | $-2.76 | -0.14% | -0.61% | $2.71 | 0% | $2,014.57 | S0.39xput687, L0.39xput651 | 2 |
| 9 | 3 罗杰斯 Rogers 商品周期 | $4,992.44 | $-7.56 | -0.15% | -0.43% | $3.66 | 35% | $3,216.19 | UUP +35% | 0 |
| 10 | 6 利弗莫尔 Livermore 关键点突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 11 | 7 达瓦斯 Darvas 箱体突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 12 | 9 威科夫 Wyckoff 吸筹代理 | $4,984.15 | $-15.85 | -0.32% | -1.13% | $16.91 | 35% | $3,214.66 | UUP +35% | 0 |
| 13 | 11 做空动量多空 宏观ETF Short Momentum L/S | $4,979.29 | $-20.71 | -0.41% | -0.78% | $14.69 | 90% | $4,962.84 | SPY +15%, QQQ +15%, UUP +15%, DBC -15%, FXE -15%, FXY -15% | 0 |
| 14 | 5 达利欧 Dalio 全天候风险平价代理 | $4,978.11 | $-21.89 | -0.44% | -1.15% | $12.03 | 35% | $3,201.86 | UUP +35% | 0 |
| 15 | 18 期权买跨式 Long Straddle $2,000 | $1,964.89 | $-35.11 | -1.76% | -1.96% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 16 | 1 索罗斯 Soros 反身性趋势 | $4,912.04 | $-87.96 | -1.76% | -2.05% | $25.64 | 35% | $3,175.17 | UUP +35% | 0 |
| 17 | 13 期权买Call趋势 Options Long Call $2,000 | $1,960.14 | $-39.86 | -1.99% | -1.99% | $12.68 | 0% | $1,960.14 | cash | 0 |
| 18 | 10 埃尔德 Elder 三重滤网代理 | $4,890.11 | $-109.89 | -2.20% | -2.20% | $25.73 | 0% | $4,890.11 | cash | 0 |

Prices: SPY 723.4100, QQQ 662.5200, GLD 326.8800, TLT 77.7900, UUP 30.1200, EEM 56.4200, VNQ 94.8100, DBC 28.1900, FXE 97.2900, FXY 56.2100

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
