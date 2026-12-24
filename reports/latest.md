# Soros Macro Quant 宏观趋势十派模拟盘

- Updated (UTC): 2026-12-24T15:35:44+00:00 | Runs: 12 | Inception: 2026-12-21T18:36:57.529862+00:00
- 18 strategies paper (long/short $5,000, options $2,000). Leader by return: **2 德鲁肯米勒 Druckenmiller 集中趋势 $5,036.18**

| # | Strategy | Equity | P&L | Return | MaxDD | Fees paid | Gross | Cash | Positions | Trades this run |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 德鲁肯米勒 Druckenmiller 集中趋势 | $5,036.18 | $+36.18 | +0.72% | -0.05% | $2.45 | 70% | $1,497.55 | UUP +35%, VNQ +35% | 0 |
| 2 | 9 威科夫 Wyckoff 吸筹代理 | $5,032.73 | $+32.73 | +0.65% | -0.05% | $7.36 | 70% | $1,489.38 | UUP +35%, VNQ +35% | 0 |
| 3 | 5 达利欧 Dalio 全天候风险平价代理 | $5,028.51 | $+28.51 | +0.57% | -0.13% | $6.85 | 95% | $115.62 | SPY +18%, QQQ +13%, UUP +32%, VNQ +32% | 3 |
| 4 | 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $5,027.67 | $+27.67 | +0.55% | -0.07% | $4.54 | 70% | $1,505.03 | UUP +35%, VNQ +35% | 0 |
| 5 | 15 期权卖Put价差 Short Put Spread $2,000 | $2,006.48 | $+6.48 | +0.32% | -0.04% | $0.89 | 0% | $2,017.69 | S0.40xput692, L0.40xput656 | 0 |
| 6 | 1 索罗斯 Soros 反身性趋势 | $5,013.62 | $+13.62 | +0.27% | -0.56% | $14.69 | 70% | $1,496.97 | SPY +35%, QQQ +35% | 2 |
| 7 | 18 期权买跨式 Long Straddle $2,000 | $2,004.15 | $+4.15 | +0.21% | -0.21% | $4.24 | 0% | $1,809.93 | L0.40xcall729, L0.40xput729 | 0 |
| 8 | 11 做空动量多空 宏观ETF Short Momentum L/S | $5,003.54 | $+3.54 | +0.07% | -0.08% | $7.35 | 90% | $4,995.26 | SPY +15%, QQQ +15%, VNQ +15%, DBC -15%, FXE -15%, FXY -15% | 2 |
| 9 | 6 利弗莫尔 Livermore 关键点突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 10 | 7 达瓦斯 Darvas 箱体突破 | $5,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $5,000.00 | cash | 0 |
| 11 | 14 期权买Put做空方向 Options Long Put $2,000 | $2,000.00 | $+0.00 | +0.00% | 0.00% | $0.00 | 0% | $2,000.00 | cash | 0 |
| 12 | 3 罗杰斯 Rogers 商品周期 | $4,998.19 | $-1.81 | -0.04% | -0.13% | $1.23 | 35% | $3,248.78 | UUP +35% | 0 |
| 13 | 8 欧奈尔 O'Neil 强势动量 | $4,996.96 | $-3.04 | -0.06% | -0.15% | $2.45 | 70% | $1,498.19 | UUP +35%, VNQ +35% | 1 |
| 14 | 13 期权买Call趋势 Options Long Call $2,000 | $1,997.74 | $-2.26 | -0.11% | -0.11% | $2.26 | 0% | $1,897.71 | L0.40xcall740 | 1 |
| 15 | 10 埃尔德 Elder 三重滤网代理 | $4,991.26 | $-8.74 | -0.17% | -0.75% | $16.09 | 85% | $747.94 | SPY +28%, QQQ +28%, VNQ +28% | 3 |
| 16 | 17 期权铁鹰卖方 Iron Condor $2,000 | $1,994.49 | $-5.51 | -0.28% | -0.28% | $1.88 | 0% | $2,040.36 | S0.40xput692, L0.40xput656, S0.40xcall765, L0.40xcall802 | 0 |
| 17 | 16 期权卖Call价差做空 Short Call Spread $2,000 | $1,988.01 | $-11.99 | -0.60% | -0.60% | $0.99 | 0% | $2,022.66 | S0.40xcall765, L0.40xcall802 | 0 |
| 18 | 12 做空趋势多空 宏观ETF Short Trend L/S | $4,965.26 | $-34.74 | -0.69% | -0.69% | $3.15 | 90% | $6,796.76 | SPY -9%, QQQ -9%, GLD -9%, TLT +9%, UUP +9%, EEM -9%, VNQ +9%, DBC -9%, FXE -9%, FXY -9% | 0 |

Prices: SPY 740.0100, QQQ 682.8900, GLD 333.3600, TLT 79.7700, UUP 29.6650, EEM 57.2750, VNQ 97.6300, DBC 28.3850, FXE 98.8600, FXY 56.5750

MaxDD = max drawdown from peak (incl. start); Fees paid = cumulative simulated costs; Gross = target gross exposure. Risk detail: python3 analytics.py. Pure paper simulation. No real orders, no API key. Shorts capped, 1%/yr borrow proxy; options are synthetic Black-Scholes (realized vol, fractional contracts, defined-risk short spreads only, no naked short options). Live shorting gate remains IBKR margin equity >= $2,000 + explicit authorization. Costs deducted. Price-based proxies of public ideas, not the named investors' formulas, no endorsement. Not investment advice.
