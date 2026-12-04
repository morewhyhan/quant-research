# 官方 freqtrade 仓的 fork 图谱：三层抓取与策略清单

状态：**结项**（2026-12-05）。策略级排序清单在 [`../github-strategy-queue/report.md`](../github-strategy-queue/report.md)。

## 一、起点与目标

用户要求：从官方主仓 `freqtrade/freqtrade` 与官方策略仓 `freqtrade/freqtrade-strategies` 出发，抓 star 与 fork，沿边扩三层，把每一层的人与仓库都记录下来，最终找出「有策略、有因子」的仓库，按可复现性排序。

| 仓库 | star | fork |
| --- | ---: | ---: |
| freqtrade/freqtrade | 57,513 | 11,853 |
| freqtrade/freqtrade-strategies | 5,694 | 1,469 |

## 二、star 边不可得（先说清楚）

GitHub 目前不向未授权第三方返回 star 名单，三条路都试过：

| 方式 | 结果 |
| --- | --- |
| REST `GET /repos/{o}/{r}/stargazers` | **404** |
| GraphQL `repository.stargazers` | 200，但 `totalCount: 0`，而 `stargazerCount: 57513` |
| 网页 `https://github.com/{o}/{r}/stargazers` | **404**（带 token、换 UA、匿名都试过） |

小仓库（`jmrichardson/tuneta` 463★、`octocat/Hello-World`）同样 404，说明不是归档仓的特殊行为——**第一轮文档里「归档仓才隐藏 star」是错归因**，本轮已更正。

因此整张图只有 **fork 边**。这是数据源的硬限制，不是抓取失败。

## 三、方法

1. `crawl2.py seed`：拉两个仓的 fork 列表（13,322 个，去重后约 1.31 万人）。
2. `crawl2.py repos --layer N`：拉这些人的公开仓库（含 fork），只保留量化关键词命中的仓用于继续扩展。
3. `crawl2.py expand --layer N`：对这些量化仓再拉 fork/star，得到第 N+1 层的人。
4. `crawl2.py verify`：对每个候选仓拉 git tree（`?recursive=1`），统计 py/pine/mql/ipynb 文件与文件名特征。
5. `fetch_strat.py` / `fetch2.py`：用 GitHub contents API 拉策略候选文件正文（不走 raw.githubusercontent —— 该域名在本机长时间不可用，实测只有 3 个/分钟）。
6. `fetch_root.py` / `fetch_bt.py`：拉仓库根目录清单，再看 `user_data/backtest_results` 是否存在。
7. `score3.py`：三维打分并去重；`gen_queue.py`/JS 生成清单。

## 四、规模

| 项 | 数量 |
| --- | ---: |
| 人（去重，三层） | 35,797 |
| 仓库记录（去重） | 1,620,225 |
| 其中非 fork | 198,059 |
| 策略候选（文件特征命中） | 2,837 |
| 成功拿到源码 | 2,440 |
| 提取到策略类 | 315 → 去重 259 |
| 有 `user_data/` 的仓 | 84 |
| 真的带 `backtest_results` 的仓 | **15** |

## 五、结果与判断

- 真正「有回测记录」的只有 15 个仓，占候选的 0.5%。
- 分数最高的 6 个策略里，3 个来自同一个仓（`ACodePorter/freqtrade-future`）。
- 出现我们自己的策略副本：`14790897/freqtrade-strategy`、`skeep83/CryptoScript` 里的 `E0V1E`。
- 这个群体以个人实验、教程复刻、AI 外壳为主，**没有发现比现有 E0V1E 更强的公开策略**。

## 六、局限

- 只有 fork 边，star 群体（占关注度的大头）完全没覆盖。
- 只扩三层。
- 只对 2,837 个文件名命中关键词的仓做了代码核实；约 19.5 万个非 fork 仓未逐个看。
- 每仓只抽 3 个文件，策略类数量是下限。
- 组织账号下的仓库未枚举（只取 `type=owner`）。
- 24 个仓的 tree 请求失败未补；纯 notebook 仓（32 个）读不到实现。

## 七、脚本

全部在 `research/github-quant-graph-official/`：`crawl2.py`、`fetch_strat.py`、`fetch2.py`、`fetch_root.py`、`fetch_bt.py`、`score3.py`、`digest.py`。缓存数据在 `data/`（已 gitignore），可断点续跑。
