# GitHub 量化策略清单（官方轮 + 第一轮合并，按可复现性排序）

> 生成时间 2026-12-05。脚本在 `research/github-quant-graph-official/`：`crawl2.py`、`fetch_strat.py`、`fetch2.py`、`fetch_root.py`、`fetch_bt.py`、`score3.py`。
> **行 = 策略类，不是仓库。** 分数只衡量「能不能复现」，不衡量赚不赚钱。

## 一、这份清单怎么来的

1. 起点：`freqtrade/freqtrade`（57,513★、11,853 fork）+ `freqtrade/freqtrade-strategies`（5,694★、1,469 fork）。
2. 沿 fork 边扩三层：第 1 层 13,322 个 fork；第 2/3 层沿量化仓库的 fork 继续。
3. 共 35,797 人、1,620,225 个去重仓库，其中非 fork 198,059 个。
4. 用文件树筛出 2,837 个有策略/因子/Pine/MQL 特征的仓，逐个拉源码（每仓最多 3 个文件）。
5. 从源码提取 `class X(IStrategy)`，得 315 个策略类；按「类名 + 指标集合」去重后 **259 个**。
6. 三维打分（满分 100）：可复现性 60（backtest-result 25 / 参数 15 / 数据与区间 10 / 依赖 10）、策略清晰度 20、结果清晰度 20。

## 二、三个硬限制（先看这段）

**1. 没有 star 边。** 两个官方仓的 star 名单同样 404（REST 与 GraphQL 都拿不到：`stargazerCount` 有值但 `stargazers.totalCount=0`；网页 /stargazers 也 404）。整张图只有 fork 边。第一轮文档里「归档仓才隐藏 star」是错归因，已更正。

**2. 每仓只抽了 3 个文件。** 2,837 个候选里 2,440 个拿到源码（394 个失败，多为路径带空格或 404），其中 1,444 个补拉了第二遍。策略可能藏在没抽到的文件里，259 是**下限**。

**3. 绝大多数没有回测记录。** 2,440 个仓里只有 84 个有 `user_data/`，其中 **15 个**真的带 `backtest_results` 文件。

## 三、分数分布

| 分数段 | 策略数 | 含义 |
| --- | ---: | --- |
| 70+ | 6 | 有回测文件 + 参数 + 依赖，接近可复现 |
| 60-69 | 6 | 有回测文件或缺一两项 |
| 50-59 | 5 | 参数清楚但证据弱 |
| 40-49 | 13 | 代码看得懂，没有可复现证据 |
| 30-39 | 73 | 只有策略代码 |
| <30 | 156 | 残缺或非策略 |

## 四、前 60 名

| # | 分 | 仓库 | 策略类 | 证据 | 主要指标 |
| ---: | ---: | --- | --- | --- | --- |
| 1 | 78 | [ACodePorter/freqtrade-future](https://github.com/ACodePorter/freqtrade-future) | AdvancedFuturesStrategy | json, 参数, 依赖 | qtpylib.indicators, ADX, ATR, BBANDS |
| 2 | 78 | [ACodePorter/freqtrade-future](https://github.com/ACodePorter/freqtrade-future) | FuturesAIRiskStrategy | json, 参数, 依赖 | qtpylib.indicators, ATR, BBANDS, EMA |
| 3 | 78 | [ACodePorter/freqtrade-future](https://github.com/ACodePorter/freqtrade-future) | RossCameronFuturesStrategy | json, 参数, 依赖 | qtpylib.indicators, ATR, BBANDS, EMA |
| 4 | 74 | [PiotrPawelw/freqtrademod](https://github.com/PiotrPawelw/freqtrademod) | EMACrossoverStrategy | json, 参数, 依赖 | EMA, talib.abstract |
| 5 | 72 | [Roshan7869/algotrading](https://github.com/Roshan7869/algotrading) | BOS_FRVP_LVN_VWAP | zip/pkl, 参数, 依赖 | clip |
| 6 | 72 | [Roshan7869/algotrading](https://github.com/Roshan7869/algotrading) | BOS_FRVP_LVN_VWAP_Short | zip/pkl, 参数, 依赖 | clip |
| 7 | 68 | [jinzheng8115/freqtrade-crypto-system](https://github.com/jinzheng8115/freqtrade-crypto-system) | SupertrendFuturesStrategyV4 | json, 参数 | ADX, ATR, EMA, MINUS_DI |
| 8 | 68 | [jinzheng8115/freqtrade-crypto-system](https://github.com/jinzheng8115/freqtrade-crypto-system) | MultiTFStrategy | json, 参数 | ADX, EMA, RSI, talib.abstract |
| 9 | 67 | [TrickBaker/freqtrade-repos](https://github.com/TrickBaker/freqtrade-repos) | DevilStra | json, 参数 | qtpylib.crossed_above, qtpylib.crossed_below, qtpylib.indicators, SMA |
| 10 | 64 | [nvmh0103/trading-bot](https://github.com/nvmh0103/trading-bot) | Obelisk_Ichimoku_ZEMA_v1 | json, 参数 | qtpylib.indicators, ATR, talib.abstract |
| 11 | 62 | [14790897/freqtrade-strategy](https://github.com/14790897/freqtrade-strategy) | E0V1E | zip/pkl, 参数 | CCI, MA, RSI, SMA |
| 12 | 62 | [freqtrade-cn/freq-docker-ubuntu24](https://github.com/freqtrade-cn/freq-docker-ubuntu24) | SampleStrategy | zip/pkl, 参数 | qtpylib.awesome_oscillator, qtpylib.bollinger_bands, qtpylib.crossed_above, qtpylib.heikinashi |
| 13 | 58 | [obseries/freqtrade-strategy-ichiv1](https://github.com/obseries/freqtrade-strategy-ichiv1) | ichiV1 | zip/pkl, 参数 | qtpylib.crossed_below, qtpylib.heikinashi, qtpylib.indicators, ATR |
| 14 | 56 | [vaskosmihaylov/nfi-custom-strategies](https://github.com/vaskosmihaylov/nfi-custom-strategies) | Strategy | zip/pkl, 参数, 依赖 | — |
| 15 | 55 | [lavaalone/freqtrade-backtest](https://github.com/lavaalone/freqtrade-backtest) | ADXMomentum | json, 依赖 | ADX, MINUS_DI, MOM, PLUS_DI |
| 16 | 55 | [lavaalone/freqtrade-backtest](https://github.com/lavaalone/freqtrade-backtest) | BB_RSI | json, 依赖 | qtpylib.bollinger_bands, qtpylib.indicators, qtpylib.typical_price, RSI |
| 17 | 54 | [marcosrioj/cryptosignal](https://github.com/marcosrioj/cryptosignal) | BinHV45 | zip/pkl, 参数 | qtpylib.bollinger_bands, qtpylib.indicators, value, talib.abstract |
| 18 | 45 | [Chshjohnnyhappy119/btc-strategy-lab](https://github.com/Chshjohnnyhappy119/btc-strategy-lab) | BtcHybrid | 参数, 依赖 | ADX, ATR, EMA, MACD |
| 19 | 45 | [Chshjohnnyhappy119/btc-strategy-lab](https://github.com/Chshjohnnyhappy119/btc-strategy-lab) | EmaCross | 参数, 依赖 | qtpylib.crossed_above, qtpylib.crossed_below, qtpylib.indicators, EMA |
| 20 | 45 | [Cxleb001/avax-agentic-wealth-copilot](https://github.com/Cxleb001/avax-agentic-wealth-copilot) | MiniReversionStrategy | 参数, 依赖 | qtpylib.bollinger_bands, qtpylib.typical_price, RSI, talib.abstract |
| 21 | 45 | [cyberjunky/ares-trading-system](https://github.com/cyberjunky/ares-trading-system) | AresAIStrategy | 参数, 依赖 | ADX, ATR, BBANDS, EMA |
| 22 | 45 | [imsatoshi/GeneTrader](https://github.com/imsatoshi/GeneTrader) | GeneStrategy | 参数, 依赖 | qtpylib.bollinger_bands, qtpylib.heikinashi, qtpylib.hull_moving_average, qtpylib.indicators |
| 23 | 45 | [mfzhang/20251011-btc-trading-system](https://github.com/mfzhang/20251011-btc-trading-system) | AIEnhancedStrategy | 参数, 依赖 | get, where |
| 24 | 45 | [mkajnar/WolfStrategy](https://github.com/mkajnar/WolfStrategy) | WolfStrategyV1 | 参数, 依赖 | ATR, BBANDS, EMA, MACD |
| 25 | 45 | [mlsys-io/PortfolioBench](https://github.com/mlsys-io/PortfolioBench) | AdaptiveMAStrategy | 参数, 依赖 | ADX, RSI, talib.abstract |
| 26 | 45 | [stefanoviana/deepalpha](https://github.com/stefanoviana/deepalpha) | DeepAlphaStrategy | 参数, 依赖 | ADX, ATR, BBANDS, CCI |
| 27 | 41 | [Kyle-Kao2023/p1-overdrive-ns](https://github.com/Kyle-Kao2023/p1-overdrive-ns) | ExternalDecisionStrategy | 参数, 依赖 | BBANDS, EMA, MACD, RSI |
| 28 | 41 | [djienne/Pair_Trading_Jansen](https://github.com/djienne/Pair_Trading_Jansen) | PairTradingJansen | 参数, 依赖 | get |
| 29 | 40 | [jadirc/Freqtrade-NFI-Updater](https://github.com/jadirc/Freqtrade-NFI-Updater) | NostalgiaForInfinityX | zip/pkl, 依赖 | qtpylib.indicators, qtpylib.typical_price, loc, talib.abstract |
| 30 | 40 | [mikdelac/freqtrade-strategies](https://github.com/mikdelac/freqtrade-strategies) | PowerTower | 参数, 依赖 | talib.abstract |
| 31 | 37 | [Rikj000/MoniGoMani](https://github.com/Rikj000/MoniGoMani) | MasterMoniGoManiHyperStrategy | 参数, 依赖 | HT_TRENDMODE, SAR, history, talib.abstract |
| 32 | 37 | [cyberjunky/DUO-AI-TradingBot](https://github.com/cyberjunky/DUO-AI-TradingBot) | DUOAI_Strategy | 参数, 依赖 | qtpylib.bollinger_bands, qtpylib.ema, qtpylib.indicators |
| 33 | 37 | [djienne/ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen](https://github.com/djienne/ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen) | LightGBMStrategy | 参数, 依赖 | get |
| 34 | 37 | [mfzhang/20250613_DUO-AI-TradingBot](https://github.com/mfzhang/20250613_DUO-AI-TradingBot) | DUOAI_Strategy | 参数, 依赖 | qtpylib.bollinger_bands, qtpylib.indicators, qtpylib.typical_price, MACD |
| 35 | 37 | [stash86/freqtrade_stuff](https://github.com/stash86/freqtrade_stuff) | BigZ04_TSL3 | 参数, 依赖 | qtpylib.bollinger_bands, qtpylib.indicators, qtpylib.typical_price, ATR |
| 36 | 37 | [stash86/freqtrade_stuff](https://github.com/stash86/freqtrade_stuff) | BigZ04_TSL4 | 参数, 依赖 | qtpylib.bollinger_bands, qtpylib.indicators, qtpylib.typical_price, ATR |
| 37 | 35 | [896779967/Hands-Deep-Freq](https://github.com/896779967/Hands-Deep-Freq) | MultiIndicatorAdaptiveStrategy | 参数 | ATR, BBANDS, MACD, RSI |
| 38 | 35 | [ASGDLO/stra](https://github.com/ASGDLO/stra) | OTTPivotStrategy | 参数 | EMA, talib.abstract |
| 39 | 35 | [CattonNyan/freqtrade-vibe-strategies](https://github.com/CattonNyan/freqtrade-vibe-strategies) | KoreanStarterStrategy | 参数 | qtpylib.crossed_above, qtpylib.crossed_below, ADX, EMA |
| 40 | 35 | [CattonNyan/freqtrade-vibe-strategies](https://github.com/CattonNyan/freqtrade-vibe-strategies) | MultiTimeframeAtrStrategy | 参数 | qtpylib.crossed_above, qtpylib.crossed_below, EMA, RSI |
| 41 | 35 | [CattonNyan/freqtrade-vibe-strategies](https://github.com/CattonNyan/freqtrade-vibe-strategies) | VibeRsiStrategy | 参数 | qtpylib.crossed_above, qtpylib.crossed_below, EMA, RSI |
| 42 | 35 | [DatianLee/trading-strategies](https://github.com/DatianLee/trading-strategies) | S10_LFT_Aggressive_RegimeSwitch_Trend | 参数 | ADX, ATR, EMA, talib.abstract |
| 43 | 35 | [DerSalvador/nateemma-strategies](https://github.com/DerSalvador/nateemma-strategies) | Anomaly | 参数 | qtpylib.crossed_above, qtpylib.crossed_below, qtpylib.indicators, talib.abstract |
| 44 | 35 | [DerSalvador/nateemma-strategies](https://github.com/DerSalvador/nateemma-strategies) | Strategy003 | 参数 | qtpylib.bollinger_bands, qtpylib.crossed_above, qtpylib.indicators, qtpylib.typical_price |
| 45 | 35 | [HANSAFUNC/freqtrade_strategies](https://github.com/HANSAFUNC/freqtrade_strategies) | ARIMA_MTF_CS | 参数 | qtpylib.crossed_above, qtpylib.crossed_below, qtpylib.indicators, ATR |
| 46 | 35 | [Jalgoz/trading-plan](https://github.com/Jalgoz/trading-plan) | EmaCrossRsi | 参数 | ATR, EMA, RSI, talib.abstract |
| 47 | 35 | [MattYudha/Trading-bou----matt](https://github.com/MattYudha/Trading-bou----matt) | MyMACDStrategy | 参数 | qtpylib.crossed_above, qtpylib.crossed_below, qtpylib.indicators, SMA |
| 48 | 35 | [MiltiadesLefk/freqtrade-bot](https://github.com/MiltiadesLefk/freqtrade-bot) | BTCTrendATR | 参数 | ATR, SMA, talib.abstract |
| 49 | 35 | [Odelf18/odelf-bot](https://github.com/Odelf18/odelf-bot) | OdelfPulse | 参数 | qtpylib.bollinger_bands, qtpylib.crossed_above, qtpylib.crossed_below, qtpylib.typical_price |
| 50 | 35 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade) | AlexBandSniperV65513 | 参数 | qtpylib.atr, qtpylib.awesome_oscillator, qtpylib.bollinger_bands, qtpylib.indicators |
| 51 | 35 | [belugaming/freqtrade-fast](https://github.com/belugaming/freqtrade-fast) | FastMACDMemeStrategy | 参数 | MACD, RSI, talib.abstract |
| 52 | 35 | [cyberjunky/trading-hub](https://github.com/cyberjunky/trading-hub) | FreqForge_Override | 参数 | qtpylib.bollinger_bands, qtpylib.indicators, qtpylib.typical_price, ADX |
| 53 | 35 | [darkvolg/trendrider-strategy](https://github.com/darkvolg/trendrider-strategy) | TrendRiderStrategy | 参数 | ADX, ATR, BBANDS, EMA |
| 54 | 35 | [denny8023/Freqtrade-MiMo-strategy](https://github.com/denny8023/Freqtrade-MiMo-strategy) | MiMoStrategy | 参数 | qtpylib.bollinger_bands, qtpylib.crossed_above, qtpylib.crossed_below, qtpylib.typical_price |
| 55 | 35 | [dx0dy/trade-stuff-public](https://github.com/dx0dy/trade-stuff-public) | BBRSINaiveStrategy | zip/pkl | qtpylib.bollinger_bands, qtpylib.indicators, qtpylib.typical_price, RSI |
| 56 | 35 | [fridary/algo-trading-academy](https://github.com/fridary/algo-trading-academy) | AcademySampleStrategy | zip/pkl | SMA, talib.abstract |
| 57 | 35 | [gleim/cqf](https://github.com/gleim/cqf) | SurfMultiModel_v1_27 | 参数 | ADX, ATR, EMA, ROC |
| 58 | 35 | [kowhi/flessner_freqtrade](https://github.com/kowhi/flessner_freqtrade) | BZ04HO2 | 参数 | qtpylib.bollinger_bands, qtpylib.indicators, qtpylib.typical_price, EMA |
| 59 | 35 | [marcosrioj/cryptotrader](https://github.com/marcosrioj/cryptotrader) | BollingerSqueezeScalpStrategy | 参数 | ADX, ATR, BBANDS, EMA |
| 60 | 35 | [modster/freqtrade-macd](https://github.com/modster/freqtrade-macd) | BigMacD | 参数 | qtpylib.awesome_oscillator, qtpylib.bollinger_bands, qtpylib.crossed_above, qtpylib.heikinashi |

## 五、我读过之后的判断（高分不等于好策略）

分数把「工程完整度」排上来了，但**分数高不代表有 alpha**。逐条看下来值得展开的只有下面这些，其余多为教科书指标拼装或个人练习。

- **ACodePorter/freqtrade-future**（78 分，3 个类）：个人实验；三个类是同一套 RSI+布林带变体，注释为韩文；有 15 份回测文件但 README 空
- **PiotrPawelw/freqtrademod**（74 分，1 个类）：极简 EMA 交叉（2KB），39 份回测文件；只适合当基线，无 alpha
- **Roshan7869/algotrading**（72 分，2 个类）：BOS/FRVP/LVN/VWAP 结构策略，代码完整、参数化，只有 1 份回测文件；思路值得看
- **jinzheng8115/freqtrade-crypto-system**（68 分，2 个类）：Supertrend+ADX+EMA 多条件，50 份回测文件，无依赖清单；中等
- **TrickBaker/freqtrade-repos**（67 分，1 个类）：DevilStra，26KB、按币分配 spell + hyperopt，复杂；回测 35 份
- **nvmh0103/trading-bot**（64 分，1 个类）：Ichimoku + ZEMA，50 份回测文件；参数密集
- **14790897/freqtrade-strategy**（62 分，1 个类）：E0V1E 的公开副本（我们自己的策略家族），不构成新信息
- **freqtrade-cn/freq-docker-ubuntu24**（62 分，1 个类）：官方 sample_strategy 的搬运，剔除
- **vaskosmihaylov/nfi-custom-strategies**（56 分，1 个类）：tests/unit/test_data 里的测试夹具，不是真策略，剔除
- **imsatoshi/GeneTrader**（45 分，1 个类）：遗传算法生成策略（45KB），无回测文件；思路可参考、结论不可信
- **cyberjunky/ares-trading-system**（45 分，1 个类）：AI 外壳 + 常规技术指标，无回测文件
- **mkajnar/WolfStrategy**（45 分，1 个类）：Donchian+RSI 反转，多空分开写，29KB；无回测
- **lavaalone/freqtrade-backtest**（55 分，2 个类）：回测框架仓里的两个示例策略，验证框架用
- **mfzhang/20251011-btc-trading-system**（45 分，1 个类）：把 AI 判断塞进 freqtrade 的适配层，回测证据缺失
- **marcosrioj/cryptosignal**（54 分，1 个类）：BinHV45，1 分钟周期，出处是波动率策略改造
- **Chshjohnnyhappy119/btc-strategy-lab**（45 分，2 个类）：两个入门策略（EMA 交叉、BTC 混合），无回测
- **obseries/freqtrade-strategy-ichiv1**（58 分，1 个类）：Ichimoku 策略，参数多、有仓位管理，无回测文件
- **Cxleb001/avax-agentic-wealth-copilot**（45 分，1 个类）：AI agent 项目里附带的布林带回归策略
- **darkvolg/trendrider-strategy**（35 分，1 个类）：TrendRider，有独立 README 和参数说明（第一轮已收录）

## 六、明显该剔除的

| 类型 | 例子 | 原因 |
| --- | --- | --- |
| 官方样例搬运 | `freqtrade-cn/freq-docker-ubuntu24` 的 `SampleStrategy` | 就是 `sample_strategy.py` |
| 测试夹具 | `vaskosmihaylov/nfi-custom-strategies` 的 `Strategy` | 在 tests/unit/test_data 下 |
| 我们自己的副本 | `14790897/freqtrade-strategy`、`skeep83/CryptoScript` 的 `E0V1E` | E0V1E 家族的公开 fork |
| 框架示例 | `lavaalone/freqtrade-backtest` 的 ADXMomentum / BB_RSI | 验证框架用 |
| 适配层 | `Kyle-Kao2023/p1-overdrive-ns` | 只把外部信号接进 freqtrade |

## 七、第一轮（fork 群体）的增量

第一轮从 `davidzr/freqtrade-strategies` 出发：884 人、10,265 个去 fork 仓，其中 962 个量化仓，代码核实出 **121 个有策略代码、56 个有因子代码**（真做因子的约 10 个）。详见 `research/github-quant-graph/report.md`。

## 八、怎么用

- **要复现**：只看「证据」列有 `json` 的，克隆后直接用他们自己的配置跑 `freqtrade backtesting`。
- **要思路**：看第五节点评，先读 `populate_entry_trend` 的条件组合，不必读整个文件。
- **不要**把这些策略接实盘：几乎都没处理资金费、滑点、下架币，也没有样本外验证。

## 九、覆盖与未完成

- 只有 fork 边，star 群体完全没覆盖（GitHub 限制）。
- 只扩三层，第 4 层及以外没抓。
- 只对 2,837 个文件名命中关键词的仓做了核实，其余约 19.5 万个非 fork 仓没逐个看。
- 组织账号下的仓库没枚举。
- 24 个仓的文件树请求失败未补；私有仓、纯 notebook 仓（32 个）读不到实现。

## 十、复现命令

~~~bash
cd research/github-quant-graph-official
python crawl2.py seed
python crawl2.py repos --layer 1 && python crawl2.py expand --layer 1
python crawl2.py repos --layer 2 && python crawl2.py expand --layer 2
python crawl2.py repos --layer 3 && python crawl2.py verify
python fetch_strat.py && python fetch2.py && python fetch_root.py && python fetch_bt.py
python score3.py
~~~

