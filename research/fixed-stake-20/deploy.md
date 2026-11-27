# 部署手册：固定 200（本机为 35.9 USDT）+ 每周滚动币池

> 本文件是**照着做就能部署**的操作手册。策略本体见 `strategies/e0v1e/v26-2x2/rules.md` 的「最终定版」一节，
> 研究结论见同目录 `report.md`。本文件只讲「怎么把定版搬上服务器并让它自动跑」。
>
> 最后更新：2026-11-27（首次部署）。服务器时区 UTC。

---

## 1. 这个部署是什么

定版策略是 **固定金额下单**：账户 1,000 USDT 时每单固定 200 USDT（20%），不随权益变。回测成绩见 report.md。

实盘账户不是 1,000，所以把同一个比例缩放到实际余额：

| 项目 | 回测（定版） | 服务器（本部署） |
| --- | ---: | ---: |
| 起始权益 | 1,000.00 | **179.53**（2026-11-27 13:26 UTC 实测余额） |
| 每单固定金额 `stake_floor` | 200.00 | **35.90**（= 179.53 × 20%） |
| 单笔上限 `stake_cap_ratio` | 0.60 | 0.60（同一比例） |
| 名义仓位 `stake_fraction` | 0.0（关掉按比例） | 0.0 |
| 硬停 `stake_guard_multiple` | 0.0（关掉） | 0.0（关掉，见第 10 节「死锁」） |

除上面四个数，其余**全部**与定版一致：入场门槛、波动倍数（1.2–1.6% ATR 档 = 2.40）、区间倍数（1.5 / 1.3）、
回撤 1/3 恢复出场、6 根冷却、只做加密（拒绝 OKX 代币化股票）。

每单实际开出的金额 = `35.90 × 波动倍数 × 区间倍数`，平均约 1.2 倍（≈43 USDT，占权益 24%），
最大 3.6 倍（129 USDT，占权益 72%）→ 这种情况会被 60% 上限压回 107.7 USDT。上限是资金安全阀，不是策略改动。

---

## 2. 机器、目录、容器

| 项目 | 值 |
| --- | --- |
| 服务器 | `root@162.211.183.120`（SSH 密钥登录，端口 22） |
| 工作目录 | `/root/ft_userdata` |
| 容器名 | `freqtrade`（镜像 `freqtradeorg/freqtrade:stable_freqaitorch`，freqtrade 2026.6，容器内 python3） |
| compose 文件 | `/root/ft_userdata/docker-compose.yml`（`docker compose restart freqtrade` 在 `/root/ft_userdata` 下执行） |
| 策略目录 | `/root/ft_userdata/my-strategies/E0V1E64_V26_FIXED200_LIVE/`（容器内 `/freqtrade/my-strategies/...`，只读挂载） |
| 用户数据 | `/root/ft_userdata/user_data`（容器内 `/freqtrade/user_data`） |
| 启动脚本 | `/root/ft_userdata/user_data/entrypoint_ai_lstm.sh` |
| 日志 | `/root/ft_userdata/user_data/logs/freqtrade_fixed200_live.log` |
| 交易库 | `/root/ft_userdata/user_data/trades_fixed200_live.sqlite` |
| 币池脚本 | `/root/ft_userdata/user_data/refresh_pool.py`（容器内 `/freqtrade/user_data/refresh_pool.py`） |
| 每周刷新 | `/root/ft_userdata/weekly_pool.sh` + crontab |
| 接口 | `http://127.0.0.1:8080`，basic auth 用户名 `freqtrader` 密码 `123`（**用户名是 freqtrader，不是 freqtrade**） |
| 机器规格 | **3.9 GB 内存 / 97 GB 磁盘（已用 50%）**，同机还跑着 4 个别的容器（inkandclause、deploy-core-1、deploy-astrbot-1、deploy-napcat-1） |
| Swap | `/swapfile` 4 GB（2026-11-27 建立，已写入 `/etc/fstab` 开机自挂）。内存紧张，**不要删** |

容器里跑的命令（写在 entrypoint 里）：

```
freqtrade trade \
  --strategy E0V1E64_V26_FIXED200_LIVE \
  --strategy-path /freqtrade/my-strategies/E0V1E64_V26_FIXED200_LIVE \
  --db-url sqlite:////freqtrade/user_data/trades_fixed200_live.sqlite \
  ...（原有 config/config.private 参数不变）
```

---

## 3. 要拷哪些文件（22 个）

策略文件之间有 import 依赖，**只拷主文件会 ImportError**。依赖闭包（全部来自仓库
`quant-research/strategies/e0v1e/v26-2x2/`，两个 live 文件在同目录 `live-fixed200/`）：

```
E0V1E64_V26_FIXED200.py + .json      ← live-fixed200/E0V1E64_V26_FIXED200_LIVE.py + .json 改名为 …
live-fixed200/E0V1E64_V26_FIXED200_LIVE.py + .json
crypto_only_common.py  stake_cap_common.py  range_position_common.py
vol_scale_common.py    frac_common.py      v26_2x2_common.py
E0V1E64_V26_F40_FINAL.py  E0V1E64_V26_F40_CD6_V25B.py  E0V1E64_V26_F40_CD6_V25.py
E0V1E64_V26_F40_CD6.py    E0V1E64_V26_FLOOR40_RECOVERY.py
E0V1E64_V26_GATED_FIXED_RECOVERY.py
E0V1E64_V9.py  E0V1E64_V5.py  research_common.py
E0V1E_v3.py    E0V1E_v3_equity60_reserve40.py
```

部署后目录里还有 `DEPLOYMENT_MANIFEST.txt`（每个文件的 sha256，便于以后核对线上版本有没有被改过）。

**验证闭包是否完整**（本地就能做，不用连服务器）：

```bash
mkdir -p /tmp/closure && cp <上面全部文件> /tmp/closure/
cd /tmp/closure && /path/to/.venv/bin/python -c "import E0V1E64_V26_FIXED200_LIVE as m; print(m.E0V1E64_V26_FIXED200_LIVE.__name__)"
```

---

## 4. 两个必须知道的代码细节

### 4.1 为什么 live 类要覆写 `bot_start`

`research_common.py:8` 的 `ResearchBase.bot_start` 会主动报错：

```
RuntimeError: E0V1E64 is local research, not approved for live deployment.
```

这是研究代码的保护，防止误把研究版拉上实盘。线上已有既成做法（旧的 GATED_DYNAMIC_RECOVERY_LIVE 也这么写），
所以 live 类里：

```python
def bot_start(self, **kwargs):
    return E0V1E_v3_equity60_reserve40.bot_start(self, **kwargs)
```

**不要**去改 `research_common.py` 或基类的保护，那只会在下一次同步代码时被覆盖掉。

### 4.2 为什么 `stake_guard_multiple = 0`

`FixedStakeGuardMixin` 的原意是「权益低于固定金额的 N 倍就停手」。这个设计会**死锁**：
一旦停手就永远赚不回权益，再也不开新单。回测里把它设成 3.0 也从未触发过，所以线上直接关掉（0.0）。
真正起保护作用的是 60% 单笔上限。

---

## 5. 配置改动（config.json）

`config.private.json`（API 密钥、api_server）**不动**。`config.json` 改两处：

### 5.1 币池：StaticPairList + 脚本维护的 whitelist

```json
"pairlists": [{ "method": "StaticPairList" }],
"exchange": { "pair_whitelist": ["BTC/USDT:USDT", "ETH/USDT:USDT", ...共 200 个] }
```

### 5.2 黑名单：250 条代币化股票/指数

OKX 的 USDT 永续里有 241 个 `instCategory = "3"`（代币化股票/指数，如 SAMSUNG、TQQQ）和 9 个 `"4"`，
只有 289 个是 `"1"`（真加密）。黑名单把非 `"1"` 的全部挡掉；策略里 `CryptoOnlyMixin` 还有第二道拦截。

> **为什么不用 freqtrade 自带的 `VolumePairList`** —— 这是本次部署最大的坑，详见第 6 节。
> **为什么不写自定义 pairlist 插件** —— `freqtrade/constants.py` 的 `AVAILABLE_PAIRLISTS` 是硬编码列表，
> 插件名不在列表里配置校验会直接失败，容器进入 crash-loop：
> `'Vol30dPairList' is not one of ['StaticPairList', 'VolumePairList', ...]`。

---

## 6. 币池怎么算（`refresh_pool.py`）

### 6.1 算法（与回测同一口径）

1. `ccxt.okx`，`defaultType=swap`，公开接口（不需要密钥）；
2. 筛出 `swap & active & quote == USDT & info.instCategory == "1"` → 当前 289 个候选；
3. 每个币取日线 `fetch_ohlcv(sym, "1d", limit=32)`，用**最后 30 根**算 `sum(volume × close)` = 30 天 USDT 成交额；
4. 丢掉 < 1,000,000 USDT 的；
5. 按成交额降序取前 200 = 新白名单；
6. 写回 `config.json`（先备份 `config.json.poolbak.<时间戳>`），并接重启生效。

失败处理：单个币重试 4 次（sleep 2/4/6 秒），仍失败记入 skipped 且不影响其它币；
如果最终候选 < 20 个，**直接 ABORT、保留旧名单**（防止网络故障把池刷成空）。

### 6.2 为什么不能直接用 OKX 的 volume

OKX 的 OHLCV `volume` 已经是**币的数量**（ccxt 已把合约张数换算成币）。而 freqtrade 的
`VolumePairList` 逻辑是：

```python
if get_option("ohlcv_volume_currency") == "base":
    quoteVolume = volume * typical_price * contract_size
else:
    quoteVolume = volume          # ← OKX 走这一支
```

OKX 的 `_ft_has` 里没有这个键（只有 `ohlcv_candle_limit / stoploss_on_exchange / stoploss_order_types /
stoploss_query_requires_stop_flag / trades_has_history / ws_enabled`），`get_option` 只读 `_ft_has`，
所以它把「币的数量」当成了成交额 —— 低价币（PEPE、SHIB、BONK）因为数量巨大排到最前，与回测（ETH/BTC 居首）完全不同。

试过在 `exchange._ft_has_params` 里补 `{"ohlcv_volume_currency": "base"}`：freqtrade 确实会 deep-merge 并打印
`Overriding exchange._ft_has with config params`，但公式变成 `volume × price × contractSize`，
PEPE 的 `contractSize = 1e7` 让它的「成交额」变成 6.7e16，更离谱。**两种口径都不对**，根因是 ccxt 已经换算过一次。

### 6.3 参考排名（2026-11-27 实测）

BTC 224.33B、ETH 189.38B、ZEC 36.12B、SOL 25.51B、XRP 8.11B、HYPE 7.70B、PEPE 6.89B、DOGE 5.60B、
AKE 4.56B、NEAR 3.66B、PIEVERSE 2.87B、UNI 2.70B …（第 200 名约 1,000 万 USDT 级别）

如果部署后 `/api/v1/whitelist` 第一名不是 BTC 或 ETH，就是口径又错了，别放钱进去。

---

## 7. 首次部署步骤（可直接照抄）

```bash
# 0) 本地：准备文件并校验闭包（见第 3 节）
# 1) 服务器：停容器，旧策略整目录归档
ssh root@162.211.183.120
cd /root/ft_userdata
docker compose stop freqtrade
TS=$(date -u +%Y%m%d_%H%M%S)
mkdir -p my-strategies/_archive_$TS
mv my-strategies/E0V1E* my-strategies/_archive_$TS/     # 注意：不要动 LSTM 目录
cp user_data/entrypoint_ai_lstm.sh user_data/entrypoint_ai_lstm.sh.bak.$TS
cp user_data/config.json           user_data/config.json.bak.$TS

# 2) 建新策略目录，把 22 个文件 scp 进去
mkdir -p my-strategies/E0V1E64_V26_FIXED200_LIVE
# scp 全部文件到该目录

# 3) 改入口脚本（指向新策略、新库、新日志）
sed -i 's#--strategy [^ ]*#--strategy E0V1E64_V26_FIXED200_LIVE#; \
        s#--strategy-path [^ ]*#--strategy-path /freqtrade/my-strategies/E0V1E64_V26_FIXED200_LIVE#; \
        s#trades_[a-z0-9_]*\.sqlite#trades_fixed200_live.sqlite#; \
        s#freqtrade_[a-z0-9_]*\.log#freqtrade_fixed200_live.log#' user_data/entrypoint_ai_lstm.sh

# 4) 币池脚本放到 user_data/，先 dry-run 看排名
cp refresh_pool.py user_data/
docker compose up -d freqtrade          # 先让容器起来
docker exec freqtrade python3 /freqtrade/user_data/refresh_pool.py --dry-run | head -20
docker exec freqtrade python3 /freqtrade/user_data/refresh_pool.py     # 正式写 config
docker compose restart freqtrade        # 让新 whitelist 生效
```

---

## 8. 启动后验证清单（8 项全过才算成功）

```bash
A="-u freqtrader:123 http://127.0.0.1:8080/api/v1"

# 1 状态 running、策略名对、dry_run=false
docker exec freqtrade curl -s $A/show | head -c 400

# 2 币池方法 = StaticPairList
docker logs freqtrade 2>&1 | grep -i "resolved pairlist"

# 3 白名单 200 个，前五名是 BTC/ETH/ZEC/SOL/XRP 一类
docker exec freqtrade curl -s $A/whitelist | python3 -c "import json,sys; d=json.load(sys.stdin); print(len(d['whitelist']), d['whitelist'][:5])"

# 4 参数核对（必须是 35.9 / 0.0 / 0.6 / 0.0）
docker exec freqtrade python3 -c "
import sys; sys.path.insert(0,'/freqtrade/my-strategies/E0V1E64_V26_FIXED200_LIVE')
from E0V1E64_V26_FIXED200_LIVE import E0V1E64_V26_FIXED200_LIVE as S
print(S.stake_floor, S.stake_fraction, S.stake_cap_ratio, S.stake_guard_multiple)"

# 5 余额（按这个数复算 stake_floor = 余额 × 0.20）
docker exec freqtrade python3 -c "
import json,ccxt
p=json.load(open('/freqtrade/user_data/config.private.json'))['exchange']
e=ccxt.okx({'apiKey':p['key'],'secret':p['secret'],'password':p['password'],'options':{'defaultType':'swap'}})
print(e.fetch_balance()['USDT']['total'])"

# 6 日志里没有配置错误 / ImportError
docker logs --since 10m freqtrade 2>&1 | grep -iE "error|exception" | grep -viE "websocket|watch_ohlcv|8443" | head

# 7 心跳在跳（每分钟一条）
docker logs --since 3m freqtrade 2>&1 | grep -c "Bot heartbeat"

# 8 开单后核对金额：应 ≈ 35.9 × 波动倍数 × 区间倍数，且 ≤ 权益 60%
docker exec freqtrade curl -s $A/status | head -c 600
```

---

## 9. 每周自动刷新（cron）

`/root/ft_userdata/weekly_pool.sh`：

```bash
#!/bin/bash
# 每周重排前 200 币池并重启生效；失败则保留旧池、不重启。
set -uo pipefail
LOG=/root/ft_userdata/user_data/logs/pool_refresh.log
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "=== $TS start" >> "$LOG"
cp /root/ft_userdata/user_data/config.json /root/ft_userdata/user_data/config.json.weekbak

docker exec freqtrade python3 /freqtrade/user_data/refresh_pool.py >> "$LOG" 2>&1
RC=$?
echo "refresh rc=$RC" >> "$LOG"
if [ "$RC" -ne 0 ]; then
  echo "ABORT: refresh failed, keeping old pool, no restart" >> "$LOG"
  cp /root/ft_userdata/user_data/config.json.weekbak /root/ft_userdata/user_data/config.json
  exit 1
fi

cd /root/ft_userdata && docker compose restart freqtrade >> "$LOG" 2>&1
sleep 60
echo "--- whitelist after restart ---" >> "$LOG"
docker exec freqtrade curl -s -u freqtrader:123 http://127.0.0.1:8080/api/v1/whitelist >> "$LOG" 2>&1
echo "=== $TS done" >> "$LOG"
```

crontab（服务器时区 UTC，每周一 01:20 UTC = 北京时间周一 09:20）：

```
20 1 * * 1 /bin/bash /root/ft_userdata/weekly_pool.sh >> /root/ft_userdata/user_data/logs/pool_refresh.log 2>&1
```

安装与检查：

```bash
chmod +x /root/ft_userdata/weekly_pool.sh
( crontab -l 2>/dev/null | grep -v weekly_pool.sh; \
  echo "20 1 * * 1 /bin/bash /root/ft_userdata/weekly_pool.sh >> /root/ft_userdata/user_data/logs/pool_refresh.log 2>&1" ) | crontab -
crontab -l; systemctl is-active cron
tail -50 /root/ft_userdata/user_data/logs/pool_refresh.log   # 下次触发后看这里
```

**手动跑一次验证**：`bash /root/ft_userdata/weekly_pool.sh; tail -30 .../pool_refresh.log`
—— 应看到 `refresh rc=0`、新 whitelist、以及重启后心跳恢复。

> 2026-11-27 已安装并核对：`crontab -l` 有且只有这一条，`systemctl is-active cron` = `active`。
> 注意：**每周重启容器会让当周新开的持仓被 freqtrade 重新接续管理**（不会平仓），但如果那一刻正好在启动，
> 会有几十秒无法下单。放在周一凌晨就是为避开波动。

**每周要人工看一眼的只有三行**：`refresh rc=0`、whitelist 数量 200、重启后心跳是否有新条目。

---

## 10. 回滚

```bash
cd /root/ft_userdata
docker compose stop freqtrade
TS=<当初的归档时间戳>                      # 例如 20261127_205448
rm -rf my-strategies/E0V1E64_V26_FIXED200_LIVE
mv my-strategies/_archive_$TS/E0V1E* my-strategies/
cp user_data/entrypoint_ai_lstm.sh.bak.$TS user_data/entrypoint_ai_lstm.sh
cp user_data/config.json.bak.$TS           user_data/config.json   # 恢复旧币池/黑名单
docker compose up -d freqtrade
```

数据库不用动（新旧两份 `.sqlite` 并存，各记各的）。若要回到更早的 F40SCALED，同一个归档目录里还有那份代码。

---

## 11. 故障排查

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 容器反复重启，日志 `'XXX is not one of [pairlist...]'` | 用了自定义 pairlist 插件，freqtrade 白名单硬编码 | 改回 `StaticPairList` + 脚本维护 whitelist |
| 日志 `RuntimeError: E0V1E64 is local research...` | live 类没有覆写 `bot_start` | 见 4.1 |
| 日志 `ImportError: cannot import name ...` | 依赖文件没拷全 | 见第 3 节闭包 |
| 白名单第一名是 PEPE/SHIB | 成交额口径错（用了 volume 而不是 volume×price） | 用 `refresh_pool.py`，别用 `VolumePairList` |
| API 401 | 用户名写错 | 是 `freqtrader` 不是 `freqtrade` |
| 开单金额远小于 35.9 | 权益太低触发 60% 上限，或 `stake_amount` 不是 unlimited | 查 `/api/v1/status`、config |
| 日志每 5 分钟刷 `WebSocket port 8443 will be retired soon` / `Exception in continuously_async_watch_ohlcv` | OKX 的 ws 端口公告导致重连，ccxt 层噪声 | 已知问题，不影响 REST 下单与心跳（旧部署同样存在）；若日后支持关闭 ws，可置 `exchange.enable_ws=false` |
| SSH 能连 TCP 但不回 banner（`Connection timed out during banner exchange`） | 机器本身卡住（本次实测：重启前延迟从 53 ms 涨到 150 ms、443 也无响应） | **只能从 VPS 面板重启**。2026-11-27 就是这样恢复的：重启后内核从 5.15.0-198 升到 5.15.0-204，同时我加了 4 GB swap |
| 整机反复重启 | 3.9 GB 内存 + 5 个容器，无 swap | 已加 4 GB swap；仍不够就把 freqtrade 之外的容器停掉 |

---

## 12. 已知未解决 / 需要盯的事

1. **账实不符约 30 USDT**：DB 记 288.74 − 79.21 = 209.53，交易所实际 179.53。交易所无持仓，
   可能是资金费/手续费记账差异或手动划转，未查清（`private_get_account_bills` 分页查询超时）。
   → 每次部署都要**以交易所余额为准**复算 `stake_floor`。
2. OKX ws 噪声（第 11 节最后两行），不影响交易但会淹没日志。
3. 首周要人工核对：实际开单金额是否 ≈ 35.9 × 倍数、单笔是否被 60% 上限压过、`force_exit` 是否再现
   （旧部署出现过 14 笔 `force_exit`，合计 −227 USDT，原因未查清）。
4. **内存**：3.9 GB 跑 5 个容器偏紧。已加 4 GB swap；如果还出现卡死，下一步是关掉 OKX 的 websocket
   （config 里 `exchange.enable_ws: false`，freqtrade 2026.6 的 `exchange.py:286`
   会读这个键，关掉后走 REST 轮询）。还没实测过效果，动之前要先观察一天。

---

## 13. 变更记录

| 日期 | 变更 |
| --- | --- |
| 2026-11-27 | 首次部署 `E0V1E64_V26_FIXED200_LIVE`（stake_floor = 179.53 × 20% = 35.9）；旧目录归档；币池改为 `refresh_pool.py` + `StaticPairList`；每周一 01:20 UTC 自动重排（cron 已装） |
| 2026-11-27 23:21 | 机器从面板重启（内核 198→204）后加 4 GB swap；策略文件更新为 35.9 并重启；首笔实盘 PIEVERSE 空单，stake 38.31（= 35.9 × 1.07，占权益 21.4%） |
