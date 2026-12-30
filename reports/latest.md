# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-30T22:58:39+00:00 | Runs: 37 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **17 期权铁鹰卖方 Iron Condor $2,000 $2,011.39**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17 期权铁鹰卖方 Iron Condor $2,000 | $2,011.39 | $+11.39 | +0.57% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 2 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,025.54 | $+25.54 | +0.51% | -0.56% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 3 | 8 欧奈尔 O'Neil 强势动量 | $5,020.88 | $+20.88 | +0.42% | -0.15% | $6.13 | 35% | $3,254.07 | UUP +35% | 0 |
| 4 | 12 做空趋势多空 宏观ETF Short Trend L/S | $5,017.76 | $+17.76 | +0.36% | -0.69% | $3.46 | 81% | $7,243.49 | SPY -9%, QQQ -9%, GLD -9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 5 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,017.35 | $+17.35 | +0.35% | -0.55% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 6 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,005.73 | $+5.73 | +0.29% | -0.18% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 7 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $2,005.66 | $+5.66 | +0.28% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 8 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,002.80 | $+2.80 | +0.14% | -0.10% | $1.92 | 0% | $1,914.85 | L0.40xput731 | 0 |
| 9 | 11 做空动量多空 宏观ETF Short Momentum L/S | $5,001.08 | $+1.08 | +0.02% | -0.16% | $13.65 | 90% | $4,973.27 | SPY +15%, UUP +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 2 |
| 10 | 9 威科夫 Wyckoff 吸筹代理 | $4,999.19 | $-0.81 | -0.02% | -0.80% | $15.71 | 70% | $1,514.06 | UUP +35%, VNQ +35% | 0 |
| 11 | 5 达利欧 Dalio 全天候风险平价代理 | $4,993.37 | $-6.63 | -0.13% | -0.82% | $10.83 | 70% | $1,482.78 | UUP +35%, VNQ +35% | 1 |
| 12 | 6 利弗莫尔 Livermore 关键点突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 13 | 7 达瓦斯 Darvas 箱体突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 14 | 3 罗杰斯 Rogers 商品周期 | $4,983.00 | $-17.00 | -0.34% | -0.43% | $3.66 | 35% | $3,216.19 | UUP +35% | 0 |
| 15 | 1 索罗斯 Soros 反身性趋势 | $4,926.97 | $-73.03 | -1.46% | -1.73% | $24.46 | 70% | $1,494.20 | UUP +35%, VNQ +35% | 0 |
| 16 | 18 期权买跨式 Long Straddle $2,000 | $1,967.33 | $-32.67 | -1.63% | -1.84% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 17 | 10 埃尔德 Elder 三重滤网代理 | $4,914.35 | $-85.65 | -1.71% | -1.71% | $24.55 | 35% | $3,203.27 | VNQ +35% | 1 |
| 18 | 13 期权买Call趋势 Options Long Call $2,000 | $1,960.14 | $-39.86 | -1.99% | -1.99% | $12.68 | 0% | $1,960.14 | cash | 0 |

Prices: SPY 729.6100, QQQ 669.6300, GLD 322.2300, TLT 79.1700, UUP 29.9600, EEM 56.3700, VNQ 96.1000, DBC 27.5100, FXE 97.8100, FXY 56.4000

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
