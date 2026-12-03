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