#!/usr/bin/env python3
"""Build report.md for the official freqtrade crawl (crawl2.py)."""
import json, os, re, collections

ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, "data")

def raw(name):
    p = os.path.join(D, name)
    out = []
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except Exception:
                    pass
    return out

def m(name, key="_key"):
    d = {}
    for r in raw(name):
        d[r.get(key)] = r
    return d

users = m("users.jsonl")
repos = m("repos.jsonl")
trees = m("trees.jsonl")
code = m("code.jsonl")
readme = m("readme.jsonl")
edges = m("edges.jsonl")

QUANT = re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrage|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?|pinescript|pine script", re.I)
def txt(r):
    return " ".join([r.get("full_name", ""), r.get("desc") or "", " ".join(r.get("topics") or [])])
def quantish(r):
    return bool(QUANT.search(txt(r)))

nofork = {k: v for k, v in repos.items() if not v.get("fork")}
qcore = {k: v for k, v in nofork.items() if quantish(v)}

strat = [fn for fn, t in trees.items() if (code.get(fn) or {}).get("is_strategy")]
pine = [fn for fn, t in trees.items() if (t.get("npine") or 0) > 0 and re.search(r"strateg", txt(repos.get(fn) or {}), re.I)]
mql = [fn for fn, t in trees.items() if (t.get("nmql") or 0) > 0 and re.search(r"strateg", txt(repos.get(fn) or {}), re.I)]
facs = [fn for fn, t in trees.items() if (t.get("factor_files") or []) and (t.get("npy") or 0) > 0]
facs += [fn for fn in code if (code[fn] or {}).get("has_factor") and fn not in facs]
facs = [fn for fn in facs if fn in trees]
strat_set = sorted(set(strat) | set(pine) | set(mql))

L = []
w = L.append
w("# GitHub 量化图谱（官方轮）：从 freqtrade 主仓与官方策略仓出发的三层追踪")
w("")
w("由 gen_md2.py 从 data/*.jsonl 生成。与上一份（从 davidzr 归档仓的 fork 出发）独立，互不覆盖。")
w("")
w("## 一、起点")
w("")
w("- [freqtrade/freqtrade](https://github.com/freqtrade/freqtrade)：57,513 star、11,853 fork（未归档）")
w("- [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies)：5,694 star、1,469 fork")
w("- 第 1 层 = 两个仓的 **fork 者**（合计 13,322 条，去重后见下表）；之后每一层记录人和仓库，边 = fork。")
w("")
w("### 为什么没有 star（重要，先读这一段）")
w("")
w("GitHub 目前**不公开任何仓库的 star 名单**，三条路都试过并全部失败：")
w("")
w("| 路径 | 结果 |")
w("| --- | --- |")
w("| REST `GET /repos/{owner}/{repo}/stargazers` | 404（freqtrade 两个仓、tuneta 463★、octocat/Hello-World 全部 404） |")
w("| GraphQL `repository.stargazers` | 200，但 `totalCount: 0`，同一个查询里 `stargazerCount: 57513` |")
w("| 网页 `https://github.com/{owner}/{repo}/stargazers` | 404（匿名 / 带浏览器 UA / 带 token 都一样），仓库首页 200 |")
w("")
w("因此本轮只有 fork 一个入口。上一份文档（`github-quant-graph/report.md`）把原因写成“归档仓才隐藏 star”，**是错的**；那一份里 884 人的来源全是 `fork:*`，没有一条 star 边。")
w("")
w("## 二、规模")
w("")
w("| 层级 | 人数 | 全部仓库 | 去 fork | 量化相关 | 已核实代码 |")
w("| --- | ---: | ---: | ---: | ---: | ---: |")
tot_repo = tot_nf = tot_q = tot_v = 0
for k in (1, 2, 3):
    pl = [u for u in users.values() if u.get("layer") == k]
    rl = [r for r in repos.values() if r.get("layer") == k]
    nf = [r for r in rl if not r.get("fork")]
    qn = [r for r in nf if quantish(r)]
    vn = [r for r in qn if r["full_name"] in trees]
    tot_repo += len(rl); tot_nf += len(nf); tot_q += len(qn); tot_v += len(vn)
    w("| 第 %d 层 | %d | %d | %d | %d | %d |" % (k, len(pl), len(rl), len(nf), len(qn), len(vn)))
w("| **合计** | **%d** | **%d** | **%d** | **%d** | **%d** |" % (len(users), tot_repo, tot_nf, tot_q, tot_v))
w("")
w("- 展开过 star/fork 名单的仓库：**%d** 个；README 已克隆 **%d** 个（readmes/<owner>__<repo>/README.md）。" % (len(edges), sum(1 for v in readme.values() if v.get("file"))))
w("")
w("## 三、策略与因子")
w("")
w("判定看代码：git tree 拉文件列表 + 抓最多 3 个 .py 原文，命中 IStrategy / populate_indicators / populate_entry_trend / populate_exit_trend 记为策略；因子按文件名（factor/alpha/alphalens/alpha101/worldquant）与代码关键词。")
w("")
w("| 类别 | 数量 |")
w("| --- | ---: |")
w("| 有策略代码的仓库 | **%d** |" % len(strat_set))
w("| 其中 freqtrade 风格（.py） | %d |" % len(strat))
w("| Pine 策略 | %d |" % len(pine))
w("| MQL 策略 | %d |" % len(mql))
w("| 策略 .py 文件（截断计数） | %d |" % sum(len([f for f in (trees.get(fn) or {}).get("py") or [] if re.search(r"strateg", f, re.I)]) for fn in strat_set))
w("| 有因子代码的仓库 | **%d** |" % len(facs))
w("")
w("### 策略仓库（按 star）")
w("")
w("| 仓库 | star | 策略 py | Pine | MQL | 一句话 |")
w("| --- | ---: | ---: | ---: | ---: | --- |")
rows = []
for fn in strat_set:
    r = repos.get(fn) or {}
    t = trees.get(fn) or {}
    rows.append((r.get("stars") or 0, fn, len([f for f in (t.get("py") or []) if re.search(r"strateg", f, re.I)]),
                 t.get("npine") or 0, t.get("nmql") or 0, (r.get("desc") or "").replace("|", "/")[:80]))
rows.sort(reverse=True)
for st, fn, npy, npn, nmq, ds in rows:
    w("| [%s](https://github.com/%s) | %d | %d | %d | %d | %s |" % (fn, fn, st, npy, npn, nmq, ds))
w("")
w("### 因子仓库（按 star）")
w("")
w("| 仓库 | star | 因子文件示例 | 一句话 |")
w("| --- | ---: | --- | --- |")
rows = []
for fn in facs:
    r = repos.get(fn) or {}
    t = trees.get(fn) or {}
    rows.append((r.get("stars") or 0, fn, (t.get("factor_files") or [])[:2], (r.get("desc") or "").replace("|", "/")[:80]))
rows.sort(reverse=True)
for st, fn, ff, ds in rows[:400]:
    w("| [%s](https://github.com/%s) | %d | %s | %s |" % (fn, fn, st, ", ".join(os.path.basename(x) for x in ff) or "-", ds))
w("")
w("## 四、人")
w("")
by_owner = collections.defaultdict(list)
for r in qcore.values():
    by_owner[r.get("owner")].append(r)
for k in (1, 2, 3):
    pl = [u for u in users.values() if u.get("layer") == k]
    pl.sort(key=lambda u: -sum((r.get("stars") or 0) for r in by_owner.get(u["login"], [])))
    w("### 第 %d 层：%d 人（按名下量化仓 star 合计前 80）" % (k, len(pl)))
    w("")
    w("| 账号 | 量化仓 | star 合计 | 代表作 |")
    w("| --- | ---: | ---: | --- |")
    for u in pl[:80]:
        mine = sorted(by_owner.get(u["login"], []), key=lambda r: -(r.get("stars") or 0))
        top = ("%s ★%s" % (mine[0]["full_name"], mine[0].get("stars"))) if mine else "-"
        w("| [%s](https://github.com/%s) | %d | %d | %s |" % (u["login"], u["login"], len(mine), sum((r.get("stars") or 0) for r in mine), top))
    w("")
w("## 五、待补")
w("")
w("- star 名单全局不可读，所以本图只有 fork 边（star 数只作为仓库的排序指标，拿不到具体是谁点的）。")
w("- 第 2、3 层只对“量化相关且 star>=2”的仓库继续展开 fork（控制请求量），其余只留元数据。")
w("- 组织仓库（org repos）未枚举：用的是 /users/{login}/repos?type=owner。")
w("- 判定只看最多 3 个 .py，notebook 里的策略/因子可能漏判。")
w("- 网络抖动导致个别仓库 tree 或 README 缺失，重跑对应 stage 可补齐（全部断点续跑）。")
w("")
open(os.path.join(ROOT, "report.md"), "w").write("\n".join(L))
print("report.md:", len(L), "lines |", len(users), "users |", len(repos), "repos |", len(strat_set), "strategy |", len(facs), "factor")
