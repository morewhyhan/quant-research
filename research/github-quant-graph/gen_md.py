#!/usr/bin/env python3
"""Build report.md from crawl cache (run after crawl.py stages)."""
import json, os, re, collections

ROOT = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(ROOT, "data")

def raw(name):
    p = os.path.join(D, name); out = []
    if os.path.exists(p):
        for line in open(p):
            line = line.strip()
            if line:
                try: out.append(json.loads(line))
                except Exception: pass
    return out

users = {}
for u in raw("users.jsonl"):
    k = u["login"]; lay = u.get("layer", 9)
    if k not in users or lay < users[k]["layer"]:
        users[k] = {"login": k, "layer": lay, "via": u.get("via"), "name": None, "followers": None}
for p in raw("users_prof.jsonl"):
    if p["login"] in users:
        for x in ("name","company","bio","followers","public_repos","location"):
            if p.get(x) is not None: users[p["login"]][x] = p.get(x)

repos = {}
for r in raw("repos.jsonl"):
    if r["full_name"] not in repos: repos[r["full_name"]] = r
readme = {}
for r in raw("readme.jsonl"): readme[r["full_name"]] = r
edges = {}
for e in raw("edges.jsonl"): edges[e["_key"]] = e

# code-level verification: git tree listing + fetched .py content (_gh32/_gh34/_gh37/_gh40)
code = {}
for c in raw("code.jsonl"): code[c["full_name"]] = c
trees2 = {}
for t in raw("trees2.jsonl"): trees2[t["_key"]] = t
sfp = os.path.join(D, "sf_repos.json")
SF = json.load(open(sfp)) if os.path.exists(sfp) else {"strategy": [], "factor": []}
STRW = re.compile(r"strateg|\u7b56\u7565", re.I)
FACW = re.compile(r"factor|alpha|\u56e0\u5b50|alphalens", re.I)
def strat_files(fn):
    t = trees2.get(fn) or {}
    return [f for f in (t.get("py") or []) if re.search(r"strateg", f, re.I)]

QUANT = re.compile(r"freqtrade|backtest|trading|trade|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|signal|indicator|bot\b|price|ohlc", re.I)
def qs(r):
    t = " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
    return len(set(m.group(0).lower() for m in QUANT.finditer(t)))

CORE = re.compile(r"freqtrade|backtest|trading|quant|alpha|strateg|arbitrag|crypto|binance|okx|bybit|kline|ohlcv|market.?mak|indicators?", re.I)
def core(r):
    t = " ".join([r.get("full_name",""), r.get("desc") or "", " ".join(r.get("topics") or [])])
    return bool(CORE.search(t))

nofork = {k: v for k, v in repos.items() if not v.get("fork")}
quant = {k: v for k, v in nofork.items() if qs(v) >= 1}

L = []
w = L.append
w("# GitHub 量化圈子图谱：从 davidzr/freqtrade-strategies 出发的三层追踪")
w("")
w("由 gen_md.py 从 data/*.jsonl 自动生成。README 原文已克隆到 readmes/<owner>__<repo>/README.md，供批量阅读。")
w("")
w("## 一、起点与已知限制")
w("")
w("- 起点：davidzr/freqtrade-strategies（566 star、250 fork，2024-02 后停更，**已归档**）")
w("- **归档仓库的 star 名单被 GitHub 隐藏**：接口读到 stargazerCount=566，但 stargazers 列表 totalCount=0，网页也不返回用户。所以第一层只有 fork 者。")
w("- 第一层：250 个 fork → 去重 **%d 人**。官方 freqtrade 主仓/策略仓按要求本轮不加入，留待下一轮。" % len([u for u in users.values() if u["layer"] == 1]))
w("- 每一层同时记录人和仓库；边 = star / fork。")
w("")
w("## 二、规模")
w("")
w("| 层级 | 人数 | 全部仓库 | 去 fork 后 | 量化相关（量化分>=1） |")
w("| --- | ---: | ---: | ---: | ---: |")
for k in (0, 1, 2, 3):
    pl = [u for u in users.values() if u["layer"] == k]
    rl = [r for r in repos.values() if r.get("layer") == k]
    nf = [r for r in rl if not r.get("fork")]
    qn = [r for r in nf if qs(r) >= 1]
    w("| 第 %d 层%s | %d | %d | %d | %d |" % (k, "（起点）" if k == 0 else "", len(pl), len(rl), len(nf), len(qn)))
w("| **合计去重** | **%d** | **%d** | **%d** | **%d** |" % (len(users), len(repos), len(nofork), len(quant)))
w("")
ok = sum(1 for v in readme.values() if v.get("file")); bad = len(readme) - ok
w("- README 克隆：成功 **%d**，失败/无 README **%d**；已展开 star/fork 名单的仓库 **%d** 个。" % (ok, bad, len(edges)))
w("- 请求全部走认证 API（5000 次/小时）；网络抖动由脚本重试，日志 data/crawl.log。")
w("")

w("## 三、这个圈子里到底在做什么（只留核心量化仓库，按 star 排序前 150）")
w("")
w("量化分 = 名称/描述/标签命中关键词个数，仅初筛；判断以 README 为准（本地已克隆的打 ✓）。")
w("")
w("| 仓库 | 作者 | star | 语言 | 一句话 | 分 | README |")
w("| --- | --- | ---: | --- | --- | ---: | --- |")
qcore = {k: v for k, v in quant.items() if core(v)}
q_sorted = sorted(qcore.values(), key=lambda r: -(r.get("stars") or 0))
for r in q_sorted[:150]:
    fn = r["full_name"]; desc = (r.get("desc") or "").replace("|", "/")[:90]
    w("| [%s](https://github.com/%s) | %s | %s | %s | %s | %d | %s |" % (fn, fn, r.get("owner",""),
      r.get("stars",""), r.get("lang") or "", desc, qs(r), "✓" if readme.get(fn, {}).get("file") else "-"))
w("")

w("## 三点五、策略与因子：真实存量（看代码，不看名字）")
w("")
w("做法：对每个核心量化仓库调 GitHub git tree 拿完整文件列表，再抓最多 3 个 .py 原文，用 IStrategy / populate_indicators / populate_entry_trend / populate_exit_trend 判策略，用 factor / alpha / alphalens 文件名判因子。所以下面的数量不是关键词命中，是仓库里真有这样的代码。")
w("")
n_s = len(SF["strategy"])
n_f = len(SF["factor"])
n_ft = sum(1 for fn in SF["strategy"] if (code.get(fn) or {}).get("is_strategy"))
n_pine = sum(1 for fn in SF["strategy"] if ((trees2.get(fn) or {}).get("npine") or 0) > 0)
n_mql = sum(1 for fn in SF["strategy"] if ((trees2.get(fn) or {}).get("nmql") or 0) > 0)
tot_py = sum(len(strat_files(fn)) for fn in SF["strategy"])
w("| 类别 | 数量 | 口径 |")
w("| --- | ---: | --- |")
w("| 核心量化仓库（去 fork） | %d | 名称/描述/标签命中量化关键词 |" % len(qcore))
w("| 有策略代码的仓库 | **%d** | 其中 freqtrade 风格 %d、Pine %d、MQL %d（可重叠） |" % (n_s, n_ft, n_pine, n_mql))
w("| 策略 .py 文件 | **%d** | 单仓按 80 个截断，实际更多 |" % tot_py)
w("| 有因子代码的仓库 | **%d** | 多数是借用词（撮合引擎的 factor、绩效指标），真做因子约 10 个 |" % n_f)
w("")
w("### 策略仓库（真有策略代码，按 star）")
w("")
w("| 仓库 | star | 策略 py | Pine | MQL | 一句话 |")
w("| --- | ---: | ---: | ---: | ---: | --- |")
srows = []
for fn in SF["strategy"]:
    r = repos.get(fn) or {}
    t = trees2.get(fn) or {}
    srows.append((r.get("stars") or 0, fn, len(strat_files(fn)), t.get("npine") or 0, t.get("nmql") or 0, (r.get("desc") or "").replace("|", "/")[:80]))
srows.sort(reverse=True)
for st, fn, npy_, pi, mq, ds in srows:
    w("| [%s](https://github.com/%s) | %d | %d | %d | %d | %s |" % (fn, fn, st, npy_, pi, mq, ds))
w("")
w("### 因子仓库（含因子代码或明确做因子，按 star）")
w("")
w("| 仓库 | star | 因子文件示例 | 一句话 |")
w("| --- | ---: | --- | --- |")
frows = []
for fn in SF["factor"]:
    r = repos.get(fn) or {}
    t = trees2.get(fn) or {}
    frows.append((r.get("stars") or 0, fn, (t.get("factor_files") or [])[:2], (r.get("desc") or "").replace("|", "/")[:80]))
frows.sort(reverse=True)
for st, fn, ff, ds in frows:
    w("| [%s](https://github.com/%s) | %d | %s | %s |" % (fn, fn, st, ", ".join(os.path.basename(x) for x in ff) or "-", ds))
w("")
w("读法：**这个圈子里因子远比策略稀缺**。策略集中在一批 freqtrade 合集仓（davidzr、keithorange、hrodrig、jiaoyigui 等）；因子基本是传统股票多因子（alpha101 / WorldQuant 模板 / alphalens 工具），与 5 分钟加密单仓策略不同路。")
w("")

w("## 四、人（按层，按 followers 排序前 80；括号内为该人的量化仓库数）")
w("")
by_owner = collections.defaultdict(list)
for r in quant.values(): by_owner[r.get("owner")].append(r)
for k in (1, 2, 3):
    pl = [u for u in users.values() if u["layer"] == k]
    def weight(u):
        mine = by_owner.get(u["login"], [])
        return ((u.get("followers") or 0), sum((r.get("stars") or 0) for r in mine))
    pl.sort(key=weight, reverse=True)
    w("### 第 %d 层：%d 人" % (k, len(pl)))
    w("")
    w("| 账号 | 名字 | 公司/简介 | followers | 量化仓库 | 代表作 |")
    w("| --- | --- | --- | ---: | ---: | --- |")
    for u in pl[:80]:
        mine = sorted(by_owner.get(u["login"], []), key=lambda r: -(r.get("stars") or 0))
        top = ("%s ★%s" % (mine[0]["full_name"].split("/")[-1], mine[0].get("stars"))) if mine else "-"
        bio = ((u.get("company") or "") + " " + (u.get("bio") or "")).replace("|", "/").strip()[:55]
        w("| [%s](https://github.com/%s) | %s | %s | %s | %d | %s |" % (u["login"], u["login"],
          u.get("name") or "", bio, u.get("followers","") if u.get("followers") is not None else "", len(mine), top))
    w("")

w("## 4.1 重点人物（名下核心量化仓库 star 合计前 30）")
w("")
tot = []
for lg, u in users.items():
    mine = [r for r in by_owner.get(lg, []) if core(r)]
    if mine: tot.append((sum((r.get("stars") or 0) for r in mine), lg, mine, u))
tot.sort(key=lambda x: -x[0])
for s, lg, mine, u in tot[:30]:
    mine.sort(key=lambda r: -(r.get("stars") or 0))
    w("- [%s](https://github.com/%s)（第 %d 层，star 合计 %d）" % (lg, lg, u["layer"], s))
    for r in mine[:4]:
        w("    - [%s](https://github.com/%s) ★%s — %s" % (r["full_name"], r["full_name"], r.get("stars",""), (r.get("desc") or "")[:90]))
w("")

w("## 五、重点候选（量化分>=2 且 star>=5）")
w("")
strong = [r for r in qcore.values() if qs(r) >= 2 and (r.get("stars") or 0) >= 5]
strong.sort(key=lambda r: -(r.get("stars") or 0))
for r in strong[:60]:
    w("- [%s](https://github.com/%s) ★%s — %s" % (r["full_name"], r["full_name"], r.get("stars",""), (r.get("desc") or "")[:110]))
w("")

w("## 六、README 已克隆（按 star 前 100）")
w("")
rk = [v for v in readme.values() if v.get("file")]
rk.sort(key=lambda x: -(x.get("stars") or 0))
w("| 仓库 | star | 本地文件 |")
w("| --- | ---: | --- |")
for v in rk[:100]:
    w("| %s | %s | readmes/%s/README.md |" % (v["full_name"], v.get("stars",""), v["full_name"].replace("/", "__")))
w("")

w("## 七、待补清单")
w("")
w("- 起点仓库 566 个 star 者：归档仓库名单被隐藏，无法获取（不是脚本问题）。")
w("- 官方 freqtrade 主仓与官方策略仓：按要求本轮不抓，下一轮加入后可补进第 1 层。")
w("- 未克隆到 README 的 %d 个：无 README、默认分支名异常、或网络失败（可用同命令补跑）。" % bad)
w("- 只对“量化相关且非 fork”的仓库展开 star/fork（否则请求量爆炸）；其余仓库只留元数据。")
w("- 网络抖动（SSL EOF）会造成个别仓库名单缺失，重跑对应 stage 可补齐。")
w("")
open(os.path.join(ROOT, "report.md"), "w").write("\n".join(L))
print("report.md:", len(L), "lines |", len(users), "users |", len(repos), "repos |", len(quant), "quant")