# 研究目录

一项研究一行。要往下读，从这个表点进报告；报告里再点进实验。

| 研究问题 | 状态 | 报告 |
| --- | --- | --- |
| **历史：E0V1E 从 V1 到 V21**（2026-06 至 09） | 已归档 | [report.md](legacy-e0v1e/report.md) |
| V26 盈利与亏损入场信号能否分离 | 研究中 | [report.md](v26-signal-separation/report.md) |
| V26 高收益回测与实盘差距 | 计划 | [report.md](v26-backtest-live-gap/report.md) |
| 真突破与慢性大亏能否提前识别 | 结项 | [report.md](breakout-false-filter/report.md) |
| 固定仓位基准：固定＋恢复 vs 固定＋无恢复 | 研究中 | [report.md](fixed-stake-baseline/report.md) |
| **提高收益的结构性杠杆：N／f／μ／σ 四类假设** | 研究中 | [report.md](profit-levers/report.md) |
| 跨交易所差异与回测可靠性 | 结项 | [report.md](cross-exchange-variance/report.md) |
| **V26 到底有没有边缘（信号级回测，OKX-only，全池）** | 结项（边缘存在但很薄） | [report.md](signal-level/report.md) |
| **坏信号能不能提前筛掉（入场分层 / 盘中止盈 / 尾部预测）** | 结项（组合层三条路都不成立） | [report.md](entry-filter/report.md) |
| 实盘 vs 回测（2026-10 动态版） | 记录 | [report.md](live-v26-dynamic-2026/report.md) |
| 期现套利（现货多 + 永续空）实际 PF 与收益率 | 结项 | [report.md](arbitrage-carry/report.md) |
| **无地板 20% vs 40% 仓位（2026 对照 + 币池隔离）** | 结项（已被下一行取代） | [report.md](frac-2026/report.md) |
| **稳态仓位定 12% + 币池实时取成交量** | 结项（f=12%，无地板） | [report.md](steady-sizing/report.md) |
| **最终定版：固定 200 USDT + 每月滚动币池** | 结项（定版，2025–2026 两年 +197.8%） | [report.md](fixed-stake-20/report.md) |
| 定版的服务器部署（照做即可） | 手册 | [deploy.md](fixed-stake-20/deploy.md) |
| 币安 2025：同一套定版、每月滚动前 200 | 结项（+54.8%，回撤 −51.3%，明显劣于 OKX） | [report.md](binance-monthly-2025/report.md) |
| **逐币 K 线比较：两边差在哪（14 币抽样 + 反事实）** | 结项（差异全在名单，不在数据） | [report.md](cross-exchange-kline/report.md) |
| **什么样的币能赚钱（13 个事前特征 + 逐笔分桶 + 名单宽度）** | 结项（挑不出来：差异不持久、被噪声吃掉） | [report.md](coin-quality/report.md) |
| **币安全历史 2020–2026（每月滚动前 200、固定 200）** | 结项（+307%，但收益全在 2020–2021） | [report.md](binance-full-history/report.md) |
| **通用性：换哪一批 200 个币都能赚（按成交额切批的币安测试）** | 计划（口径已定，回测未跑） | [report.md](universality/report.md) |
| **GitHub 量化圈子图谱（从 davidzr/freqtrade-strategies 三层追踪）** | 第一轮完成（884 人 / 1,271 个量化仓库） | [report.md](github-quant-graph/report.md) |
| **GitHub 官方仓 fork 图谱（freqtrade 两个官方仓三层）** | 结项（35,797 人 / 采集过程） | [report.md](github-quant-graph-official/report.md) |
| **GitHub 公开策略全量清单（318,913 仓 AST 扫描）** | 结项（1,813 个唯一策略实现 / 298 仓 / 附 fetch_ready.sh） | [strategies.md](github-quant-graph-official/strategies.md) |
| **GitHub 策略清单（两轮合并、按可复现性排序）** | 结项（259 行策略级清单） | [report.md](github-strategy-queue/report.md) |

新建研究用 [TEMPLATE.md](TEMPLATE.md)，有实际实验时填 [EXPERIMENT_TEMPLATE.md](EXPERIMENT_TEMPLATE.md)，命令见[使用说明](../仓库使用说明.md)。
