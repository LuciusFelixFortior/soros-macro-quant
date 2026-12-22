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
