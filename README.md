# Soros Macro Quant 宏观趋势十派模拟盘

宏观趋势为主：索罗斯排第1，往后9位宏观/趋势派。每派独立 $5,000，跨资产轮动。

## 规则（预先写死，不临场改）
- **10 个策略，每策略独立起始 $5,000**（本库共 $50,000 模拟资金），纯模拟，不连券商/交易所、不下真单、不动真钱、无 API key。
- 标的（10 个）：SPY, QQQ, GLD, TLT, UUP, EEM, VNQ, DBC, FXE, FXY
- 跨资产 ETF 轮动代理（股/债/金/商品/美元/房产），无杠杆、无做空。
- 信号用已完成日线（无未来函数），GitHub Actions **每15分钟**跑一次（`*/15 * * * *` UTC，可能延迟几分钟）；单标的上限35%（余下现金）；目标仓位变化 ≥3% 才调仓，单边成本 7 bps 已扣。
- 记账：`state.json`（10 账户状态）、`ledger.csv`（逐策略净值流水）、`trades.csv`（逐笔成交）、`reports/latest.md`（排行榜），每次跑完自动提交回仓库。
- **谁挣钱谁当主力**：满 20 个前向交易日后净值最高者为主力，挑战者须高出 2% 才换主力；亏钱的改策略并记录原因，不改历史账。历史回测只作参考，前向净值才算数。

## 10 策略
| 策略 | 类型 | 参数 |
|---|---|---|
| 1 索罗斯 Soros 反身性趋势 | momentum | {"window": 50, "mom": 20, "top_n": 2, "gross": 0.95} |
| 2 德鲁肯米勒 Druckenmiller 集中趋势 | momentum | {"window": 50, "mom": 60, "top_n": 2, "gross": 0.95} |
| 3 罗杰斯 Rogers 商品周期 | momentum | {"window": 100, "mom": 120, "top_n": 3, "gross": 0.9} |
| 4 都铎·琼斯 Tudor Jones 趋势跟踪 | dual_ma | {"fast": 20, "slow": 100, "top_n": 4, "gross": 0.9} |
| 5 达利欧 Dalio 全天候风险平价代理 | risk_parity | {"window": 50, "gross": 0.95} |
| 6 利弗莫尔 Livermore 关键点突破 | breakout | {"window": 60, "top_n": 3, "gross": 0.9} |
| 7 达瓦斯 Darvas 箱体突破 | breakout | {"window": 40, "top_n": 3, "gross": 0.9} |
| 8 欧奈尔 O'Neil 强势动量 | momentum | {"window": 50, "mom": 90, "top_n": 3, "gross": 0.95} |
| 9 威科夫 Wyckoff 吸筹代理 | wyckoff | {"top_n": 4, "gross": 0.85} |
| 10 埃尔德 Elder 三重滤网代理 | elder | {"top_n": 4, "gross": 0.85} |

## 本地跑
```bash
python3 -m unittest test_paper -v
python3 paper.py
```
零依赖（Python 标准库），数据源 Yahoo Finance 免费日线，无需 API key。

## 上 GitHub Actions（免费）
1. 建公开仓库 `soros-macro-quant`（勾 Add README），把本目录文件推上去。
2. 仓库 Actions 页新建 workflow，把 `.github/workflows/paper.yml` 内容贴进去提交（App 无 workflows 权限，必须本人贴一次）。
3. 点 Run workflow 立刻跑第一次；之后每15分钟自动跑、自动提交账本。公开仓 Actions 免费。

## 免责
公开理念的量化近似，非命名投资人本人公式，无背书。模拟收益不代表实盘。实盘须另行明确授权。


## 今日数据快照（2026-12-22）

数据时间 2026-12-22T08:40:41+00:00（UTC，北京时间 +8 小时），前向模拟第 3 轮，每策略起始 $5,000。
下表为该时点净值/盈亏快照；实时数据以 `reports/latest.md` 与 `ledger.csv` 为准（GitHub Actions 每15分钟更新，历史账本不改）。

| 策略 | 净值 | 盈亏 | 收益 |
|---|---|---|---|
| 6 利弗莫尔 Livermore 关键点突破 | $5,000.00 | $+0.00 | +0.00% |
| 7 达瓦斯 Darvas 箱体突破 | $5,000.00 | $+0.00 | +0.00% |
| 3 罗杰斯 Rogers 商品周期 | $4,999.66 | $-0.34 | -0.01% |
| 8 欧奈尔 O'Neil 强势动量 | $4,999.66 | $-0.34 | -0.01% |
| 2 德鲁肯米勒 Druckenmiller 集中趋势 | $4,997.52 | $-2.48 | -0.05% |
| 9 威科夫 Wyckoff 吸筹代理 | $4,997.52 | $-2.48 | -0.05% |
| 5 达利欧 Dalio 全天候风险平价代理 | $4,997.06 | $-2.94 | -0.06% |
| 4 都铎·琼斯 Tudor Jones 趋势跟踪 | $4,996.64 | $-3.36 | -0.07% |
| 10 埃尔德 Elder 三重滤网代理 | $4,996.33 | $-3.67 | -0.07% |
| 1 索罗斯 Soros 反身性趋势 | $4,995.07 | $-4.93 | -0.10% |

## 风险分析（新增 analytics.py）

- `python3 analytics.py` 或 `python3 paper.py --analytics`：离线读 `ledger.csv`/`trades.csv`，输出每策略盈亏、最大回撤（峰值含 $5,000 起点）、当前回撤、每步 Sharpe/Sortino（按记账步长，不年化，避免误导）、累计费用、成交笔数。
- `python3 paper.py --check`：离线校验配置（10 策略、标的、费用），不联网、不交易。
- 排行榜 `reports/latest.md` 新增列：盈亏、最大回撤、累计费用、目标总敞口。宏观派看总敞口与跨资产分散：单标的35%上限下，集中度高说明信号只指向一类资产。
- 测试：`python3 -m unittest test_paper test_analytics -v`（零依赖，标准库）。
- 仍是纯模拟：不连券商/交易所、不下真单、无 API key；实盘不在本仓库范围内。
