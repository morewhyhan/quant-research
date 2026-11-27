# 仓位与退出定义

## 四个冻结版本的定义

| 策略类 | 仓位 | `loss_half_recovery` |
| --- | --- | --- |
| `E0V1E64_V26_GATED_DYNAMIC_RECOVERY` | 动态滚仓 | 开启 |
| `E0V1E64_V26_GATED_DYNAMIC_NO_RECOVERY` | 动态滚仓 | 关闭 |
| `E0V1E64_V26_GATED_FIXED_RECOVERY` | 每次最多 1,000 USDT | 开启 |
| `E0V1E64_V26_GATED_FIXED_NO_RECOVERY` | 每次最多 1,000 USDT | 关闭 |

四个版本必须使用相同的交易池、时间区间、费用、杠杆、最大持仓数和参数文件。不要把 `ENVGATE` 再作为第五个独立变量混入这组比较。

## 固定仓位

```python
stake = min(1000, max_stake)
```

账户可用资金超过 1,000 时，下一笔仍最多使用 1,000；低于 1,000 时，使用 Freqtrade 允许的剩余金额。固定的是每笔 USDT 目标金额，不是账户百分比。

## 动态仓位

沿用 V9 的动态仓位函数，仓位随可用账户资金和回撤状态变化。

## 恢复退出

持仓历史最差收益达到 −5% 后，当前收益回到最差值的一半时，返回 `loss_half_recovery`。无恢复版本不执行这一条，其他退出保持不变。

## 当前锁定版本完整规格（2026-11-14 核查）

### 类与文件

| 项 | 值 |
| --- | --- |
| 类名 | `E0V1E64_V26_F40_FINAL` |
| 文件 | `E0V1E64_V26_F40_FINAL.py` + 同名 `.json` |
| 继承链 | `F40_FINAL` → `F40_CD6_V25B` → `F40_CD6_V25` → `F40_CD6` → `FLOOR40_RECOVERY` → `GATED_FIXED_RECOVERY` |

### 仓位

```text
基础仓位 = min( max(1000, 40% × 当前权益), 可用余额 )
实际仓位 = 基础仓位 × 波动系数 × 区间系数，再与可用余额取小
```

波动系数（用上一根已收盘 K 线的 ATR/收盘价，按区间匹配）：

| ATR% 区间 | 系数 |
| --- | ---: |
| < 0.6 | 0.55 |
| 0.6 – 0.9 | 0.85 |
| 0.9 – 1.2 | 1.00 |
| **1.2 – 1.6** | **2.40** |
| 1.6 – 2.0 | 1.75 |
| ≥ 2.0 | 1.00 |

区间系数（仅空单，用上一根已收盘 K 线计算价格在 24 小时区间的位置）：

| 位置 | 系数 |
| --- | ---: |
| < 20% | 1.50 |
| > 80% | 1.30 |
| 其余 | 1.00 |

### 退出

| 规则 | 值 |
| --- | --- |
| 硬止损 | −25%（JSON `stoploss`） |
| 恢复退出 | 浮亏曾达 −5% 后，回到最差值的 **1/3** 即平仓（`recovery_divisor = 3.0`） |
| 其余退出 | 与 V26 相同（fastk、V5 延长、MA120、CCI） |

### 参数与配置

| 项 | 值 |
| --- | --- |
| 参数文件 | `E0V1E64_V26_F40_FINAL.json`，`params` 与生产 V26 完全一致 |
| 关键参数 | `buy_rsi_fast_period=183`、`buy_rsi_period=47`、`buy_rsi_slow_period=81`、`short_cti_32=−0.66`、`stoploss=−0.25` |
| 回测配置 | `config-2x2-fixed.json`：198 对、`max_open_trades=1`、本金 1,000 |
| 手续费 | 配置未写 `fee`，freqtrade 取交易所最优档 0.05% |
| 杠杆 | 1 倍（配置里的 `leverage` 键不生效，freqtrade 只读策略的 `leverage()`） |

### 核查结论（2026-11-14）

- 参数文件存在，`params` 与基线逐项一致；
- `vol_scale` 的实际匹配：2.40 作用于 **1.2–1.6%** 档（此前文档误标为 1.6–2.0，已更正）；
- 四个冻结版本参数齐全（`check_params.py` 通过）；
- 回测命令与数据目录见实验记录，不写在这里。

## 最终定版（2026-11-27）：固定 200 USDT

| 项 | 值 |
| --- | --- |
| 类名 | `E0V1E64_V26_FIXED200` |
| 文件 | `E0V1E64_V26_FIXED200.py` + 同名 `.json` |
| 继承链 | `FIXED200` → `FixedStakeGuardMixin` → `CryptoOnlyMixin` → `StakeCapMixin` → `F40_FINAL` → `RangePositionStakeMixin` → `F40_CD6_V25B` → … |
| `stake_fraction` | `0.0` |
| `stake_floor` | `200.0`（起始 1,000 的 20%） |
| `stake_cap_ratio` | `0.60`（唯一兜底：权益 × 60%） |
| `stake_guard_multiple` | `0.0`（硬停关闭，避免死锁） |

```text
基础仓位 = max(200, 权益 × 0) = 200
实际仓位 = 基础仓位 × 波动系数 × 区间系数，再与「权益 × 60%」及可用余额取小
```

要点：

- 仓位绝对值永不随权益变化，每单用账户里的钱补足 200，因此涨跌对称、无几何拖累；
- 波动系数、区间系数、恢复出场（`recovery_divisor=3.0`）、冷却 6 根 K 线全部沿用 `F40_FINAL`；
- 币池按月滚动：每月末按上一自然月的 `volume × close` 排序取前 200，只保留当月有数据的币（详见 [research/fixed-stake-20/report.md](../../../research/fixed-stake-20/report.md)）；
- 60% 上限只在权益跌破约 333 USDT 时接管，两年回测中从未触发（最低权益 965）。

回测（2025-01 至 2026-11，2,302 笔）：**1000 → 2,978（+197.8%），最大回撤 −14.7%**。完整记录见 [report.md](../../../research/fixed-stake-20/report.md)。

> 服务器当前仍运行 `E0V1E64_V26_F40SCALED_LIVE`，未切换。切换时固定额 = 账户起始资金 × 20%（288 的账户是 57.7 USDT）。

