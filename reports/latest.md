# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-31T19:03:25+00:00 | Runs: 40 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **14 期权买Put做空方向 Options Long Put $2,000 $2,028.44**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,028.44 | $+28.44 | +1.42% | -0.10% | $1.92 | 0% | $1,914.85 | L0.40xput731 | 0 |
| 2 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $2,011.88 | $+11.88 | +0.59% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 3 | 8 欧奈尔 O'Neil 强势动量 | $5,028.84 | $+28.84 | +0.58% | -0.15% | $6.13 | 35% | $3,254.07 | UUP +35% | 0 |
| 4 | 17 期权铁鹰卖方 Iron Condor $2,000 | $2,010.94 | $+10.94 | +0.55% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 5 | 12 做空趋势多空 宏观ETF Short Trend L/S | $5,010.39 | $+10.39 | +0.21% | -0.69% | $3.46 | 81% | $7,243.41 | SPY -9%, QQQ -9%, GLD -9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 6 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,008.55 | $+8.55 | +0.17% | -0.89% | $3.67 | 35% | $3,233.78 | UUP +35% | 1 |
| 7 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,001.85 | $+1.85 | +0.04% | -0.86% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 8 | 15 期权卖Put价差 Short Put Spread $2,000 | $1,998.09 | $-1.91 | -0.10% | -0.56% | $1.85 | 0% | $1,998.09 | cash | 2 |
| 9 | 3 罗杰斯 Rogers 商品周期 | $4,990.96 | $-9.04 | -0.18% | -0.43% | $3.66 | 35% | $3,216.19 | UUP +35% | 0 |
| 10 | 6 利弗莫尔 Livermore 关键点突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 11 | 7 达瓦斯 Darvas 箱体突破 | $4,986.99 | $-13.01 | -0.26% | -0.26% | $4.89 | 0% | $4,986.99 | cash | 0 |
| 12 | 9 威科夫 Wyckoff 吸筹代理 | $4,982.68 | $-17.32 | -0.35% | -1.13% | $16.91 | 35% | $3,214.66 | UUP +35% | 1 |
| 13 | 5 达利欧 Dalio 全天候风险平价代理 | $4,976.63 | $-23.37 | -0.47% | -1.15% | $12.03 | 35% | $3,201.86 | UUP +35% | 1 |
| 14 | 11 做空动量多空 宏观ETF Short Momentum L/S | $4,970.28 | $-29.72 | -0.59% | -0.78% | $14.69 | 90% | $4,962.85 | SPY +15%, QQQ +15%, UUP +15%, DBC -15%, FXE -15%, FXY -15% | 2 |
| 15 | 18 期权买跨式 Long Straddle $2,000 | $1,968.48 | $-31.52 | -1.58% | -1.93% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 16 | 1 索罗斯 Soros 反身性趋势 | $4,910.60 | $-89.40 | -1.79% | -2.05% | $25.64 | 35% | $3,175.17 | UUP +35% | 1 |
| 17 | 13 期权买Call趋势 Options Long Call $2,000 | $1,960.14 | $-39.86 | -1.99% | -1.99% | $12.68 | 0% | $1,960.14 | cash | 0 |
| 18 | 10 埃尔德 Elder 三重滤网代理 | $4,890.11 | $-109.89 | -2.20% | -2.20% | $25.73 | 0% | $4,890.11 | cash | 1 |

Prices: SPY 720.9100, QQQ 659.6000, GLD 327.7150, TLT 77.9350, UUP 30.0950, EEM 56.2950, VNQ 94.8050, DBC 28.2500, FXE 97.3600, FXY 56.2400

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
