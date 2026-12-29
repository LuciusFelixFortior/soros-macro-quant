# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-29T00:44:04+00:00 | Runs: 30 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,051.21**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,051.21 | $+51.21 | +1.02% | -0.05% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,042.62 | $+42.62 | +0.85% | -0.07% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 3 | 9 威科夫 Wyckoff 吸筹代理 | $5,032.48 | $+32.48 | +0.65% | -0.14% | $13.25 | 70% | $1,509.46 | UUP +35%, VNQ +35% | 0 |
| 4 | 5 达利欧 Dalio 全天候风险平价代理 | $5,030.91 | $+30.91 | +0.62% | -0.13% | $9.52 | 95% | $-69.38 | SPY +18%, QQQ +13%, UUP +32%, VNQ +31% | 1 |
| 5 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,009.27 | $+9.27 | +0.46% | -0.04% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 6 | 17 期权铁鹰卖方 Iron Condor $2,000 | $2,004.22 | $+4.22 | +0.21% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 7 | 8 欧奈尔 O'Neil 强势动量 | $5,010.26 | $+10.26 | +0.21% | -0.15% | $6.13 | 35% | $3,254.07 | UUP +35% | 0 |
| 8 | 11 做空动量多空 宏观ETF Short Momentum L/S | $5,008.90 | $+8.90 | +0.18% | -0.08% | $11.55 | 90% | $4,986.03 | SPY +15%, QQQ +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 2 |
| 9 | 3 罗杰斯 Rogers 商品周期 | $5,001.60 | $+1.60 | +0.03% | -0.13% | $2.45 | 70% | $1,495.71 | UUP +35%, VNQ +35% | 0 |
| 10 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 11 | 6 利弗莫尔 Livermore 关键点突破 | $4,997.04 | $-2.96 | -0.06% | -0.07% | $3.67 | 35% | $3,247.18 | VNQ +35% | 0 |
| 12 | 7 达瓦斯 Darvas 箱体突破 | $4,997.04 | $-2.96 | -0.06% | -0.07% | $3.67 | 35% | $3,247.18 | VNQ +35% | 0 |
| 13 | 12 做空趋势多空 宏观ETF Short Trend L/S | $4,990.84 | $-9.16 | -0.18% | -0.69% | $3.15 | 90% | $6,796.38 | SPY -9%, QQQ -9%, GLD -9%, TLT +9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |
| 14 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $1,994.95 | $-5.05 | -0.25% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 15 | 1 索罗斯 Soros 反身性趋势 | $4,984.33 | $-15.67 | -0.31% | -0.75% | $22.04 | 70% | $1,493.95 | QQQ +35%, VNQ +35% | 0 |
| 16 | 10 埃尔德 Elder 三重滤网代理 | $4,977.69 | $-22.31 | -0.45% | -0.75% | $21.90 | 85% | $745.91 | SPY +28%, QQQ +28%, VNQ +28% | 3 |
| 17 | 18 期权买跨式 Long Straddle $2,000 | $1,982.61 | $-17.39 | -0.87% | -1.13% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 18 | 13 期权买Call趋势 Options Long Call $2,000 | $1,969.82 | $-30.18 | -1.51% | -1.51% | $10.69 | 0% | $1,875.20 | L0.39xcall739 | 1 |

Prices: SPY 738.5800, QQQ 678.6700, GLD 329.0200, TLT 79.6700, UUP 29.7800, EEM 56.7700, VNQ 98.0800, DBC 28.0700, FXE 98.4900, FXY 56.2900

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
