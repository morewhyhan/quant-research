# GitHub 量化圈子图谱：从 davidzr/freqtrade-strategies 出发的三层追踪

由 gen_md.py 从 data/*.jsonl 自动生成。README 原文已克隆到 readmes/<owner>__<repo>/README.md，供批量阅读。

## 一、起点与已知限制

- 起点：davidzr/freqtrade-strategies（566 star、250 fork，2024-02 后停更，**已归档**）
- **归档仓库的 star 名单被 GitHub 隐藏**：接口读到 stargazerCount=566，但 stargazers 列表 totalCount=0，网页也不返回用户。所以第一层只有 fork 者。
- 第一层：250 个 fork → 去重 **248 人**。官方 freqtrade 主仓/策略仓按要求本轮不加入，留待下一轮。
- 每一层同时记录人和仓库；边 = star / fork。

## 二、规模

| 层级 | 人数 | 全部仓库 | 去 fork 后 | 量化相关（量化分>=1） |
| --- | ---: | ---: | ---: | ---: |
| 第 0 层（起点） | 0 | 1 | 1 | 1 |
| 第 1 层 | 248 | 15790 | 2282 | 175 |
| 第 2 层 | 283 | 34809 | 3682 | 515 |
| 第 3 层 | 353 | 46261 | 4300 | 580 |
| **合计去重** | **884** | **96861** | **10265** | **1271** |

- README 克隆：成功 **243**，失败/无 README **42**；已展开 star/fork 名单的仓库 **937** 个。
- 请求全部走认证 API（5000 次/小时）；网络抖动由脚本重试，日志 data/crawl.log。

## 三、这个圈子里到底在做什么（只留核心量化仓库，按 star 排序前 150）

量化分 = 名称/描述/标签命中关键词个数，仅初筛；判断以 README 为准（本地已克隆的打 ✓）。

| 仓库 | 作者 | star | 语言 | 一句话 | 分 | README |
| --- | --- | ---: | --- | --- | ---: | --- |
| [pAulseperformance/awesome-pinescript](https://github.com/pAulseperformance/awesome-pinescript) | pAulseperformance | 2010 | Python | A Comprehensive Collection of Everything Related to Tradingview Pine Script.  | 3 | ✓ |
| [davidzr/freqtrade-strategies](https://github.com/davidzr/freqtrade-strategies) | davidzr | 566 | Python |  | 5 | - |
| [keithorange/PatternPy](https://github.com/keithorange/PatternPy) | keithorange | 482 | Python | 📈 PatternPy: A Python package revolutionizing trading analysis with high-speed pattern rec | 3 | ✓ |
| [just-nilux/awesome-tradingview](https://github.com/just-nilux/awesome-tradingview) | just-nilux | 468 |  | Curated list of noteworthy TradingView Strategies, Indicators and Alert Scripts for Tradin | 4 | ✓ |
| [jmrichardson/tuneta](https://github.com/jmrichardson/tuneta) | jmrichardson | 463 | Python | Intelligently optimizes technical indicators and optionally selects the least intercorrela | 2 | ✓ |
| [cloudQuant/backtrader](https://github.com/cloudQuant/backtrader) | cloudQuant | 219 | Python | Optimized Python fork of Backtrader for strategy backtesting and live trading, with vector | 6 | ✓ |
| [cyberjunky/3commas-cyber-bots](https://github.com/cyberjunky/3commas-cyber-bots) | cyberjunky | 219 | Python | 3Commas bot helpers, AltRank, GalaxyScore, Watchlists, Auto-Compound, TrailingStopLoss, Ta | 3 | ✓ |
| [imsatoshi/GeneTrader](https://github.com/imsatoshi/GeneTrader) | imsatoshi | 204 | Python | Genetic Algorithm Optimization for Trading Strategies | 4 | ✓ |
| [YuYuKunKun/chanlun.py](https://github.com/YuYuKunKun/chanlun.py) | YuYuKunKun | 170 | Python | 实现缠中说禅《教你炒股票108课》(缠论) 笔 线段 中枢 的识别 以及TradingView 前端 Backtrader 回测 | 2 | ✓ |
| [hugoguerrap/crypto-claude-desk](https://github.com/hugoguerrap/crypto-claude-desk) | hugoguerrap | 124 | Python | Multi-agent cryptocurrency intelligence system built with Claude Code. 6 AI agents, 66 MCP | 2 | ✓ |
| [just-nilux/awesome-freqtrade](https://github.com/just-nilux/awesome-freqtrade) | just-nilux | 100 |  | A continuously updated collection of Freqtrade and FreqAI Resources, Code Snippets, Strate | 6 | ✓ |
| [14790897/my-strategies](https://github.com/14790897/my-strategies) | 14790897 | 76 | Python |  | 1 | ✓ |
| [just-nilux/legendary_ta](https://github.com/just-nilux/legendary_ta) | just-nilux | 70 | Python | Python Trading Indicators for Freqtrade. Mostly conversion of MT4 and TradingView indicato | 5 | ✓ |
| [keithorange/HUGE_FreqTrade_Strategy_Collection](https://github.com/keithorange/HUGE_FreqTrade_Strategy_Collection) | keithorange | 59 | Python | A lot (HUGE AMOUNT) of freqtrade strategies pulled from github and other sources.  | 2 | ✓ |
| [stefanoviana/deepalpha](https://github.com/stefanoviana/deepalpha) | stefanoviana | 59 | Python | AI crypto trading bot with deep neural network (84.9% accuracy, 25 coins). BiLSTM + Attent | 7 | ✓ |
| [keithorange/CryptoSuperScreener](https://github.com/keithorange/CryptoSuperScreener) | keithorange | 54 | HTML | 🚀 CRYPTO SUPER SCREENER 🚀 Forget TradingView. THIS is the BEST Screener for Crypto (ALL ex | 3 | ✓ |
| [DutchCryptoDad/FreqtradeInstallAndConfig](https://github.com/DutchCryptoDad/FreqtradeInstallAndConfig) | DutchCryptoDad | 53 |  | Installation and configuration of a Freqtrade trading bot on Linux Mint | 4 | ✓ |
| [DutchCryptoDad/SecureFreqtradeServer](https://github.com/DutchCryptoDad/SecureFreqtradeServer) | DutchCryptoDad | 47 |  | Tips to secure your Freqtrade bot server | 3 | ✓ |
| [DigiTuccar/HistoricalDataForTradeBacktest](https://github.com/DigiTuccar/HistoricalDataForTradeBacktest) | DigiTuccar | 39 |  |  | 2 | - |
| [DutchCryptoDad/FreqtradeHyperoptGuide](https://github.com/DutchCryptoDad/FreqtradeHyperoptGuide) | DutchCryptoDad | 34 | Python | Repository that belongs to my hyperparameter optimisation video on Youtube | 2 | ✓ |
| [cloudQuant/alphalens](https://github.com/cloudQuant/alphalens) | cloudQuant | 30 | Python | Performance analysis of predictive (alpha) factors | 2 | ✓ |
| [pAulseperformance/cryptopanic_scraper](https://github.com/pAulseperformance/cryptopanic_scraper) | pAulseperformance | 30 | Jupyter Notebook | cryptopanic news feed scraper | 1 | ✓ |
| [ivanproskuryakov/ta-search](https://github.com/ivanproskuryakov/ta-search) | ivanproskuryakov | 30 | Python | Trade entry indicator detection library | 3 | ✓ |
| [DutchCryptoDad/FreqtradeMultibot](https://github.com/DutchCryptoDad/FreqtradeMultibot) | DutchCryptoDad | 25 | Python | Repository belonging to the Freqtrade multibot Youtube video | 3 | ✓ |
| [kowhi/Freqai-Strategy](https://github.com/kowhi/Freqai-Strategy) | kowhi | 23 |  |  | 1 | ✓ |
| [xsa-dev/hyperliquid-backtest](https://github.com/xsa-dev/hyperliquid-backtest) | xsa-dev | 22 | Rust |  | 2 | ✓ |
| [darkvolg/trendrider-strategy](https://github.com/darkvolg/trendrider-strategy) | darkvolg | 22 | Python | Open-source Freqtrade strategy from the TrendRider crypto bot. Live stats: trendrider.net/ | 8 | ✓ |
| [DutchCryptoDad/FreqtradePlotting](https://github.com/DutchCryptoDad/FreqtradePlotting) | DutchCryptoDad | 21 | Python | Github repository belonging to the youtube video about Freqtrade plotting | 2 | ✓ |
| [pAulseperformance/Binance-StochasticRSI](https://github.com/pAulseperformance/Binance-StochasticRSI) | pAulseperformance | 21 | Python | Binance StochasticRSI Indicator | 2 | ✓ |
| [14790897/ldo_coin](https://github.com/14790897/ldo_coin) | 14790897 | 18 | TypeScript | crypto for linuxdo | 1 | ✓ |
| [DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners](https://github.com/DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners) | DutchCryptoDad | 18 | Python | Files belonging to my Youtube video "Freqtrade Bot strategy development for beginners" | 4 | ✓ |
| [DutchCryptoDad/continue](https://github.com/DutchCryptoDad/continue) | DutchCryptoDad | 17 |  | My Continue Config file | 1 | ✓ |
| [cloudQuant/pymt5](https://github.com/cloudQuant/pymt5) | cloudQuant | 17 | Python | MT5 web API for python | 1 | ✓ |
| [cyberjunky/AI---LLMs-For-Automated-Trading](https://github.com/cyberjunky/AI---LLMs-For-Automated-Trading) | cyberjunky | 17 |  | Algorithmic trading LLMs | 1 | ✓ |
| [DutchCryptoDad/FreqtradeServiceDockerInstallLinux](https://github.com/DutchCryptoDad/FreqtradeServiceDockerInstallLinux) | DutchCryptoDad | 16 |  | Install Docker and Freqtrade trading bot as a Linux service | 4 | ✓ |
| [DutchCryptoDad/FreqtradeDataAnalysisWithJupyterNotebooks](https://github.com/DutchCryptoDad/FreqtradeDataAnalysisWithJupyterNotebooks) | DutchCryptoDad | 15 | Jupyter Notebook | Repository beloning to the video Freqtrade data analysis with Jupyter Notebooks | 2 | ✓ |
| [stefanoviana/crypto-pump-scanner](https://github.com/stefanoviana/crypto-pump-scanner) | stefanoviana | 15 | Python | Real-time crypto pump detector for Bybit. Monitors 500+ pairs every 3s, auto-trades volume | 6 | ✓ |
| [syuraj/smart-money](https://github.com/syuraj/smart-money) | syuraj | 15 |  |  | 1 | ✓ |
| [pi-2r/Quant-Science](https://github.com/pi-2r/Quant-Science) | pi-2r | 15 | Jupyter Notebook | Python Quant Stack | 1 | ✓ |
| [nodalytics/metatrader-terminal](https://github.com/nodalytics/metatrader-terminal) | nodalytics | 14 | Python | MetaTrader Terminals with APIs(REST and Websockets) | 2 | ✓ |
| [keithorange/FreqTradeCustomOrders](https://github.com/keithorange/FreqTradeCustomOrders) | keithorange | 14 | Python | Enhance your trading with advanced custom order placements, including specialized trailing | 6 | ✓ |
| [handiko/TradingStrategy-Public](https://github.com/handiko/TradingStrategy-Public) | handiko | 14 | MQL5 | My collections of several trading strategies i made for anyone to use | 3 | ✓ |
| [cyberjunky/freqtrade-cyber-bots](https://github.com/cyberjunky/freqtrade-cyber-bots) | cyberjunky | 14 | Python | Freqtrade bot helpers and strategies | 3 | ✓ |
| [DutchCryptoDad/FreqtradeUtillityCommands](https://github.com/DutchCryptoDad/FreqtradeUtillityCommands) | DutchCryptoDad | 12 |  | Overview of Freqtrade utillity commandfs | 2 | ✓ |
| [bep20/bep20-token-generator](https://github.com/bep20/bep20-token-generator) | bep20 | 12 |  | Create your own ERC20 or BEP20 Token in less than a minute with the most used Smart Contra | 1 | ✓ |
| [syuraj/stocks-prediction-engine](https://github.com/syuraj/stocks-prediction-engine) | syuraj | 12 | Python | Plots stock prediction using fb-prophet with data from alphavantage | 1 | - |
| [darkvolg/Trading](https://github.com/darkvolg/Trading) | darkvolg | 12 | TypeScript | Open-source crypto trading strategy for Freqtrade. Multi-indicator confluence + hyperopt-t | 8 | ✓ |
| [just-nilux/freqtrade_questdb](https://github.com/just-nilux/freqtrade_questdb) | just-nilux | 11 | Python | Freqtrade consumer strategy to receive the dataframes of producers and store them in Quest | 2 | ✓ |
| [cloudQuant/backtrader_web](https://github.com/cloudQuant/backtrader_web) | cloudQuant | 11 | Python | AI for Investor: web-based full-cycle Backtrader strategy platform (Vue 3 + FastAPI) cover | 5 | ✓ |
| [fearless-spider/IKH-Quant-Connect](https://github.com/fearless-spider/IKH-Quant-Connect) | fearless-spider | 10 | Python | Ichimoku Kinko Hyo strategy powered by Quant Connect for Python | 2 | ✓ |
| [handiko/Polymarket-Market-Finder](https://github.com/handiko/Polymarket-Market-Finder) | handiko | 10 | Python | Deterministically find the binary outcome crypto market on Polymarket using real-time time | 4 | ✓ |
| [handiko/Reverse-RSI-Forex-Strategy](https://github.com/handiko/Reverse-RSI-Forex-Strategy) | handiko | 10 |  | TradingView - Reverse RSI Forex Scalper | 2 | ✓ |
| [cloudQuant/fincore](https://github.com/cloudQuant/fincore) | cloudQuant | 9 | Python | Quantitative performance & risk analytics: 150+ financial metrics, portfolio optimization, | 2 | ✓ |
| [pAulseperformance/cryptopanic_API_Wrapper](https://github.com/pAulseperformance/cryptopanic_API_Wrapper) | pAulseperformance | 9 | Python | CryptoPanic API Wrapper for Python  | 1 | ✓ |
| [cyberjunky/home-assistant-bitaxe_monitor](https://github.com/cyberjunky/home-assistant-bitaxe_monitor) | cyberjunky | 9 | Python | The Bitaxe monitor integration allows you to expose data from Bitaxe solo miners to Home A | 1 | ✓ |
| [amoghkini/Algo-Trading-Framework](https://github.com/amoghkini/Algo-Trading-Framework) | amoghkini | 9 | Python | This is the basic algo trading framework for low to medium frequency trading. | 1 | ✓ |
| [YuYuKunKun/chanlun.c99](https://github.com/YuYuKunKun/chanlun.c99) | YuYuKunKun | 9 | C | 缠论多层次技术分析库。Python参考实现 +   C99高性能移植，双版输出逐笔完全一致。Python C API原生扩展  ，多线程安全，K线多周期合成，变动即重建架构。 | 3 | ✓ |
| [bep20/Cryptocurrency-Creator](https://github.com/bep20/Cryptocurrency-Creator) | bep20 | 8 | HTML | Cryptocurrency Token  Generator is the easiest and fastest way To Create ERC20 Token. Crea | 1 | - |
| [AzureKn1ght/AMM-Volume-Bot](https://github.com/AzureKn1ght/AMM-Volume-Bot) | AzureKn1ght | 8 | JavaScript | AMM Volume Bot | 3 | ✓ |
| [AzureKn1ght/philosopher](https://github.com/AzureKn1ght/philosopher) | AzureKn1ght | 8 |  | This is a Tradingview Algo I made.  | 1 | ✓ |
| [ASGDLO/Quantitative-Binance-Futures](https://github.com/ASGDLO/Quantitative-Binance-Futures) | ASGDLO | 7 | Python | old spot version to futures trading mode | 3 | ✓ |
| [Henrikmatos/crypto-screener](https://github.com/Henrikmatos/crypto-screener) | Henrikmatos | 7 |  | Application for calculating the ratings based on the indicators (SMA 20, SMA 50, SMA 200), | 2 | ✓ |
| [cyberjunky/home-assistant-bitvavo](https://github.com/cyberjunky/home-assistant-bitvavo) | cyberjunky | 7 | Python | The Bitvavo integration allows you to expose data from Bitvavo to Home Assistant. | 1 | ✓ |
| [vlameiras/tradingview-webhook-integration](https://github.com/vlameiras/tradingview-webhook-integration) | vlameiras | 6 | Python | A trading bot that receives signals from TradingView and automates trades on Binance, with | 6 | ✓ |
| [keithorange/FreqTrade_Helpers](https://github.com/keithorange/FreqTrade_Helpers) | keithorange | 6 | Python | Helpers and Tools and Various Scripts Making FreqTrade 10000000000000x better | 5 | - |
| [DutchCryptoDad/Freqtrade-user-Interface-and-REST-API](https://github.com/DutchCryptoDad/Freqtrade-user-Interface-and-REST-API) | DutchCryptoDad | 6 |  | Set up Freqtrade with graphical user interface and REST API | 2 | ✓ |
| [beemo88/OrderFlowTradingAlgoSierraChart](https://github.com/beemo88/OrderFlowTradingAlgoSierraChart) | beemo88 | 6 | C++ | This repository contains an order flow trading strategy implemented for Sierra Chart.  | 2 | ✓ |
| [bep20/crypto-token-generator](https://github.com/bep20/crypto-token-generator) | bep20 | 6 | HTML | Cryptocurrency Token  Generator is the easiest and fastest way To Create ERC20 Token. Crea | 1 | - |
| [mfzhang/20250613_DUO-AI-TradingBot](https://github.com/mfzhang/20250613_DUO-AI-TradingBot) | mfzhang | 6 |  | Reflective AI-powered crypto trading bot using Freqtrade, Bitvavo, GPT, and Grok for auton | 4 | ✓ |
| [handiko/Trading-Strategy-Development-Example](https://github.com/handiko/Trading-Strategy-Development-Example) | handiko | 6 | MQL5 | Example of trading strategy development on MQL5 | 2 | ✓ |
| [handiko/machine-learning-stock-backtesting](https://github.com/handiko/machine-learning-stock-backtesting) | handiko | 6 | Python | Can a machine learning model beat buy-and-hold on Indonesian stocks? This project builds,  | 5 | ✓ |
| [cyberjunky/freqtrade-strategies](https://github.com/cyberjunky/freqtrade-strategies) | cyberjunky | 6 | Python | My freqtrade strategies | 2 | ✓ |
| [hrodrig/freqhub](https://github.com/hrodrig/freqhub) | hrodrig | 6 | TypeScript | Freqhub is a multi-bot dashboard for Freqtrade, designed to monitor and control multiple t | 5 | ✓ |
| [nodalytics/nt_adapters](https://github.com/nodalytics/nt_adapters) | nodalytics | 5 | Python | Custom Nautilus Trader Adapters  | 2 | ✓ |
| [santatic/bitter](https://github.com/santatic/bitter) | santatic | 5 | TypeScript | Trading robot base on TypeScript | 4 | ✓ |
| [ygowill/ChatgptVoiceUnlock](https://github.com/ygowill/ChatgptVoiceUnlock) | ygowill | 5 | JavaScript | Quantumult X rules to enable voice conversation feature on iOS ChatGPT app | 1 | ✓ |
| [keithorange/FastLoad_FreqUI_MultiBots](https://github.com/keithorange/FastLoad_FreqUI_MultiBots) | keithorange | 5 | Python | Quickly Load MULTIPLE FreqTrade strategies/bots into FreqUI! No more MANUAL typing! From f | 5 | ✓ |
| [keithorange/FreeQuantumRandomGenerator](https://github.com/keithorange/FreeQuantumRandomGenerator) | keithorange | 5 | Python | Quantum Random Number Generator in Python using Webcam | 1 | ✓ |
| [DutchCryptoDad/dutchcryptodad](https://github.com/DutchCryptoDad/dutchcryptodad) | DutchCryptoDad | 5 |  | DCD github website | 1 | ✓ |
| [just-nilux/ProfitView-Syntax-Library](https://github.com/just-nilux/ProfitView-Syntax-Library) | just-nilux | 5 | Shell | A collection of snippets to use with ProfitView | 3 | ✓ |
| [cloudQuant/backtrader_cpp](https://github.com/cloudQuant/backtrader_cpp) | cloudQuant | 5 | C++ | rewrite backtrader in cpp | 6 | ✓ |
| [mfzhang/20250610_bitunix-automated-crypto-trading](https://github.com/mfzhang/20250610_bitunix-automated-crypto-trading) | mfzhang | 5 |  | bitunix automated crypto trading | 2 | ✓ |
| [handiko/RSI-2-Stock-Trading-Strategy-Pinescript](https://github.com/handiko/RSI-2-Stock-Trading-Strategy-Pinescript) | handiko | 5 |  | Simple, yet robust, Pine Script trading strategy designed for use on TradingView. The stra | 4 | ✓ |
| [blackcat1402/pinescript_automated_strategies_and_studies](https://github.com/blackcat1402/pinescript_automated_strategies_and_studies) | blackcat1402 | 5 |  | Trading indicators and strategies written in PineScript | 3 | ✓ |
| [amer2040/Jup-arbitrage-with-Core](https://github.com/amer2040/Jup-arbitrage-with-Core) | amer2040 | 5 | TypeScript | Arbitrage bot on Solana with Jup-ag Core | 2 | ✓ |
| [forex24/tv_ib](https://github.com/forex24/tv_ib) | forex24 | 5 | HTML | Tradingview for interactivebrokers desktop application | 1 | ✓ |
| [syuraj/CandleStick_Charts_from_TradingView](https://github.com/syuraj/CandleStick_Charts_from_TradingView) | syuraj | 5 | Java | Displays CandleStick charts from TradingView.com.
Saves your watchlist using SQLLite db.
N | 1 | - |
| [DutchCryptoDad/rag](https://github.com/DutchCryptoDad/rag) | DutchCryptoDad | 4 | Python | This project implements a Retrieval Augmented Generation (RAG) system using Ollama, LangCh | 1 | ✓ |
| [DutchCryptoDad/FreqtradeTelegram](https://github.com/DutchCryptoDad/FreqtradeTelegram) | DutchCryptoDad | 4 |  | Setting up a Telegram bot for Freqtrade | 3 | ✓ |
| [cloudQuant/woniunote](https://github.com/cloudQuant/woniunote) | cloudQuant | 4 | JavaScript | A blog and website (https://www.yunjinqi.top) written by python, flask, html, css, javascr | 1 | ✓ |
| [baxr6/FreqForge](https://github.com/baxr6/FreqForge) | baxr6 | 4 | JavaScript | The Freqtrade Strategy & Backtesting Platform - Build • Test • Analyze • Optimize | 3 | ✓ |
| [handiko/RSI-2-Portfolio-Trading-Strategy-Backtester](https://github.com/handiko/RSI-2-Portfolio-Trading-Strategy-Backtester) | handiko | 4 | Jupyter Notebook | This Python script implements and backtests a multi-asset trading strategy on a portfolio. | 5 | ✓ |
| [MapleFrogStudio/hobbytrader](https://github.com/MapleFrogStudio/hobbytrader) | MapleFrogStudio | 4 | Python | Hobby trader is a python package for algorithmic trading and backtesting on multiple asset | 3 | ✓ |
| [MapleFrogStudio/algo_vibes_SP500_RSI](https://github.com/MapleFrogStudio/algo_vibes_SP500_RSI) | MapleFrogStudio | 4 | HTML | Algovibe's RSI Strategy on S&P Stocks | 2 | ✓ |
| [keithorange/SuperFastBacktest](https://github.com/keithorange/SuperFastBacktest) | keithorange | 3 | Python | The #1 FASTEST Backtest software in Python for Stocks, Crypto, etc.! Vectorized and Parall | 2 | ✓ |
| [jifengthu/high-frequency-trading-system-simulation](https://github.com/jifengthu/high-frequency-trading-system-simulation) | jifengthu | 3 |  | A high-performance C++ High-Frequency Trading (HFT) simulation system designed for ultra-l | 4 | ✓ |
| [Khanhlinhdang/FuturesTrading](https://github.com/Khanhlinhdang/FuturesTrading) | Khanhlinhdang | 3 | Python | Several functions that are commonly used in futures trading | 1 | ✓ |
| [just-nilux/AdvancedCryptoTradingEnvironment](https://github.com/just-nilux/AdvancedCryptoTradingEnvironment) | just-nilux | 3 |  | The AdvancedCryptoTradingEnvironment is an OpenAI Gym environment that provides a realisti | 4 | - |
| [just-nilux/awesome-ml-trading](https://github.com/just-nilux/awesome-ml-trading) | just-nilux | 3 |  | Curated list of repos, guides and papers help you build kick-ass ML powered trading softwa | 1 | ✓ |
| [cloudQuant/cloudQuant](https://github.com/cloudQuant/cloudQuant) | cloudQuant | 3 |  | Config files for my GitHub profile. | 4 | ✓ |
| [mfzhang/nira-trading-agent](https://github.com/mfzhang/nira-trading-agent) | mfzhang | 3 |  |  📊 A Python bot for automated crypto market analysis using RSI, MACD, Bollinger Bands, Fib | 4 | ✓ |
| [baxr6/NFIForge](https://github.com/baxr6/NFIForge) | baxr6 | 3 | Python | Self-hosted real-time dashboard for freqtrade bots: live positions, risk, funding, signal  | 5 | ✓ |
| [handiko/Improvement-to-an-existing-strategy](https://github.com/handiko/Improvement-to-an-existing-strategy) | handiko | 3 | MQL5 | An Example of How to Improve the Existing Trading Strategy in MQL5 | 2 | ✓ |
| [handiko/Easy-Money](https://github.com/handiko/Easy-Money) | handiko | 3 |  | Easy Money Forex Strategy | 1 | ✓ |
| [pAulseperformance/freqtradeui](https://github.com/pAulseperformance/freqtradeui) | pAulseperformance | 3 | Python | Web UI for freqtrader | 1 | - |
| [pAulseperformance/telegram_marketpulse](https://github.com/pAulseperformance/telegram_marketpulse) | pAulseperformance | 3 | Python | Telegram bot for analysing crypto. | 2 | - |
| [ivanproskuryakov/ta-predict](https://github.com/ivanproskuryakov/ta-predict) | ivanproskuryakov | 3 | Python | ohlc analysis and forecasting | 2 | ✓ |
| [blackcat1402/pinescript-1](https://github.com/blackcat1402/pinescript-1) | blackcat1402 | 3 |  | collection of pine scripts for trading bot automation | 2 | ✓ |
| [cyberjunky/qfl-tradingview-3commas](https://github.com/cyberjunky/qfl-tradingview-3commas) | cyberjunky | 3 | Python | Instructions to setup Prosum QFL on TradingView and 3Commas | 1 | ✓ |
| [ssh352/lobster-tools](https://github.com/ssh352/lobster-tools) | ssh352 | 3 |  | [NOTE: Alpha Stage] Python package for working with LOBSTER data (the limit order book dat | 1 | ✓ |
| [yuss777/FundingRateArbitrage](https://github.com/yuss777/FundingRateArbitrage) | yuss777 | 3 |  | 资金费率套利框架TEST | 1 | - |
| [yuss777/Cross-ExchangeArbitrage](https://github.com/yuss777/Cross-ExchangeArbitrage) | yuss777 | 3 |  | Cross-Exchange Funding Rate Arbitrage Bot | 2 | ✓ |
| [ramakrishnamekala129/tradingviewwebhooksbotByRK](https://github.com/ramakrishnamekala129/tradingviewwebhooksbotByRK) | ramakrishnamekala129 | 3 | JavaScript |  | 1 | ✓ |
| [youngboiiii/HOPEFX-AI-TRADING](https://github.com/youngboiiii/HOPEFX-AI-TRADING) | youngboiiii | 3 |  | ADVANCED AI POWER XAUUSD trading framework with machine learning, real time analysis, mult | 2 | ✓ |
| [Onelittledragon/Options-System](https://github.com/Onelittledragon/Options-System) | Onelittledragon | 3 |  | Autonomous, production-grade local futures-trading system — Phase 1 CME micro futures (MES | 2 | ✓ |
| [shubhampachori12110095/BrainyCharts](https://github.com/shubhampachori12110095/BrainyCharts) | shubhampachori12110095 | 3 |  | Python Wrapper For Tradingview's Advanced Charts | 1 | ✓ |
| [tedpark/agentic-quant-trading-python](https://github.com/tedpark/agentic-quant-trading-python) | tedpark | 3 | Python |  | 2 | ✓ |
| [amumuku/CEX_funding_rate_arbitrage](https://github.com/amumuku/CEX_funding_rate_arbitrage) | amumuku | 3 |  | Funding rate arbitrage on cryptocurrency on CEX | 2 | ✓ |
| [quantspub/quantitative_finance_academic_research](https://github.com/quantspub/quantitative_finance_academic_research) | quantspub | 2 |  | Collection of academic research papers in the field of Quantitative Finance | 1 | ✓ |
| [keithorange/TradingGame](https://github.com/keithorange/TradingGame) | keithorange | 2 | JavaScript | Fun Trading Game with Fast-Forward Feature! (BETTER THAN PAPER TRADING x100) | 1 | - |
| [keithorange/FreqTradeFileInterface](https://github.com/keithorange/FreqTradeFileInterface) | keithorange | 2 | Python | Enabling External Control and Data Exchange through File-Based Communication. Expand your  | 6 | ✓ |
| [jiaoyigui/freqtrade-21days](https://github.com/jiaoyigui/freqtrade-21days) | jiaoyigui | 2 | Python |  | 1 | ✓ |
| [olivierdd/TradeIQ_Order_Blocks_STRATEGY](https://github.com/olivierdd/TradeIQ_Order_Blocks_STRATEGY) | olivierdd | 2 |  |  | 2 | ✓ |
| [astrafeng/Multi-Threaded-Algorithmic-Trading-System](https://github.com/astrafeng/Multi-Threaded-Algorithmic-Trading-System) | astrafeng | 2 | C++ | Beach Tech is a cutting-edge high-frequency trading system that supports market-making and | 3 | ✓ |
| [Tapanhaz/AutoTradingKit](https://github.com/Tapanhaz/AutoTradingKit) | Tapanhaz | 2 |  | This is a free software designed for traders and developers. | 2 | ✓ |
| [just-nilux/freqtrade_custom](https://github.com/just-nilux/freqtrade_custom) | just-nilux | 2 | Python | Freqtrade ML Strategies | 2 | ✓ |
| [just-nilux/LemonTrading](https://github.com/just-nilux/LemonTrading) | just-nilux | 2 |  | This is an indicator for tradingview which makes use of Bollinger Band and Keltner Channel | 3 | - |
| [just-nilux/aat.crypto](https://github.com/just-nilux/aat.crypto) | just-nilux | 2 |  | aat integration with cryptocurrency brokerages and exchanges | 1 | ✓ |
| [aizwellenstan/OptionStrategies](https://github.com/aizwellenstan/OptionStrategies) | aizwellenstan | 2 | Python | https://ibkr.com/referral/zhenwei375 | 1 | - |
| [cloudQuant/bt_api_py](https://github.com/cloudQuant/bt_api_py) | cloudQuant | 2 | Python | A Python SDK for Multi-Exchange Integration with Standardized API | 4 | ✓ |
| [cloudQuant/bt_api_ctp](https://github.com/cloudQuant/bt_api_ctp) | cloudQuant | 2 | C++ | Exchange adapter package for bt_api | 2 | ✓ |
| [cloudQuant/ai-for-investor](https://github.com/cloudQuant/ai-for-investor) | cloudQuant | 2 | Python | ai tools for investor | 4 | ✓ |
| [cloudQuant/opendata](https://github.com/cloudQuant/opendata) | cloudQuant | 2 | Python | A financial data middle platform Python library that periodically fetches market data from | 1 | ✓ |
| [cloudQuant/akshare_web](https://github.com/cloudQuant/akshare_web) | cloudQuant | 2 | Python | akshare manager | 1 | ✓ |
| [cloudQuant/cybacktrader](https://github.com/cloudQuant/cybacktrader) | cloudQuant | 2 | Python | using cython refactor the backtrader | 2 | ✓ |
| [xsa-dev/jesse-optimization-cli](https://github.com/xsa-dev/jesse-optimization-cli) | xsa-dev | 2 | Python | CLI tool for creating and monitoring optimization sessions for Jesse Trading Bot trading s | 3 | ✓ |
| [handiko/USDT-IDR-Monitoring-Dashboard](https://github.com/handiko/USDT-IDR-Monitoring-Dashboard) | handiko | 2 | Python | A high-fidelity monitoring terminal for the USDT/IDR pair, built for liquidity analysis an | 1 | ✓ |
| [akatasonov/grin-node](https://github.com/akatasonov/grin-node) | akatasonov | 2 | Dockerfile | Dockerized node for the Grin cryptocurrency | 1 | ✓ |
| [cyberjunky/AI-Agent-Trading-System](https://github.com/cyberjunky/AI-Agent-Trading-System) | cyberjunky | 2 | Python |  | 1 | ✓ |
| [cyberjunky/blofin-proxy](https://github.com/cyberjunky/blofin-proxy) | cyberjunky | 2 | Python | WS-fed caching REST proxy for BloFin — collapses Freqtrade's market-data traffic onto webs | 3 | ✓ |
| [hrodrig/freqhub-strategies](https://github.com/hrodrig/freqhub-strategies) | hrodrig | 2 | Python | Example and commonly strategies to use with FreqHub. | 1 | ✓ |
| [tomjrtsmith/Strategies](https://github.com/tomjrtsmith/Strategies) | tomjrtsmith | 2 |  | Repository of collected and tested strategies (and some more...) | 1 | ✓ |
| [Onelittledragon/alpharadar](https://github.com/Onelittledragon/alpharadar) | Onelittledragon | 2 |  | Zero-cost alpha discovery engine. Find asymmetric breakout companies (the next Palantir, S | 1 | ✓ |
| [syuraj/ict-silver-bullet-indicator](https://github.com/syuraj/ict-silver-bullet-indicator) | syuraj | 2 |  | ICT Silver Bullet Indicator | 1 | - |
| [amircp/ZigZag](https://github.com/amircp/ZigZag) | amircp | 2 | JavaScript | Creating a toolbox set of technical indicators. | 1 | ✓ |
| [gorilik324/TradingBot-2](https://github.com/gorilik324/TradingBot-2) | gorilik324 | 2 |  | Trading bot based ByBit on a crypto exchange. ASP.NET Core 7.0 + MongoDB + SignalR + Seril | 5 | - |
| [mybharathraj/FDS-PineScriptUltimate](https://github.com/mybharathraj/FDS-PineScriptUltimate) | mybharathraj | 2 |  | All in One Pine Script For Use at STOCK Markets and Crypto Markets | 1 | ✓ |
| [AntonioRitucci/strategies](https://github.com/AntonioRitucci/strategies) | AntonioRitucci | 1 |  | Templates for Quant Trading | 3 | - |
| [nodalytics/till_infinity](https://github.com/nodalytics/till_infinity) | nodalytics | 1 | Python | Prices the market with models of where volatility turns. | 5 | ✓ |
| [jonlemofficial/SDL_trading](https://github.com/jonlemofficial/SDL_trading) | jonlemofficial | 1 | HTML | A simple Binance chart viewer for crypto trading using SDL3 lib | 3 | ✓ |

## 三点五、策略与因子：真实存量（看代码，不看名字）

做法：对每个核心量化仓库调 GitHub git tree 拿完整文件列表，再抓最多 3 个 .py 原文，用 IStrategy / populate_indicators / populate_entry_trend / populate_exit_trend 判策略，用 factor / alpha / alphalens 文件名判因子。所以下面的数量不是关键词命中，是仓库里真有这样的代码。

| 类别 | 数量 | 口径 |
| --- | ---: | --- |
| 核心量化仓库（去 fork） | 962 | 名称/描述/标签命中量化关键词 |
| 有策略代码的仓库 | **121** | 其中 freqtrade 风格 107、Pine 10、MQL 10（可重叠） |
| 策略 .py 文件 | **711** | 单仓按 80 个截断，实际更多 |
| 有因子代码的仓库 | **56** | 多数是借用词（撮合引擎的 factor、绩效指标），真做因子约 10 个 |

### 策略仓库（真有策略代码，按 star）

| 仓库 | star | 策略 py | Pine | MQL | 一句话 |
| --- | ---: | ---: | ---: | ---: | --- |
| [davidzr/freqtrade-strategies](https://github.com/davidzr/freqtrade-strategies) | 566 | 80 | 0 | 0 |  |
| [imsatoshi/GeneTrader](https://github.com/imsatoshi/GeneTrader) | 204 | 8 | 0 | 0 | Genetic Algorithm Optimization for Trading Strategies |
| [14790897/my-strategies](https://github.com/14790897/my-strategies) | 76 | 2 | 0 | 0 |  |
| [keithorange/HUGE_FreqTrade_Strategy_Collection](https://github.com/keithorange/HUGE_FreqTrade_Strategy_Collection) | 59 | 9 | 0 | 0 | A lot (HUGE AMOUNT) of freqtrade strategies pulled from github and other sources |
| [DutchCryptoDad/FreqtradeHyperoptGuide](https://github.com/DutchCryptoDad/FreqtradeHyperoptGuide) | 34 | 3 | 0 | 0 | Repository that belongs to my hyperparameter optimisation video on Youtube |
| [ivanproskuryakov/ta-search](https://github.com/ivanproskuryakov/ta-search) | 30 | 7 | 0 | 0 | Trade entry indicator detection library |
| [DutchCryptoDad/FreqtradeMultibot](https://github.com/DutchCryptoDad/FreqtradeMultibot) | 25 | 3 | 0 | 0 | Repository belonging to the Freqtrade multibot Youtube video |
| [kowhi/Freqai-Strategy](https://github.com/kowhi/Freqai-Strategy) | 23 | 4 | 0 | 0 |  |
| [darkvolg/trendrider-strategy](https://github.com/darkvolg/trendrider-strategy) | 22 | 1 | 0 | 0 | Open-source Freqtrade strategy from the TrendRider crypto bot. Live stats: trend |
| [DutchCryptoDad/FreqtradePlotting](https://github.com/DutchCryptoDad/FreqtradePlotting) | 21 | 2 | 0 | 0 | Github repository belonging to the youtube video about Freqtrade plotting |
| [DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners](https://github.com/DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners) | 18 | 4 | 0 | 0 | Files belonging to my Youtube video "Freqtrade Bot strategy development for begi |
| [keithorange/FreqTradeCustomOrders](https://github.com/keithorange/FreqTradeCustomOrders) | 14 | 9 | 0 | 0 | Enhance your trading with advanced custom order placements, including specialize |
| [handiko/TradingStrategy-Public](https://github.com/handiko/TradingStrategy-Public) | 14 | 0 | 0 | 4 | My collections of several trading strategies i made for anyone to use |
| [cyberjunky/freqtrade-cyber-bots](https://github.com/cyberjunky/freqtrade-cyber-bots) | 14 | 4 | 0 | 0 | Freqtrade bot helpers and strategies |
| [just-nilux/freqtrade_questdb](https://github.com/just-nilux/freqtrade_questdb) | 11 | 0 | 0 | 0 | Freqtrade consumer strategy to receive the dataframes of producers and store the |
| [cloudQuant/backtrader_web](https://github.com/cloudQuant/backtrader_web) | 11 | 2 | 0 | 0 | AI for Investor: web-based full-cycle Backtrader strategy platform (Vue 3 + Fast |
| [handiko/Reverse-RSI-Forex-Strategy](https://github.com/handiko/Reverse-RSI-Forex-Strategy) | 10 | 0 | 1 | 0 | TradingView - Reverse RSI Forex Scalper |
| [fearless-spider/IKH-Quant-Connect](https://github.com/fearless-spider/IKH-Quant-Connect) | 10 | 1 | 0 | 0 | Ichimoku Kinko Hyo strategy powered by Quant Connect for Python |
| [amoghkini/Algo-Trading-Framework](https://github.com/amoghkini/Algo-Trading-Framework) | 9 | 1 | 0 | 0 | This is the basic algo trading framework for low to medium frequency trading. |
| [mfzhang/20250613_DUO-AI-TradingBot](https://github.com/mfzhang/20250613_DUO-AI-TradingBot) | 6 | 2 | 0 | 0 | Reflective AI-powered crypto trading bot using Freqtrade, Bitvavo, GPT, and Grok |
| [keithorange/FreqTrade_Helpers](https://github.com/keithorange/FreqTrade_Helpers) | 6 | 3 | 0 | 0 | Helpers and Tools and Various Scripts Making FreqTrade 10000000000000x better |
| [hrodrig/freqhub](https://github.com/hrodrig/freqhub) | 6 | 3 | 0 | 0 | Freqhub is a multi-bot dashboard for Freqtrade, designed to monitor and control  |
| [handiko/Trading-Strategy-Development-Example](https://github.com/handiko/Trading-Strategy-Development-Example) | 6 | 0 | 0 | 4 | Example of trading strategy development on MQL5 |
| [cyberjunky/freqtrade-strategies](https://github.com/cyberjunky/freqtrade-strategies) | 6 | 3 | 0 | 0 | My freqtrade strategies |
| [santatic/bitter](https://github.com/santatic/bitter) | 5 | 0 | 1 | 1 | Trading robot base on TypeScript |
| [keithorange/FastLoad_FreqUI_MultiBots](https://github.com/keithorange/FastLoad_FreqUI_MultiBots) | 5 | 0 | 0 | 0 | Quickly Load MULTIPLE FreqTrade strategies/bots into FreqUI! No more MANUAL typi |
| [handiko/RSI-2-Stock-Trading-Strategy-Pinescript](https://github.com/handiko/RSI-2-Stock-Trading-Strategy-Pinescript) | 5 | 0 | 1 | 0 | Simple, yet robust, Pine Script trading strategy designed for use on TradingView |
| [blackcat1402/pinescript_automated_strategies_and_studies](https://github.com/blackcat1402/pinescript_automated_strategies_and_studies) | 5 | 0 | 3 | 0 | Trading indicators and strategies written in PineScript |
| [handiko/Improvement-to-an-existing-strategy](https://github.com/handiko/Improvement-to-an-existing-strategy) | 3 | 0 | 0 | 6 | An Example of How to Improve the Existing Trading Strategy in MQL5 |
| [tomjrtsmith/Strategies](https://github.com/tomjrtsmith/Strategies) | 2 | 2 | 0 | 0 | Repository of collected and tested strategies (and some more...) |
| [olivierdd/TradeIQ_Order_Blocks_STRATEGY](https://github.com/olivierdd/TradeIQ_Order_Blocks_STRATEGY) | 2 | 0 | 4 | 0 |  |
| [keithorange/FreqTradeFileInterface](https://github.com/keithorange/FreqTradeFileInterface) | 2 | 2 | 0 | 0 | Enabling External Control and Data Exchange through File-Based Communication. Ex |
| [jiaoyigui/freqtrade-21days](https://github.com/jiaoyigui/freqtrade-21days) | 2 | 21 | 0 | 0 |  |
| [hrodrig/freqhub-strategies](https://github.com/hrodrig/freqhub-strategies) | 2 | 13 | 0 | 0 | Example and commonly strategies to use with FreqHub. |
| [cyberjunky/AI-Agent-Trading-System](https://github.com/cyberjunky/AI-Agent-Trading-System) | 2 | 1 | 0 | 0 |  |
| [cloudQuant/cybacktrader](https://github.com/cloudQuant/cybacktrader) | 2 | 1 | 0 | 0 | using cython refactor the backtrader |
| [cloudQuant/ai-for-investor](https://github.com/cloudQuant/ai-for-investor) | 2 | 2 | 0 | 0 | ai tools for investor |
| [aizwellenstan/OptionStrategies](https://github.com/aizwellenstan/OptionStrategies) | 2 | 0 | 0 | 0 | https://ibkr.com/referral/zhenwei375 |
| [webclinic017/ibkr-options-trading-bot](https://github.com/webclinic017/ibkr-options-trading-bot) | 1 | 8 | 0 | 0 | Automated options trading bot for Interactive Brokers - 6 strategies, risk engin |
| [thetpaingunicorn/webull-trader](https://github.com/thetpaingunicorn/webull-trader) | 1 | 13 | 0 | 0 | Trading bot for day trade and swing trade powered by Webull platform |
| [lovehedy24/TRADING](https://github.com/lovehedy24/TRADING) | 1 | 0 | 0 | 0 |  |
| [cyberjunky/DUO-AI-TradingBot](https://github.com/cyberjunky/DUO-AI-TradingBot) | 1 | 10 | 0 | 0 | Reflective AI-powered crypto trading bot using Freqtrade, Bitvavo, GPT, and Grok |
| [atanasvasilevjourney/aster_robotics](https://github.com/atanasvasilevjourney/aster_robotics) | 1 | 1 | 0 | 0 | astertradingbots |
| [atanasvasilevjourney/Inside-Bar-Breakout-Trading-Strategy-Multi-Bar](https://github.com/atanasvasilevjourney/Inside-Bar-Breakout-Trading-Strategy-Multi-Bar) | 1 | 0 | 0 | 0 | Inside Bar Breakout Trading Strategy (Multi-Bar Optimized) outlines a high-proba |
| [atanasvasilevjourney/ClawdTraderAgent](https://github.com/atanasvasilevjourney/ClawdTraderAgent) | 1 | 0 | 1 | 0 | Automated Tradovate futures trading bot with risk management and breakout strate |
| [abydongroup/abydon-strategies](https://github.com/abydongroup/abydon-strategies) | 1 | 0 | 0 | 0 | abydon Athena AI trading Plattform Strategies |
| [ASGDLO/stra](https://github.com/ASGDLO/stra) | 1 | 6 | 0 | 0 | Custom trading strategies using the freqtrade framework |
| [14790897/freqtrade-strategy](https://github.com/14790897/freqtrade-strategy) | 1 | 7 | 1 | 0 |  |
| [zmg8m88fr9-coder/PaperTrade](https://github.com/zmg8m88fr9-coder/PaperTrade) | 0 | 7 | 0 | 0 | A professional-grade stock market emulator for testing trading strategies in a r |
| [x4rMa/maxengine](https://github.com/x4rMa/maxengine) | 0 | 11 | 0 | 0 | Massive Tools Collection for Trading |
| [webclinic017/tradingsystem-modular](https://github.com/webclinic017/tradingsystem-modular) | 0 | 10 | 0 | 0 | Modular backtesting framework for algorithmic trading using Backtrader. Features |
| [webclinic017/NTP_tradingPlatform](https://github.com/webclinic017/NTP_tradingPlatform) | 0 | 24 | 0 | 0 | Nautilus Trading Platform |
| [webclinic017/AT-vol.2-tradingview](https://github.com/webclinic017/AT-vol.2-tradingview) | 0 | 3 | 0 | 0 | Production-ready AI-powered algorithmic trading systems for US Stock markets. Co |
| [tommy-ca/backtest-rs](https://github.com/tommy-ca/backtest-rs) | 0 | 0 | 0 | 0 |  |
| [thino-dev/python-master-strategy-creator](https://github.com/thino-dev/python-master-strategy-creator) | 0 | 14 | 0 | 2 | Core engine for futures strategy creation, backtesting and optimisation. |
| [thino-dev/REHOBOAM](https://github.com/thino-dev/REHOBOAM) | 0 | 0 | 0 | 17 | A quantitative trading tool utilizing correlation strategies. |
| [terrencstaciralphlindgr/python_AI_assisted_trading_bot](https://github.com/terrencstaciralphlindgr/python_AI_assisted_trading_bot) | 0 | 0 | 0 | 0 | used an keras deep learning library to make an AI assisted crypto market price p |
| [snowfungo/hypebot_rsiv3](https://github.com/snowfungo/hypebot_rsiv3) | 0 | 1 | 0 | 0 | bot trading hyperliquid |
| [shubhampachori12110095/strategy-ideas](https://github.com/shubhampachori12110095/strategy-ideas) | 0 | 0 | 2 | 0 | Introducing, implementing and statistically testing various quantitative trading |
| [rrgiyer/fpt-package](https://github.com/rrgiyer/fpt-package) | 0 | 16 | 0 | 0 | my trading bot 101 |
| [ramakrishnamekala129/TradingAssitant-V-4.9](https://github.com/ramakrishnamekala129/TradingAssitant-V-4.9) | 0 | 2 | 0 | 0 |  |
| [ramakrishnamekala129/BitMexBot](https://github.com/ramakrishnamekala129/BitMexBot) | 0 | 1 | 0 | 0 | A simple Bitmex trading robot |
| [quantspub/crypto-agent-2](https://github.com/quantspub/crypto-agent-2) | 0 | 3 | 0 | 0 | Reinforcement learning approach to trading |
| [quantspub/Rhythm](https://github.com/quantspub/Rhythm) | 0 | 0 | 0 | 15 | Rhythm Ultra – A Price Action Strategies Constructor for MT5 |
| [pytrader101/crypto_robot_live_my_strategy_code](https://github.com/pytrader101/crypto_robot_live_my_strategy_code) | 0 | 2 | 0 | 0 | Implémentation Python de la stratégie Envelope de Crypto Robot |
| [poivronjaune/BroTraders](https://github.com/poivronjaune/BroTraders) | 0 | 2 | 0 | 0 | Simple IBKR implementation for automated trading |
| [piyush-jena/reinforcement-learning](https://github.com/piyush-jena/reinforcement-learning) | 0 | 0 | 0 | 0 | This repository contains implementations of popular Reinforcement Learning algor |
| [otreewen2020/freqtrade-stragies-nw](https://github.com/otreewen2020/freqtrade-stragies-nw) | 0 | 8 | 0 | 0 | freqtrade-stragies |
| [neelmusic11/Nautilus_Trader_V3](https://github.com/neelmusic11/Nautilus_Trader_V3) | 0 | 13 | 0 | 0 | NautilusTrader V3 — live trading NUI, SDK, and strategy infrastructure |
| [neelmusic11/Nautilus_Strategies](https://github.com/neelmusic11/Nautilus_Strategies) | 0 | 52 | 0 | 0 | Private strategy implementations for NautilusTrader. S1 VisionDonchian, S6 Adapt |
| [mfzhang/cryptobacktester](https://github.com/mfzhang/cryptobacktester) | 0 | 3 | 0 | 0 | python trading algos backtester |
| [mfzhang/20261012-dsh-stock-research](https://github.com/mfzhang/20261012-dsh-stock-research) | 0 | 1 | 0 | 0 | A 股/ETF/场外基金量化研究助手：AkShare 多源抓取 + Qlib Alpha158/LightGBM + 发布门槛，不达标拒绝发布 |
| [mfzhang/20260430-rl-training](https://github.com/mfzhang/20260430-rl-training) | 0 | 7 | 0 | 0 | Standalone project for training the Bitcoin RL agent using FinRL + ElegantRL. In |
| [mfzhang/20260320-mqe](https://github.com/mfzhang/20260320-mqe) | 0 | 2 | 0 | 0 | Multi-pair portfolio optimizer — 6-layer entry funnel, two-stage optimization (C |
| [mfzhang/20251202-Crypto-Orchestrator](https://github.com/mfzhang/20251202-Crypto-Orchestrator) | 0 | 1 | 0 | 0 | Professional cryptocurrency trading orchestrator with FastAPI backend, React fro |
| [mfzhang/20251011-btc-trading-system](https://github.com/mfzhang/20251011-btc-trading-system) | 0 | 2 | 0 | 0 | Advanced BTC Trading System with ML, Vector Memory (Qdrant), Reinforcement Learn |
| [mfzhang/20250731-GOOD-advanced-crypto-trading-bot](https://github.com/mfzhang/20250731-GOOD-advanced-crypto-trading-bot) | 0 | 12 | 0 | 0 | 🚀 Advanced Crypto Trading Bot - 16戦略対応のマルチエクスチェンジ自動取引システム  < /dev/null /  Multi- |
| [mfzhang/20250717-GOOD-crypto_portfolio_optimizer](https://github.com/mfzhang/20250717-GOOD-crypto_portfolio_optimizer) | 0 | 3 | 0 | 0 |  |
| [mfzhang/20250704-GOOD-crypto-trading-bot](https://github.com/mfzhang/20250704-GOOD-crypto-trading-bot) | 0 | 10 | 1 | 0 | Institutional-grade cryptocurrency trading bot with advanced strategies, ML, and |
| [mfzhang/20250619-scalp-crypto-trading-bot](https://github.com/mfzhang/20250619-scalp-crypto-trading-bot) | 0 | 4 | 0 | 0 |  |
| [mfzhang/20250618-crypto-dual-bot](https://github.com/mfzhang/20250618-crypto-dual-bot) | 0 | 2 | 0 | 0 | dual bot for crypto  |
| [mfzhang/20250618-2-Crypto-bot](https://github.com/mfzhang/20250618-2-Crypto-bot) | 0 | 6 | 0 | 0 | Je conçois régulièrement divers bots (scripts, automatisations, optimisations),  |
| [mfzhang/20250609_crypto-ai-trader](https://github.com/mfzhang/20250609_crypto-ai-trader) | 0 | 7 | 0 | 0 |  |
| [mancas21/BACKTEST](https://github.com/mancas21/BACKTEST) | 0 | 0 | 5 | 0 | BACKTEST STRATEGIES |
| [lthomiso/bot-freqtrade-equeum](https://github.com/lthomiso/bot-freqtrade-equeum) | 0 | 4 | 0 | 0 | freqtrade bot template with equeum forecast integration |
| [jojo232386/a-share-quant](https://github.com/jojo232386/a-share-quant) | 0 | 1 | 0 | 0 | Auditable A-share quantitative research and backtesting system with reproducible |
| [jnetzhou/EA](https://github.com/jnetzhou/EA) | 0 | 0 | 0 | 110 | mt4 ea strategy |
| [jmrichardson/tipjar_old](https://github.com/jmrichardson/tipjar_old) | 0 | 1 | 0 | 0 | Trading Framework |
| [jifengthu/Easy-ORB-0DTE-Strategy](https://github.com/jifengthu/Easy-ORB-0DTE-Strategy) | 0 | 2 | 0 | 0 | High-frequency options execution strategy system with confidence-gated ML overla |
| [hxp-plus/freqtrade-strategy](https://github.com/hxp-plus/freqtrade-strategy) | 0 | 3 | 0 | 0 |  |
| [hostlogic1/GeneticAI](https://github.com/hostlogic1/GeneticAI) | 0 | 0 | 0 | 0 | Genetic algorithm that evolves combinations of 24 technical indicators to discov |
| [handiko/Markov-Chain-In-Financial-Market-Risk](https://github.com/handiko/Markov-Chain-In-Financial-Market-Risk) | 0 | 0 | 0 | 1 | Demonstration of assessing market volatility risk using Markov Chain |
| [gyc567/CryptoAggHarmonic](https://github.com/gyc567/CryptoAggHarmonic) | 0 | 14 | 0 | 0 |  |
| [gorilik324/trading_bot-w4](https://github.com/gorilik324/trading_bot-w4) | 0 | 4 | 0 | 0 |  |
| [freqtrade-cn/freq-docker-ubuntu24](https://github.com/freqtrade-cn/freq-docker-ubuntu24) | 0 | 9 | 0 | 0 | freq-docker-ubuntu24 |
| [freqtrade-cn/Freqtrade-Strategy-Analyser](https://github.com/freqtrade-cn/Freqtrade-Strategy-Analyser) | 0 | 1 | 0 | 0 | Strategy Analyser for freqtrade. recursively searches a folder for strategies an |
| [forex24/strategy_research](https://github.com/forex24/strategy_research) | 0 | 5 | 0 | 0 |  |
| [fczj/backtrader_quant](https://github.com/fczj/backtrader_quant) | 0 | 0 | 0 | 0 |  |
| [cyberjunky/trading-hub](https://github.com/cyberjunky/trading-hub) | 0 | 41 | 0 | 0 | Private (strategierelevant) |
| [cyberjunky/freqtrade_strategy](https://github.com/cyberjunky/freqtrade_strategy) | 0 | 4 | 0 | 0 | freqtrade strategy |
| [cyberjunky/Bot-Trading](https://github.com/cyberjunky/Bot-Trading) | 0 | 9 | 0 | 0 | 🤖 BOT Trading - Strategy with Backtrader |
| [comhuhuan/backtester](https://github.com/comhuhuan/backtester) | 0 | 4 | 0 | 0 | backtester code |
| [cloudQuant/predict_price](https://github.com/cloudQuant/predict_price) | 0 | 1 | 0 | 0 | predict asset price using timeseries, machine learning, deep leanning and so on  |
| [ccc030233/howtrader](https://github.com/ccc030233/howtrader) | 0 | 32 | 0 | 0 | Howtrader: A crypto quant framework for developing, backtesting, and executing y |
| [ccc030233/QuantiPy](https://github.com/ccc030233/QuantiPy) | 0 | 6 | 0 | 0 | A crypto and securities trading bot with various strategies using Blankly as the |
| [ccc030233/Algo_Trading_Project](https://github.com/ccc030233/Algo_Trading_Project) | 0 | 5 | 0 | 0 | Alogorithmic Trading Strategies |
| [baxr6/BTCGate](https://github.com/baxr6/BTCGate) | 0 | 30 | 0 | 0 | Per-coin regime engine for Freqtrade (turbulence from volume + funding, KAMA/EMA |
| [atanasvasilevjourney/trading-strategy](https://github.com/atanasvasilevjourney/trading-strategy) | 0 | 0 | 0 | 4 | mt5 |
| [astrafeng/CryptoQuantX](https://github.com/astrafeng/CryptoQuantX) | 0 | 0 | 0 | 0 |  |
| [amircp/StratRider](https://github.com/amircp/StratRider) | 0 | 4 | 0 | 0 | StratRider is a powerful, extensible backtesting framework designed to help quan |
| [alamgirhossein041/trading-bot-2](https://github.com/alamgirhossein041/trading-bot-2) | 0 | 2 | 0 | 0 | Automated trading strategies across financial exchanges, written in Python |
| [aksras6/Quantlab](https://github.com/aksras6/Quantlab) | 0 | 6 | 0 | 0 |  |
| [Tienthanh12/TA_strategy](https://github.com/Tienthanh12/TA_strategy) | 0 | 5 | 0 | 0 |  |
| [Onelittledragon/quant-options-trading](https://github.com/Onelittledragon/quant-options-trading) | 0 | 2 | 0 | 0 | Quant Options Trading System - Wheel Strategy + Momentum Breakout with TastyTrad |
| [Onelittledragon/futur3-engine](https://github.com/Onelittledragon/futur3-engine) | 0 | 3 | 0 | 0 | Futures market trading engine |
| [Onelittledragon/Darwin-Options](https://github.com/Onelittledragon/Darwin-Options) | 0 | 10 | 0 | 0 | Options Trading Platform |
| [Nuelchi/backtest-py](https://github.com/Nuelchi/backtest-py) | 0 | 3 | 0 | 0 |  |
| [LightRemedy/oanda_strategy_library](https://github.com/LightRemedy/oanda_strategy_library) | 0 | 8 | 0 | 0 |  |
| [JRsunny/my_strategys](https://github.com/JRsunny/my_strategys) | 0 | 19 | 0 | 0 | 记录重要策略版本 |
| [ASGDLO/freqtrade_stuff_strategies](https://github.com/ASGDLO/freqtrade_stuff_strategies) | 0 | 6 | 0 | 0 | Feel free to push your strategy to Git :grinning:  |
| [ASGDLO/freqtrade_Ethan](https://github.com/ASGDLO/freqtrade_Ethan) | 0 | 0 | 0 | 0 |  |

### 因子仓库（含因子代码或明确做因子，按 star）

| 仓库 | star | 因子文件示例 | 一句话 |
| --- | ---: | --- | --- |
| [cloudQuant/backtrader](https://github.com/cloudQuant/backtrader) | 219 | factor_replay.py, __init__.py | Optimized Python fork of Backtrader for strategy backtesting and live trading, w |
| [stefanoviana/deepalpha](https://github.com/stefanoviana/deepalpha) | 59 | - | AI crypto trading bot with deep neural network (84.9% accuracy, 25 coins). BiLST |
| [cloudQuant/alphalens](https://github.com/cloudQuant/alphalens) | 30 | alphalens.iml, __init__.py | Performance analysis of predictive (alpha) factors |
| [syuraj/stocks-prediction-engine](https://github.com/syuraj/stocks-prediction-engine) | 12 | - | Plots stock prediction using fb-prophet with data from alphavantage |
| [darkvolg/Trading](https://github.com/darkvolg/Trading) | 12 | page.tsx, understanding-win-rate-and-profit-factor.webp | Open-source crypto trading strategy for Freqtrade. Multi-indicator confluence +  |
| [cloudQuant/backtrader_web](https://github.com/cloudQuant/backtrader_web) | 11 | 022_QuantInsti_Factor_Investing_Strategy.md, factor_lib.py | AI for Investor: web-based full-cycle Backtrader strategy platform (Vue 3 + Fast |
| [cloudQuant/fincore](https://github.com/cloudQuant/fincore) | 9 | task-9-report.md, bench_factor_analysis.py | Quantitative performance & risk analytics: 150+ financial metrics, portfolio opt |
| [ssh352/lobster-tools](https://github.com/ssh352/lobster-tools) | 3 | - | [NOTE: Alpha Stage] Python package for working with LOBSTER data (the limit orde |
| [quantspub/quantitative_finance_academic_research](https://github.com/quantspub/quantitative_finance_academic_research) | 2 | CMakeLists.txt, README.md | Collection of academic research papers in the field of Quantitative Finance |
| [jiaoyigui/freqtrade-21days](https://github.com/jiaoyigui/freqtrade-21days) | 2 | alpha101.py, multi_factor.py |  |
| [cloudQuant/opendata](https://github.com/cloudQuant/opendata) | 2 | a_share_adjustment_factors_event_none_all-date-census.json, total_factor_productivity.py | A financial data middle platform Python library that periodically fetches market |
| [cloudQuant/cybacktrader](https://github.com/cloudQuant/cybacktrader) | 2 | - | using cython refactor the backtrader |
| [cloudQuant/bt_api_py](https://github.com/cloudQuant/bt_api_py) | 2 | factor_order_correlation.py, factor_position_attribution.py | A Python SDK for Multi-Exchange Integration with Standardized API |
| [cloudQuant/akshare_web](https://github.com/cloudQuant/akshare_web) | 2 | ff_factor.py | akshare manager |
| [cloudQuant/ai-for-investor](https://github.com/cloudQuant/ai-for-investor) | 2 | 022_QuantInsti_Factor_Investing_Strategy.md, factor_lib.py | ai tools for investor |
| [Onelittledragon/alpharadar](https://github.com/Onelittledragon/alpharadar) | 2 | factors.py | Zero-cost alpha discovery engine. Find asymmetric breakout companies (the next P |
| [webclinic017/DaxAlgo-Terminal](https://github.com/webclinic017/DaxAlgo-Terminal) | 1 | - | WPF trading terminal + tick-level backtesting research stack. 20+ strategies (HF |
| [maria-aboulaala/Pairs_trading](https://github.com/maria-aboulaala/Pairs_trading) | 1 | factor.cpython-310.pyc, factor.py | A full code of a pairs trading strategy in crypto  |
| [jojo232386/global-quant](https://github.com/jojo232386/global-quant) | 1 | factor-graveyard.md | Evidence-gated crypto strategy validation with PIT data, reproducible research,  |
| [cloudQuant/pyfolio_cpp](https://github.com/cloudQuant/pyfolio_cpp) | 1 | factor_exposure.h, factor_loadings.csv |  |
| [cloudQuant/fincore_cpp](https://github.com/cloudQuant/fincore_cpp) | 1 | factor_alignment_benchmark.cpp, factor_layout_comparison.cpp | the cpp version of fincore |
| [arnjesix/stratcorealpha-mql5-portfolio](https://github.com/arnjesix/stratcorealpha-mql5-portfolio) | 1 | - | Know before you risk. Public MT4/MT5 tools and real tester evidence for bounded  |
| [youngboiiii/XAUUSD_TradingBot](https://github.com/youngboiiii/XAUUSD_TradingBot) | 0 | _factor_analysis.cpython-38.pyc, _factor_analysis.py | Trading Bot for Gold/US Dollar |
| [xsa-dev/AlphaPipeline](https://github.com/xsa-dev/AlphaPipeline) | 0 | - | Risk-first AI trading R&D→production pipeline for WEEX: RL/ensemble strategies,  |
| [webclinic017/pyfinagent](https://github.com/webclinic017/pyfinagent) | 0 | factor_correlation.py, factor_loadings.py | lean quantconnect |
| [webclinic017/alphago_live](https://github.com/webclinic017/alphago_live) | 0 | README.md | AlphaQuark fork of OpenAlgo — multi-broker hosting infrastructure. Powers Alpha  |
| [webclinic017/Alphadesk](https://github.com/webclinic017/Alphadesk) | 0 | - | Introducing AlphaDesk, an AI hedge fund simulation platform that trades autonomo |
| [thino-dev/REHOBOAM](https://github.com/thino-dev/REHOBOAM) | 0 | _factor_analysis.cpython-313.pyc, _factor_analysis.py | A quantitative trading tool utilizing correlation strategies. |
| [piyush-jena/reinforcement-learning](https://github.com/piyush-jena/reinforcement-learning) | 0 | - | This repository contains implementations of popular Reinforcement Learning algor |
| [neelmusic11/Nautilus_Trader_V3](https://github.com/neelmusic11/Nautilus_Trader_V3) | 0 | profit_factor.rs, profit_factor.rs | NautilusTrader V3 — live trading NUI, SDK, and strategy infrastructure |
| [morewhyhan/quant-research-journal](https://github.com/morewhyhan/quant-research-journal) | 0 | FACTOR_EFFECTS.json |  |
| [morewhyhan/quant-research](https://github.com/morewhyhan/quant-research) | 0 | README.md, TEMPLATE.md |  |
| [mfzhang/20261012-dsh-stock-research](https://github.com/mfzhang/20261012-dsh-stock-research) | 0 | factor_zoo.py | A 股/ETF/场外基金量化研究助手：AkShare 多源抓取 + Qlib Alpha158/LightGBM + 发布门槛，不达标拒绝发布 |
| [mfzhang/20261009-smart-minute-open-economic-quant-crypto-factors](https://github.com/mfzhang/20261009-smart-minute-open-economic-quant-crypto-factors) | 0 | factor_library.py, smart_money_factor.py | Transferring a sell-side A-share microstructure factor series to 105 crypto asse |
| [mfzhang/20260915-uptrend](https://github.com/mfzhang/20260915-uptrend) | 0 | - | Quantitative Stock Screener, Multi-Factor Market Outperformance Engine & Daily P |
| [mfzhang/20260520-GOOD-market-analyzer](https://github.com/mfzhang/20260520-GOOD-market-analyzer) | 0 | - | A high-conviction swing trading suite using LSTM+Attention. Features risk-adjust |
| [mfzhang/20260416-GOOD-Trading-Brain](https://github.com/mfzhang/20260416-GOOD-Trading-Brain) | 0 | - | High-Frequency Alpha Generation via Multi-Timescale Transformer Architectures; A |
| [mfzhang/20260408-Azalyst-Alpha-Research-Engine](https://github.com/mfzhang/20260408-Azalyst-Alpha-Research-Engine) | 0 | azalyst_factors_v2.py | Institutional-style crypto quant research engine — 56 cross-sectional features,  |
| [mfzhang/20260303-Value-Quality-Momentum-Strategy](https://github.com/mfzhang/20260303-Value-Quality-Momentum-Strategy) | 0 | - | Quantitative Equity Investment Strategy Project Designed and presented a rules-b |
| [mfzhang/20260225-NeuralAlpha](https://github.com/mfzhang/20260225-NeuralAlpha) | 0 | - | > An AI system that combines causal graph learning and Transformer neural networ |
| [mfzhang/20251202-Crypto-Orchestrator](https://github.com/mfzhang/20251202-Crypto-Orchestrator) | 0 | two_factor.py, two_factor_service.py | Professional cryptocurrency trading orchestrator with FastAPI backend, React fro |
| [mfzhang/20250709-GOOD-Autonomous-Portfolio-Management-and-Trading-Infrastructure](https://github.com/mfzhang/20250709-GOOD-Autonomous-Portfolio-Management-and-Trading-Infrastructure) | 0 | factor_model.py, factor_model_example.py |  |
| [maria-aboulaala/pairs_trading_forex](https://github.com/maria-aboulaala/pairs_trading_forex) | 0 | factor.cpython-311.pyc, factor.py |  |
| [maria-aboulaala/pair-trading-in-cryptocurrency](https://github.com/maria-aboulaala/pair-trading-in-cryptocurrency) | 0 | factor.cpython-310.pyc, factor.py |  |
| [mancas21/BACKTEST](https://github.com/mancas21/BACKTEST) | 0 | xs_factor_b_engine.py, xs_factor_c_engine.py | BACKTEST STRATEGIES |
| [jsyzc2019/factor](https://github.com/jsyzc2019/factor) | 0 | factor.py | A quantitive factor computing, backtesting and enhancing framework based on quoo |
| [jsyzc2019/Quant_Share](https://github.com/jsyzc2019/Quant_Share) | 0 | factor.json, factor.py |  |
| [joshavenue/alphatrend](https://github.com/joshavenue/alphatrend) | 0 | - |  |
| [ico1036/quant-package](https://github.com/ico1036/quant-package) | 0 | factor.py, README.md |  |
| [ico1036/intraday_trading](https://github.com/ico1036/intraday_trading) | 0 | xs_factor_zoo.md, xs_factor_absret20d_fwd_c05.md |  |
| [ico1036/JW_alpha_lab](https://github.com/ico1036/JW_alpha_lab) | 0 | - |  |
| [hirad121/ox-alpha-chat](https://github.com/hirad121/ox-alpha-chat) | 0 | - |  |
| [ericchegncn/CK_Quant](https://github.com/ericchegncn/CK_Quant) | 0 | freqai_weight-factor.jpg | CK Quant - privacy-first Freqtrade distribution with a 7-language WebUI, authent |
| [aizwellenstan/ib-auto-trading-pub](https://github.com/aizwellenstan/ib-auto-trading-pub) | 0 | factor_bins_returns_output.json |  |
| [adanx-ong/Finding-Alpha-3D-Regime-](https://github.com/adanx-ong/Finding-Alpha-3D-Regime-) | 0 | - |  |
| [1kx-ai/1kx-alpha](https://github.com/1kx-ai/1kx-alpha) | 0 | - | Indicator and Alpha Research |

读法：**这个圈子里因子远比策略稀缺**。策略集中在一批 freqtrade 合集仓（davidzr、keithorange、hrodrig、jiaoyigui 等）；因子基本是传统股票多因子（alpha101 / WorldQuant 模板 / alphalens 工具），与 5 分钟加密单仓策略不同路。

## 四、人（按层，按 followers 排序前 80；括号内为该人的量化仓库数）

### 第 1 层：248 人

| 账号 | 名字 | 公司/简介 | followers | 量化仓库 | 代表作 |
| --- | --- | --- | ---: | ---: | --- |
| [monkeyWie](https://github.com/monkeyWie) | Levi | Full-stack developer, author of gopeed and proxyee-down | 1933 | 1 | certbot-dns-aliyun ★4 |
| [wangdahoo](https://github.com/wangdahoo) | 王大虎 | 念念不忘，必有回响。 | 383 | 0 | - |
| [Cat7373](https://github.com/Cat7373) | Cat73 | 二到久时天然呆，呆到深处自然萌 | 354 | 0 | - |
| [14790897](https://github.com/14790897) | liuweiqing | 言或自生天趣，事当曲尽人情 | 270 | 6 | tg-voice-ai ★242 |
| [Mozartted](https://github.com/Mozartted) | Moz | 🤷‍♂️ 🤔 💡 👨‍💻 🚀 💯 | 186 | 1 | cryptoDeck ★0 |
| [KravitzMC](https://github.com/KravitzMC) | Ro Riffy |  | 164 | 3 | MT5-stealth-mode ★12 |
| [ASGDLO](https://github.com/ASGDLO) | ASGDLO | AG web3.0 
quantitative software engineer | 148 | 5 | Quantitative-Binance-Futures ★7 |
| [litanlitudan](https://github.com/litanlitudan) | Tan Li | That Workshop I crash drones | 134 | 0 | - |
| [hxp-plus](https://github.com/hxp-plus) | Xiping Hu |  | 75 | 3 | qqbot ★1 |
| [gemire](https://github.com/gemire) | gemire | Zhejiang University | 67 | 0 | - |
| [santatic](https://github.com/santatic) | Santatic |  | 64 | 1 | bitter ★5 |
| [Cristy94](https://github.com/Cristy94) | Buleandra Cristian | @UXWizz Passionate web developer :) | 60 | 1 | livecoding-chat-bot ★10 |
| [leontius](https://github.com/leontius) | Leon Zhang |  | 55 | 0 | - |
| [jmrichardson](https://github.com/jmrichardson) |  |  | 54 | 3 | tuneta ★463 |
| [wlchn](https://github.com/wlchn) | Lei Wang |  | 53 | 3 | WechatBot ★0 |
| [vlameiras](https://github.com/vlameiras) | Vasco Lameiras | Springer Nature | 52 | 4 | poe-trade-parser ★10 |
| [zshnb](https://github.com/zshnb) | zshnb | full-stack engineer, love in solving problems, develop  | 49 | 0 | - |
| [ayoubachak](https://github.com/ayoubachak) | Ayoub Achak | SWE @ Synopsys Cannot know more if you didn't share kno | 44 | 4 | trading-ui ★1 |
| [SPLT12](https://github.com/SPLT12) |  |  | 43 | 0 | - |
| [keithorange](https://github.com/keithorange) |  | Use Audio_Video_Flipper to train Imagination!!! | 40 | 11 | PatternPy ★482 |
| [jsmanzi](https://github.com/jsmanzi) | J S Manzi |  | 31 | 1 | Nelly_AI_Trader ★0 |
| [batouy](https://github.com/batouy) |  |  | 28 | 0 | - |
| [ShervinR](https://github.com/ShervinR) | Shervin | Business Development Director.
Pythonic.
Chain Fan. | 28 | 0 | - |
| [saonam](https://github.com/saonam) | Trịnh Quốc Tuấn |  | 27 | 1 | bot_trading ★0 |
| [awcodify](https://github.com/awcodify) | Awcodify | Awcodify Load balancing between infra and coding | 25 | 0 | - |
| [mrrtmob](https://github.com/mrrtmob) | Tmob | Blizzer Working with Attention. It's all we need. | 25 | 1 | telegram-bot-web-app ★0 |
| [fuckgm](https://github.com/fuckgm) |  |  | 24 | 0 | - |
| [signalprime](https://github.com/signalprime) |  |  | 23 | 0 | - |
| [ThScEo](https://github.com/ThScEo) |  |  | 22 | 2 | AutoForge ★28 |
| [jiaoyigui](https://github.com/jiaoyigui) | Zero |  | 22 | 1 | freqtrade-21days ★2 |
| [ygowill](https://github.com/ygowill) | Kai Qin | one of the UESTC students | 21 | 1 | ChatgptVoiceUnlock ★5 |
| [altmanPowell](https://github.com/altmanPowell) |  |  | 21 | 0 | - |
| [RickCao-2017](https://github.com/RickCao-2017) | Rick_Cao |  | 21 | 0 | - |
| [louis-cai](https://github.com/louis-cai) | louis cai |  | 20 | 1 | daily-indie-radar ★39 |
| [fengyelingdu](https://github.com/fengyelingdu) |  |  | 19 | 2 | binance-public-data ★0 |
| [Bleoo](https://github.com/Bleoo) | Yang Liu | Developer | 18 | 0 | - |
| [MerouaneBen](https://github.com/MerouaneBen) | Merouane | Consultant Senior Back-end developer and data Engineer, | 18 | 0 | - |
| [khlin216](https://github.com/khlin216) | khlincode |  | 18 | 2 | quorum ★0 |
| [cedricmillet](https://github.com/cedricmillet) | Cédric MILLET | Gitlab is better. | 17 | 1 | InstaBot ★1 |
| [dhanzy](https://github.com/dhanzy) | Daniel Olayinka |  | 17 | 0 | - |
| [Clavier-Zhang](https://github.com/Clavier-Zhang) | Nakiri Clavier |  | 16 | 0 | - |
| [lcpdn](https://github.com/lcpdn) | lcpdn | Bad decisions make good stories | 14 | 1 | saip_twitter ★2 |
| [sunshine-sutingjun](https://github.com/sunshine-sutingjun) | Tingjun Su | Xiamen University I am a grade 2023 undergradute from X | 14 | 0 | - |
| [bullhe4d](https://github.com/bullhe4d) |  |  | 14 | 3 | alpha-spread ★0 |
| [denisdemaisbr](https://github.com/denisdemaisbr) | DENIS DOS SANTOS SILVA |  | 14 | 0 | - |
| [HelloWorldWinning](https://github.com/HelloWorldWinning) |  |  | 14 | 0 | - |
| [qianmao](https://github.com/qianmao) | Chan |  | 14 | 1 | moss-the-trader ★0 |
| [hugoguerrap](https://github.com/hugoguerrap) |  |  | 13 | 2 | crypto-claude-desk ★124 |
| [ai-chen2050](https://github.com/ai-chen2050) | Blake | Think globally, act locally. | 13 | 0 | - |
| [mkaladi](https://github.com/mkaladi) |  |  | 13 | 1 | captnHook ★0 |
| [HardikKSavaliya](https://github.com/HardikKSavaliya) | Hardik Savaliya |  | 13 | 1 | ConnectCryptoWallet ★0 |
| [helllynx](https://github.com/helllynx) | John Doe |  | 13 | 3 | android-surveillance-bot ★0 |
| [andyphilbertjr](https://github.com/andyphilbertjr) | Andy Philbert Jr. | Hakuna Matata Technologies LLC A Software Engineer, Adv | 12 | 0 | - |
| [thelminson](https://github.com/thelminson) | Yimmy Eman |  | 12 | 0 | - |
| [Gor32](https://github.com/Gor32) | Gor |  | 11 | 0 | - |
| [cpaqyx](https://github.com/cpaqyx) |  |  | 11 | 0 | - |
| [jonlemofficial](https://github.com/jonlemofficial) | Jonathan Lemos | React/Next.js Developer, Some of Wordpress, SEO, and al | 10 | 3 | SDL_trading ★1 |
| [mystervee](https://github.com/mystervee) | Misty River | Eclectic dev + creator blurring the lines between tech, | 10 | 2 | Crypto-Wallet-Explorer ★1 |
| [viyt](https://github.com/viyt) | Andres |  | 10 | 0 | - |
| [minernote](https://github.com/minernote) | Minernote | Be patience | 10 | 1 | AgentChat ★0 |
| [nodalytics](https://github.com/nodalytics) | Nodalytics  | Proprietary quantitative trading firm. Systematic risk  | 9 | 3 | metatrader-terminal ★14 |
| [Wenlong-Guo](https://github.com/Wenlong-Guo) | 文龙 | 豆神教育 Just code it | 9 | 1 | marketstore-fetcher ★1 |
| [msavdert](https://github.com/msavdert) | Msg | Database Platform Engineer | 9 | 0 | - |
| [HeterogeneousChao](https://github.com/HeterogeneousChao) | ZHAOCHAO | ECNU | 9 | 0 | - |
| [fan-wb](https://github.com/fan-wb) | Fanwb |  | 9 | 0 | - |
| [quantspub](https://github.com/quantspub) | Quants Pub |  | 8 | 5 | quantitative_finance_academic_research ★2 |
| [pete21](https://github.com/pete21) | Piotr |  | 8 | 1 | trading_app ★0 |
| [Proguser](https://github.com/Proguser) |  |  | 8 | 1 | hummingbotAI ★0 |
| [Asuta](https://github.com/Asuta) |  |  | 8 | 1 | TradeViewWeb ★0 |
| [cahithan](https://github.com/cahithan) | Cahit |  | 8 | 0 | - |
| [unlimitedsaber](https://github.com/unlimitedsaber) | HideonBush | Tsinghua University | 8 | 0 | - |
| [obeya](https://github.com/obeya) | obeya |  | 8 | 0 | - |
| [xiaoxixixingxing](https://github.com/xiaoxixixingxing) | Roy.Chen | xFusion From xFusion Open lab | 8 | 0 | - |
| [sonic-chain](https://github.com/sonic-chain) |  |  | 7 | 0 | - |
| [tealove](https://github.com/tealove) | Wei |  | 7 | 0 | - |
| [SiyaLab](https://github.com/SiyaLab) | Siyabonga Mndawe | Technical Business Analyst & Full-Stack Developer. Alwa | 7 | 1 | media-bot ★0 |
| [Web3ViraLabs](https://github.com/Web3ViraLabs) | ViraLabs | Web3 Tech Services | 7 | 4 | Binance-Legend-hedge-backtest ★0 |
| [0xZero0](https://github.com/0xZero0) |  |  | 7 | 0 | - |
| [sanalchandran](https://github.com/sanalchandran) | Sanal Chandran |  | 7 | 0 | - |
| [Currycomb](https://github.com/Currycomb) |  |  | 6 | 0 | - |

### 第 2 层：283 人

| 账号 | 名字 | 公司/简介 | followers | 量化仓库 | 代表作 |
| --- | --- | --- | ---: | ---: | --- |
| [tommy-ca](https://github.com/tommy-ca) |  |  | 169 | 4 | chronforge ★1 |
| [walkacross](https://github.com/walkacross) |  | machine learning engineer; financial quantitative strat | 130 | 1 | trader-1 ★1 |
| [pkbhowmick](https://github.com/pkbhowmick) | Pulak Kanti Bhowmick | @agoda-com Infra @agoda-com Ex: @optimizely, @appscode, | 130 | 0 | - |
| [jasongoodwin](https://github.com/jasongoodwin) | Jason Goodwin |  | 129 | 4 | openshell-trading ★1 |
| [just-nilux](https://github.com/just-nilux) | nilux |  | 101 | 22 | awesome-tradingview ★468 |
| [Tapanhaz](https://github.com/Tapanhaz) |  |  | 74 | 7 | FlatTrade-OptionChainStreamer ★6 |
| [vikingdude81](https://github.com/vikingdude81) | Alex Bone | Oracle Engine Labs Hello! I am interested in research-d | 74 | 6 | qrng-analysis-toolkit ★1 |
| [fearless-spider](https://github.com/fearless-spider) | Przemysław Pająk | @fearlessspider  I'm Przemek. A web and mobile develope | 63 | 5 | IKH-Quant-Connect ★10 |
| [aizwellenstan](https://github.com/aizwellenstan) | 私はただただ進むだけ | 生きるためのスキルを身につけなさい 知識は力となり。
information = value.
情報をくだ | 61 | 13 | OptionStrategies ★2 |
| [chandrab](https://github.com/chandrab) |  |  | 59 | 0 | - |
| [windhooked](https://github.com/windhooked) | H | @lunarforge practitioner of software arts; having fun;  | 59 | 0 | - |
| [zhangyuz](https://github.com/zhangyuz) | YUZHENG ZHANG | Android Developer for Applicaion and Framework. | 53 | 6 | quantz_ground ★1 |
| [cloudQuant](https://github.com/cloudQuant) |  |  | 47 | 50 | backtrader ★219 |
| [joe-nano](https://github.com/joe-nano) | Joe | DaveMemo Group Passionate about work that can change hu | 47 | 0 | - |
| [Neo00007](https://github.com/Neo00007) | Salman Selim | A rookie, here to learn! | 47 | 0 | - |
| [r4ds3c](https://github.com/r4ds3c) | 0xr4ds3c |  | 44 | 0 | - |
| [aa-sikkkk](https://github.com/aa-sikkkk) | A | Maktub. | 40 | 1 | AI-Generate-Images ★1 |
| [doom-9](https://github.com/doom-9) |  |  | 32 | 0 | - |
| [iflow-mcp](https://github.com/iflow-mcp) |  |  | 30 | 2 | spfunctions-simplefunctions-cli ★0 |
| [x4rMa](https://github.com/x4rMa) | Mukti Widodo |  | 29 | 20 | auto-trader ★1 |
| [michaelwills](https://github.com/michaelwills) | Michael Wills |  | 29 | 0 | - |
| [MiguelBits](https://github.com/MiguelBits) | MiguelBits | mcruzvas@gmail.com Life is Short,
go Long to hedge | 28 | 0 | - |
| [OrlandoVazquez](https://github.com/OrlandoVazquez) | Orlando Nahuel Vázquez |  | 28 | 0 | - |
| [jingmouren](https://github.com/jingmouren) |  |  | 27 | 0 | - |
| [genzo1977](https://github.com/genzo1977) | Genzo |  | 26 | 0 | - |
| [beemo88](https://github.com/beemo88) | Vayto |  | 25 | 2 | OrderFlowTradingAlgoSierraChart ★6 |
| [nicebro123](https://github.com/nicebro123) | TOMMY | East China Normal University | 25 | 1 | test ★0 |
| [luke358](https://github.com/luke358) | Luke Zhu | Abaaba However.... | 25 | 0 | - |
| [baxr6](https://github.com/baxr6) |  |  | 23 | 5 | FreqForge ★4 |
| [xellDart](https://github.com/xellDart) | Miguel Angel | @dist-bit  IA Research | 23 | 1 | kyber.dart ★1 |
| [Sanjdcool](https://github.com/Sanjdcool) | Sanjay Gupta |  | 22 | 0 | - |
| [JianboTang](https://github.com/JianboTang) | Jianbo Tang |  | 22 | 0 | - |
| [shenzhuangzhi1](https://github.com/shenzhuangzhi1) | Neo |  | 19 | 3 | Bars-Collector ★0 |
| [bep20](https://github.com/bep20) | Create Token | Crypto Token Generator | 18 | 7 | bep20-token-generator ★12 |
| [Khanhlinhdang](https://github.com/Khanhlinhdang) | Pham Cong Che | Freelancer/Solo coder I’m BigD, a solo developer behind | 18 | 3 | DNSE-Auto-Bot ★18 |
| [smtlab](https://github.com/smtlab) | Sumeet Badiger |  | 18 | 0 | - |
| [nooptr](https://github.com/nooptr) |  | Love beauty and dislikes latency | 16 | 1 | cfmm-routing ★0 |
| [poivronjaune](https://github.com/poivronjaune) | poivronjaune | @MapleFrogStudio IT Consultant for insurance industry.  | 16 | 7 | BroTraders ★0 |
| [ccc030233](https://github.com/ccc030233) | chengchunqian |  | 15 | 9 | trading-bot-free-exe ★1 |
| [kaziomarfaruk](https://github.com/kaziomarfaruk) | Kazi Omar Faruk |  | 15 | 0 | - |
| [chromeNexus](https://github.com/chromeNexus) | Will |  | 15 | 0 | - |
| [fwanghe](https://github.com/fwanghe) | Frank Wang |  | 14 | 0 | - |
| [hdkhosravian](https://github.com/hdkhosravian) | Sam (HD) Khosravian | Senior Software Engineer/Architect (Backend & ML) | 14 | 0 | - |
| [djatlantic](https://github.com/djatlantic) | djatlantic |  | 14 | 2 | neural-trading-bot ★0 |
| [shootinstar000](https://github.com/shootinstar000) | Shootinstar000  | I would like to know more 😶‍🌫️ | 13 | 2 | telegram-movie-bot ★0 |
| [shuhanchang12](https://github.com/shuhanchang12) | Shuhan |  | 13 | 0 | - |
| [Afonne-CID](https://github.com/Afonne-CID) | CID | ALX-africa Hi! My name is CID and I'm looking to build  | 13 | 0 | - |
| [DongChengdongHangZhou](https://github.com/DongChengdongHangZhou) | 董成栋 | HongKong Polytechnic University Reviewer of TPAMI; CVPR | 13 | 0 | - |
| [kevinfuture](https://github.com/kevinfuture) | kevinfuture | 58ganji | 12 | 0 | - |
| [ssadad112](https://github.com/ssadad112) | Jiawie Hu | wget https://raw.githubusercontent.com/dxzenith/eclipse | 12 | 4 | mypoly_bot ★0 |
| [McPrapor](https://github.com/McPrapor) |  |  | 12 | 0 | - |
| [morenod](https://github.com/morenod) | morenod | Red Hat, Inc. | 11 | 3 | punsBot ★21 |
| [free-ssr](https://github.com/free-ssr) |  |  | 11 | 0 | - |
| [dage0](https://github.com/dage0) | dage |  | 11 | 0 | - |
| [iceteapi](https://github.com/iceteapi) |  |  | 11 | 0 | - |
| [akwin1234](https://github.com/akwin1234) |  |  | 10 | 1 | damru ★383 |
| [haohao0103](https://github.com/haohao0103) | haohao0103 | Torrential desolation and yearning | 10 | 0 | - |
| [patryknextdoor](https://github.com/patryknextdoor) | pnextdoor |  | 10 | 1 | backtesting ★0 |
| [tungpd](https://github.com/tungpd) | Duy Tung Pham |  | 10 | 0 | - |
| [a009](https://github.com/a009) |  |  | 9 | 1 | charting_library_docs ★1 |
| [oralyalcin](https://github.com/oralyalcin) |  |  | 9 | 0 | - |
| [piyush-jena](https://github.com/piyush-jena) | Piyush Jena | AWS Software Development Engineer II at AWS. Working on | 9 | 2 | reinforcement-learning ★0 |
| [supercon99](https://github.com/supercon99) |  |  | 9 | 1 | python-finance ★0 |
| [mohsenjavidpanah](https://github.com/mohsenjavidpanah) |  |  | 9 | 0 | - |
| [thunderwin](https://github.com/thunderwin) |  |  | 9 | 0 | - |
| [thodinh](https://github.com/thodinh) | @TD | in@out.vn | 9 | 4 | mt5-backtest ★0 |
| [emergentsystemslab](https://github.com/emergentsystemslab) | ESL |  | 9 | 0 | - |
| [mrchaos](https://github.com/mrchaos) | Sungho Park |  | 8 | 2 | fxrobot ★0 |
| [fckup](https://github.com/fckup) | zkSLOTH | @aegntic SEND NODES. 

做個蕩婦

unlimited insight.
ze | 8 | 0 | - |
| [cyberfact](https://github.com/cyberfact) |  |  | 7 | 0 | - |
| [chunyisong](https://github.com/chunyisong) | imhappy |  | 7 | 0 | - |
| [jemmy655](https://github.com/jemmy655) | Julius Emmanuel | Jaysoftnet Technologies | 7 | 2 | gitbitex-service-group-CheetahExchange ★0 |
| [EnziinSystem](https://github.com/EnziinSystem) | Enziin System Inc. | Enziin System Inc. | 7 | 0 | - |
| [MoonJian](https://github.com/MoonJian) | MoonJian | Nanjing University, Nanjing, China | 7 | 1 | enjoy_quant_lifestyle ★0 |
| [hashpuppy](https://github.com/hashpuppy) | hashpuppy |  | 6 | 1 | binance-bot ★0 |
| [louisklinogo](https://github.com/louisklinogo) | Louis Klinogo |  | 6 | 1 | telegram-bot ★0 |
| [wangyifan](https://github.com/wangyifan) |  |  | 6 | 1 | news_bot ★0 |
| [FeverChen](https://github.com/FeverChen) | CCJ | Taiwan The software engineer for embedded and web devel | 6 | 0 | - |
| [jogster](https://github.com/jogster) |  |  | 6 | 0 | - |
| [kowhi](https://github.com/kowhi) |  |  | 5 | 1 | Freqai-Strategy ★23 |

### 第 3 层：353 人

| 账号 | 名字 | 公司/简介 | followers | 量化仓库 | 代表作 |
| --- | --- | --- | ---: | ---: | --- |
| [pAulseperformance](https://github.com/pAulseperformance) |  |  |  | 8 | awesome-pinescript ★2010 |
| [cyberjunky](https://github.com/cyberjunky) |  |  |  | 19 | 3commas-cyber-bots ★219 |
| [handiko](https://github.com/handiko) |  |  |  | 29 | Arduino-APRS ★120 |
| [imsatoshi](https://github.com/imsatoshi) |  |  |  | 5 | GeneTrader ★204 |
| [YuYuKunKun](https://github.com/YuYuKunKun) |  |  |  | 2 | chanlun.py ★170 |
| [stefanoviana](https://github.com/stefanoviana) |  |  |  | 3 | deepalpha ★59 |
| [darkvolg](https://github.com/darkvolg) |  |  |  | 3 | trendrider-strategy ★22 |
| [DigiTuccar](https://github.com/DigiTuccar) |  |  |  | 1 | HistoricalDataForTradeBacktest ★39 |
| [pi-2r](https://github.com/pi-2r) |  |  |  | 5 | Quant-Science ★15 |
| [syuraj](https://github.com/syuraj) |  |  |  | 8 | smart-money ★15 |
| [AhmedSakrr](https://github.com/AhmedSakrr) |  |  |  | 8 | 1XBetCrash-Prediction ★33 |
| [ivanproskuryakov](https://github.com/ivanproskuryakov) |  |  |  | 3 | ta-search ★30 |
| [AzureKn1ght](https://github.com/AzureKn1ght) |  |  |  | 13 | AMM-Volume-Bot ★8 |
| [mildronize](https://github.com/mildronize) |  |  |  | 4 | lumebot ★16 |
| [MapleFrogStudio](https://github.com/MapleFrogStudio) |  |  |  | 10 | hobbytrader ★4 |
| [amoghkini](https://github.com/amoghkini) |  |  |  | 2 | Algo-Trading-Framework ★9 |
| [amircp](https://github.com/amircp) |  |  |  | 9 | cTrader-Layer ★5 |
| [blackcat1402](https://github.com/blackcat1402) |  |  |  | 2 | pinescript_automated_strategies_and_studies ★5 |
| [hmate9](https://github.com/hmate9) |  |  |  | 3 | deadunlock ★8 |
| [hrodrig](https://github.com/hrodrig) |  |  |  | 2 | freqhub ★6 |
| [forex24](https://github.com/forex24) |  |  |  | 12 | tv_ib ★5 |
| [Henrikmatos](https://github.com/Henrikmatos) |  |  |  | 16 | crypto-screener ★7 |
| [amumuku](https://github.com/amumuku) |  |  |  | 5 | Meshchain-Ai-bot ★3 |
| [yuss777](https://github.com/yuss777) |  |  |  | 3 | FundingRateArbitrage ★3 |
| [amer2040](https://github.com/amer2040) |  |  |  | 2 | Jup-arbitrage-with-Core ★5 |
| [shubhampachori12110095](https://github.com/shubhampachori12110095) |  |  |  | 7 | BrainyCharts ★3 |
| [Onelittledragon](https://github.com/Onelittledragon) |  |  |  | 17 | Options-System ★3 |
| [giraygokirmak](https://github.com/giraygokirmak) |  |  |  | 2 | Additive-Regression-Stock-Price-Prediction ★3 |
| [tomjrtsmith](https://github.com/tomjrtsmith) |  |  |  | 7 | Strategies ★2 |
| [ramakrishnamekala129](https://github.com/ramakrishnamekala129) |  |  |  | 16 | tradingviewwebhooksbotByRK ★3 |
| [gorilik324](https://github.com/gorilik324) |  |  |  | 70 | TradingBot-2 ★2 |
| [atanasvasilevjourney](https://github.com/atanasvasilevjourney) |  |  |  | 9 | ClawdTraderAgent ★1 |
| [stophobia](https://github.com/stophobia) |  |  |  | 3 | quant-stock-simulator ★1 |
| [ssh352](https://github.com/ssh352) |  |  |  | 4 | lobster-tools ★3 |
| [youngboiiii](https://github.com/youngboiiii) |  |  |  | 4 | HOPEFX-AI-TRADING ★3 |
| [tedpark](https://github.com/tedpark) |  |  |  | 3 | agentic-quant-trading-python ★3 |
| [adanx-ong](https://github.com/adanx-ong) |  |  |  | 7 | bond-trading ★1 |
| [arnjesix](https://github.com/arnjesix) |  |  |  | 5 | stratcorealpha-mql5-portfolio ★1 |
| [akatasonov](https://github.com/akatasonov) |  |  |  | 1 | grin-node ★2 |
| [strong-roots-capital](https://github.com/strong-roots-capital) |  |  |  | 18 | bybit-api ★1 |
| [maria-aboulaala](https://github.com/maria-aboulaala) |  |  |  | 11 | Pairs_trading ★1 |
| [mybharathraj](https://github.com/mybharathraj) |  |  |  | 1 | FDS-PineScriptUltimate ★2 |
| [zongxiongchen](https://github.com/zongxiongchen) |  |  |  | 1 | litentry-bot ★1 |
| [banlvl3](https://github.com/banlvl3) |  |  |  | 5 | NinjaTrader_Projects ★1 |
| [thetpaingunicorn](https://github.com/thetpaingunicorn) |  |  |  | 3 | webull-trader ★1 |
| [ExaByt3s](https://github.com/ExaByt3s) |  |  |  | 3 | frostybot ★1 |
| [FenXiLa](https://github.com/FenXiLa) |  |  |  | 4 | coinicx ★1 |
| [ericchegncn](https://github.com/ericchegncn) |  |  |  | 2 | CK_Quant_Rust ★1 |
| [lovehedy24](https://github.com/lovehedy24) |  |  |  | 1 | TRADING ★1 |
| [wpressly](https://github.com/wpressly) |  |  |  | 3 | creepto ★1 |
| [abydongroup](https://github.com/abydongroup) |  |  |  | 1 | abydon-strategies ★1 |
| [BigPapaBear2217](https://github.com/BigPapaBear2217) |  |  |  | 1 | discord-bot ★1 |
| [traderlife8](https://github.com/traderlife8) |  |  |  | 3 | bilibili-tags ★1 |
| [rahulmr](https://github.com/rahulmr) |  |  |  | 10 | stock-tracker ★1 |
| [alexpunct](https://github.com/alexpunct) |  |  |  | 2 | kairos-docker ★1 |
| [pannet1](https://github.com/pannet1) |  |  |  | 2 | fti-holdings ★1 |
| [alamgirhossein041](https://github.com/alamgirhossein041) |  |  |  | 21 | trade4u ★1 |
| [saberblackstar](https://github.com/saberblackstar) |  |  |  | 1 | StakeCubeFaucetBot ★1 |
| [hostlogic1](https://github.com/hostlogic1) |  |  |  | 4 | Trader ★1 |
| [mr-september](https://github.com/mr-september) |  |  |  | 4 | triangular-fx-arbitrage ★1 |
| [jamsyd](https://github.com/jamsyd) |  |  |  | 3 | Gold-Prices ★1 |
| [NirvanaNimbusa](https://github.com/NirvanaNimbusa) |  |  |  | 1 | github-slideshow ★1 |
| [jojo232386](https://github.com/jojo232386) |  |  |  | 3 | global-quant ★1 |
| [T0RXD](https://github.com/T0RXD) |  |  |  | 1 | bitunix-kode-bot ★1 |
| [simrit1](https://github.com/simrit1) |  |  |  | 1 | AI-RF-Spectrum-Scanner ★1 |
| [ico1036](https://github.com/ico1036) |  |  |  | 7 | VibeCrypto ★1 |
| [OskarHulter](https://github.com/OskarHulter) |  |  |  | 2 | chart-lounge-price-populator ★1 |
| [signalcheckerhq](https://github.com/signalcheckerhq) |  |  |  | 5 | crypto-risk-data ★0 |
| [n29d6f6hwp-hue](https://github.com/n29d6f6hwp-hue) |  |  |  | 0 | - |
| [draligurtuna](https://github.com/draligurtuna) |  |  |  | 0 | - |
| [fn2ai](https://github.com/fn2ai) |  |  |  | 1 | pine-scripts ★0 |
| [eventtrader](https://github.com/eventtrader) |  |  |  | 0 | - |
| [Excalibure2005](https://github.com/Excalibure2005) |  |  |  | 0 | - |
| [Karanbalkantech](https://github.com/Karanbalkantech) |  |  |  | 4 | crypto-pattern-screening-guide ★0 |
| [hayaiti](https://github.com/hayaiti) |  |  |  | 0 | - |
| [ssinha-76](https://github.com/ssinha-76) |  |  |  | 0 | - |
| [gaurav3di](https://github.com/gaurav3di) |  |  |  | 2 | mytradebook ★0 |
| [Chartalgox](https://github.com/Chartalgox) |  |  |  | 0 | - |
| [bxue2139](https://github.com/bxue2139) |  |  |  | 1 | tradingview ★0 |
| [EvgeniyShlyakhtin](https://github.com/EvgeniyShlyakhtin) |  |  |  | 0 | - |

## 4.1 重点人物（名下核心量化仓库 star 合计前 30）

- [pAulseperformance](https://github.com/pAulseperformance)（第 3 层，star 合计 2076）
    - [pAulseperformance/awesome-pinescript](https://github.com/pAulseperformance/awesome-pinescript) ★2010 — A Comprehensive Collection of Everything Related to Tradingview Pine Script. 
    - [pAulseperformance/cryptopanic_scraper](https://github.com/pAulseperformance/cryptopanic_scraper) ★30 — cryptopanic news feed scraper
    - [pAulseperformance/Binance-StochasticRSI](https://github.com/pAulseperformance/Binance-StochasticRSI) ★21 — Binance StochasticRSI Indicator
    - [pAulseperformance/cryptopanic_API_Wrapper](https://github.com/pAulseperformance/cryptopanic_API_Wrapper) ★9 — CryptoPanic API Wrapper for Python 
- [just-nilux](https://github.com/just-nilux)（第 2 层，star 合计 671）
    - [just-nilux/awesome-tradingview](https://github.com/just-nilux/awesome-tradingview) ★468 — Curated list of noteworthy TradingView Strategies, Indicators and Alert Scripts for Tradin
    - [just-nilux/awesome-freqtrade](https://github.com/just-nilux/awesome-freqtrade) ★100 — A continuously updated collection of Freqtrade and FreqAI Resources, Code Snippets, Strate
    - [just-nilux/legendary_ta](https://github.com/just-nilux/legendary_ta) ★70 — Python Trading Indicators for Freqtrade. Mostly conversion of MT4 and TradingView indicato
    - [just-nilux/freqtrade_questdb](https://github.com/just-nilux/freqtrade_questdb) ★11 — Freqtrade consumer strategy to receive the dataframes of producers and store them in Quest
- [keithorange](https://github.com/keithorange)（第 1 层，star 合计 632）
    - [keithorange/PatternPy](https://github.com/keithorange/PatternPy) ★482 — 📈 PatternPy: A Python package revolutionizing trading analysis with high-speed pattern rec
    - [keithorange/HUGE_FreqTrade_Strategy_Collection](https://github.com/keithorange/HUGE_FreqTrade_Strategy_Collection) ★59 — A lot (HUGE AMOUNT) of freqtrade strategies pulled from github and other sources. 
    - [keithorange/CryptoSuperScreener](https://github.com/keithorange/CryptoSuperScreener) ★54 — 🚀 CRYPTO SUPER SCREENER 🚀 Forget TradingView. THIS is the BEST Screener for Crypto (ALL ex
    - [keithorange/FreqTradeCustomOrders](https://github.com/keithorange/FreqTradeCustomOrders) ★14 — Enhance your trading with advanced custom order placements, including specialized trailing
- [jmrichardson](https://github.com/jmrichardson)（第 1 层，star 合计 463）
    - [jmrichardson/tuneta](https://github.com/jmrichardson/tuneta) ★463 — Intelligently optimizes technical indicators and optionally selects the least intercorrela
    - [jmrichardson/tipjar_old](https://github.com/jmrichardson/tipjar_old) ★0 — Trading Framework
- [cloudQuant](https://github.com/cloudQuant)（第 2 层，star 合计 317）
    - [cloudQuant/backtrader](https://github.com/cloudQuant/backtrader) ★219 — Optimized Python fork of Backtrader for strategy backtesting and live trading, with vector
    - [cloudQuant/alphalens](https://github.com/cloudQuant/alphalens) ★30 — Performance analysis of predictive (alpha) factors
    - [cloudQuant/pymt5](https://github.com/cloudQuant/pymt5) ★17 — MT5 web API for python
    - [cloudQuant/backtrader_web](https://github.com/cloudQuant/backtrader_web) ★11 — AI for Investor: web-based full-cycle Backtrader strategy platform (Vue 3 + FastAPI) cover
- [cyberjunky](https://github.com/cyberjunky)（第 3 层，star 合计 281）
    - [cyberjunky/3commas-cyber-bots](https://github.com/cyberjunky/3commas-cyber-bots) ★219 — 3Commas bot helpers, AltRank, GalaxyScore, Watchlists, Auto-Compound, TrailingStopLoss, Ta
    - [cyberjunky/AI---LLMs-For-Automated-Trading](https://github.com/cyberjunky/AI---LLMs-For-Automated-Trading) ★17 — Algorithmic trading LLMs
    - [cyberjunky/freqtrade-cyber-bots](https://github.com/cyberjunky/freqtrade-cyber-bots) ★14 — Freqtrade bot helpers and strategies
    - [cyberjunky/home-assistant-bitaxe_monitor](https://github.com/cyberjunky/home-assistant-bitaxe_monitor) ★9 — The Bitaxe monitor integration allows you to expose data from Bitaxe solo miners to Home A
- [DutchCryptoDad](https://github.com/DutchCryptoDad)（第 2 层，star 合计 277）
    - [DutchCryptoDad/FreqtradeInstallAndConfig](https://github.com/DutchCryptoDad/FreqtradeInstallAndConfig) ★53 — Installation and configuration of a Freqtrade trading bot on Linux Mint
    - [DutchCryptoDad/SecureFreqtradeServer](https://github.com/DutchCryptoDad/SecureFreqtradeServer) ★47 — Tips to secure your Freqtrade bot server
    - [DutchCryptoDad/FreqtradeHyperoptGuide](https://github.com/DutchCryptoDad/FreqtradeHyperoptGuide) ★34 — Repository that belongs to my hyperparameter optimisation video on Youtube
    - [DutchCryptoDad/FreqtradeMultibot](https://github.com/DutchCryptoDad/FreqtradeMultibot) ★25 — Repository belonging to the Freqtrade multibot Youtube video
- [imsatoshi](https://github.com/imsatoshi)（第 3 层，star 合计 205）
    - [imsatoshi/GeneTrader](https://github.com/imsatoshi/GeneTrader) ★204 — Genetic Algorithm Optimization for Trading Strategies
    - [imsatoshi/my-binance-proxy](https://github.com/imsatoshi/my-binance-proxy) ★1 — 
    - [imsatoshi/genesis](https://github.com/imsatoshi/genesis) ★0 — A crypto trading bot that uses the volatility of the market to make profits.
- [YuYuKunKun](https://github.com/YuYuKunKun)（第 3 层，star 合计 179）
    - [YuYuKunKun/chanlun.py](https://github.com/YuYuKunKun/chanlun.py) ★170 — 实现缠中说禅《教你炒股票108课》(缠论) 笔 线段 中枢 的识别 以及TradingView 前端 Backtrader 回测
    - [YuYuKunKun/chanlun.c99](https://github.com/YuYuKunKun/chanlun.c99) ★9 — 缠论多层次技术分析库。Python参考实现 +   C99高性能移植，双版输出逐笔完全一致。Python C API原生扩展  ，多线程安全，K线多周期合成，变动即重建架构。
- [hugoguerrap](https://github.com/hugoguerrap)（第 1 层，star 合计 124）
    - [hugoguerrap/crypto-claude-desk](https://github.com/hugoguerrap/crypto-claude-desk) ★124 — Multi-agent cryptocurrency intelligence system built with Claude Code. 6 AI agents, 66 MCP
    - [hugoguerrap/gameLLM](https://github.com/hugoguerrap/gameLLM) ★0 — P2P Strategy Game via MCP - Play through your AI agent (Claude Code, Cursor, etc.)
- [14790897](https://github.com/14790897)（第 1 层，star 合计 95）
    - [14790897/my-strategies](https://github.com/14790897/my-strategies) ★76 — 
    - [14790897/ldo_coin](https://github.com/14790897/ldo_coin) ★18 — crypto for linuxdo
    - [14790897/freqtrade-strategy](https://github.com/14790897/freqtrade-strategy) ★1 — 
- [stefanoviana](https://github.com/stefanoviana)（第 3 层，star 合计 74）
    - [stefanoviana/deepalpha](https://github.com/stefanoviana/deepalpha) ★59 — AI crypto trading bot with deep neural network (84.9% accuracy, 25 coins). BiLSTM + Attent
    - [stefanoviana/crypto-pump-scanner](https://github.com/stefanoviana/crypto-pump-scanner) ★15 — Real-time crypto pump detector for Bybit. Monitors 500+ pairs every 3s, auto-trades volume
    - [stefanoviana/quantum-research-2026](https://github.com/stefanoviana/quantum-research-2026) ★0 — 
- [handiko](https://github.com/handiko)（第 3 层，star 合计 70）
    - [handiko/TradingStrategy-Public](https://github.com/handiko/TradingStrategy-Public) ★14 — My collections of several trading strategies i made for anyone to use
    - [handiko/Polymarket-Market-Finder](https://github.com/handiko/Polymarket-Market-Finder) ★10 — Deterministically find the binary outcome crypto market on Polymarket using real-time time
    - [handiko/Reverse-RSI-Forex-Strategy](https://github.com/handiko/Reverse-RSI-Forex-Strategy) ★10 — TradingView - Reverse RSI Forex Scalper
    - [handiko/Trading-Strategy-Development-Example](https://github.com/handiko/Trading-Strategy-Development-Example) ★6 — Example of trading strategy development on MQL5
- [DigiTuccar](https://github.com/DigiTuccar)（第 3 层，star 合计 39）
    - [DigiTuccar/HistoricalDataForTradeBacktest](https://github.com/DigiTuccar/HistoricalDataForTradeBacktest) ★39 — 
- [syuraj](https://github.com/syuraj)（第 3 层，star 合计 34）
    - [syuraj/smart-money](https://github.com/syuraj/smart-money) ★15 — 
    - [syuraj/stocks-prediction-engine](https://github.com/syuraj/stocks-prediction-engine) ★12 — Plots stock prediction using fb-prophet with data from alphavantage
    - [syuraj/CandleStick_Charts_from_TradingView](https://github.com/syuraj/CandleStick_Charts_from_TradingView) ★5 — Displays CandleStick charts from TradingView.com.
Saves your watchlist using SQLLite db.
N
    - [syuraj/ict-silver-bullet-indicator](https://github.com/syuraj/ict-silver-bullet-indicator) ★2 — ICT Silver Bullet Indicator
- [darkvolg](https://github.com/darkvolg)（第 3 层，star 合计 34）
    - [darkvolg/trendrider-strategy](https://github.com/darkvolg/trendrider-strategy) ★22 — Open-source Freqtrade strategy from the TrendRider crypto bot. Live stats: trendrider.net/
    - [darkvolg/Trading](https://github.com/darkvolg/Trading) ★12 — Open-source crypto trading strategy for Freqtrade. Multi-indicator confluence + hyperopt-t
- [ivanproskuryakov](https://github.com/ivanproskuryakov)（第 3 层，star 合计 33）
    - [ivanproskuryakov/ta-search](https://github.com/ivanproskuryakov/ta-search) ★30 — Trade entry indicator detection library
    - [ivanproskuryakov/ta-predict](https://github.com/ivanproskuryakov/ta-predict) ★3 — ohlc analysis and forecasting
    - [ivanproskuryakov/tradingview-charts](https://github.com/ivanproskuryakov/tradingview-charts) ★0 — 
- [bep20](https://github.com/bep20)（第 2 层，star 合计 28）
    - [bep20/bep20-token-generator](https://github.com/bep20/bep20-token-generator) ★12 — Create your own ERC20 or BEP20 Token in less than a minute with the most used Smart Contra
    - [bep20/Cryptocurrency-Creator](https://github.com/bep20/Cryptocurrency-Creator) ★8 — Cryptocurrency Token  Generator is the easiest and fastest way To Create ERC20 Token. Crea
    - [bep20/crypto-token-generator](https://github.com/bep20/crypto-token-generator) ★6 — Cryptocurrency Token  Generator is the easiest and fastest way To Create ERC20 Token. Crea
    - [bep20/crypto-token-creator](https://github.com/bep20/crypto-token-creator) ★1 — 
- [xsa-dev](https://github.com/xsa-dev)（第 2 层，star 合计 26）
    - [xsa-dev/hyperliquid-backtest](https://github.com/xsa-dev/hyperliquid-backtest) ★22 — 
    - [xsa-dev/jesse-optimization-cli](https://github.com/xsa-dev/jesse-optimization-cli) ★2 — CLI tool for creating and monitoring optimization sessions for Jesse Trading Bot trading s
    - [xsa-dev/crypto-breakout-screener](https://github.com/xsa-dev/crypto-breakout-screener) ★1 — Crypto breakout screener
    - [xsa-dev/AnalizeDashboard](https://github.com/xsa-dev/AnalizeDashboard) ★1 — Quantitative Trading Analysis Dashboard
- [kowhi](https://github.com/kowhi)（第 2 层，star 合计 23）
    - [kowhi/Freqai-Strategy](https://github.com/kowhi/Freqai-Strategy) ★23 — 
- [nodalytics](https://github.com/nodalytics)（第 1 层，star 合计 20）
    - [nodalytics/metatrader-terminal](https://github.com/nodalytics/metatrader-terminal) ★14 — MetaTrader Terminals with APIs(REST and Websockets)
    - [nodalytics/nt_adapters](https://github.com/nodalytics/nt_adapters) ★5 — Custom Nautilus Trader Adapters 
    - [nodalytics/till_infinity](https://github.com/nodalytics/till_infinity) ★1 — Prices the market with models of where volatility turns.
- [AzureKn1ght](https://github.com/AzureKn1ght)（第 3 层，star 合计 18）
    - [AzureKn1ght/AMM-Volume-Bot](https://github.com/AzureKn1ght/AMM-Volume-Bot) ★8 — AMM Volume Bot
    - [AzureKn1ght/philosopher](https://github.com/AzureKn1ght/philosopher) ★8 — This is a Tradingview Algo I made. 
    - [AzureKn1ght/Beekeeping-Miner](https://github.com/AzureKn1ght/Beekeeping-Miner) ★1 — Beekeeping Miner
    - [AzureKn1ght/Avax-Kingdom](https://github.com/AzureKn1ght/Avax-Kingdom) ★1 — Kingdom Cash Bot
- [mfzhang](https://github.com/mfzhang)（第 2 层，star 合计 17）
    - [mfzhang/20250613_DUO-AI-TradingBot](https://github.com/mfzhang/20250613_DUO-AI-TradingBot) ★6 — Reflective AI-powered crypto trading bot using Freqtrade, Bitvavo, GPT, and Grok for auton
    - [mfzhang/20250610_bitunix-automated-crypto-trading](https://github.com/mfzhang/20250610_bitunix-automated-crypto-trading) ★5 — bitunix automated crypto trading
    - [mfzhang/nira-trading-agent](https://github.com/mfzhang/nira-trading-agent) ★3 —  📊 A Python bot for automated crypto market analysis using RSI, MACD, Bollinger Bands, Fib
    - [mfzhang/20260416-rl-algo-trading](https://github.com/mfzhang/20260416-rl-algo-trading) ★1 — XAU/USD Reinforcement Learning Algorithmic Trading System - PPO/SAC agent, MT5, ZMQ, Strea
- [pi-2r](https://github.com/pi-2r)（第 3 层，star 合计 15）
    - [pi-2r/Quant-Science](https://github.com/pi-2r/Quant-Science) ★15 — Python Quant Stack
- [fearless-spider](https://github.com/fearless-spider)（第 2 层，star 合计 10）
    - [fearless-spider/IKH-Quant-Connect](https://github.com/fearless-spider/IKH-Quant-Connect) ★10 — Ichimoku Kinko Hyo strategy powered by Quant Connect for Python
    - [fearless-spider/alphaquant_dashboard](https://github.com/fearless-spider/alphaquant_dashboard) ★0 — Interactive dashboard written in R language
    - [fearless-spider/quantum](https://github.com/fearless-spider/quantum) ★0 — 
- [amoghkini](https://github.com/amoghkini)（第 3 层，star 合计 9）
    - [amoghkini/Algo-Trading-Framework](https://github.com/amoghkini/Algo-Trading-Framework) ★9 — This is the basic algo trading framework for low to medium frequency trading.
- [MapleFrogStudio](https://github.com/MapleFrogStudio)（第 3 层，star 合计 9）
    - [MapleFrogStudio/hobbytrader](https://github.com/MapleFrogStudio/hobbytrader) ★4 — Hobby trader is a python package for algorithmic trading and backtesting on multiple asset
    - [MapleFrogStudio/algo_vibes_SP500_RSI](https://github.com/MapleFrogStudio/algo_vibes_SP500_RSI) ★4 — Algovibe's RSI Strategy on S&P Stocks
    - [MapleFrogStudio/charting-tradingview](https://github.com/MapleFrogStudio/charting-tradingview) ★1 — Simple demo with code base to plot Microsoft price data on a trading view lightweight char
    - [MapleFrogStudio/LightGBM-Trading](https://github.com/MapleFrogStudio/LightGBM-Trading) ★0 — 
- [ASGDLO](https://github.com/ASGDLO)（第 1 层，star 合计 8）
    - [ASGDLO/Quantitative-Binance-Futures](https://github.com/ASGDLO/Quantitative-Binance-Futures) ★7 — old spot version to futures trading mode
    - [ASGDLO/stra](https://github.com/ASGDLO/stra) ★1 — Custom trading strategies using the freqtrade framework
    - [ASGDLO/freqtrade_Ethan](https://github.com/ASGDLO/freqtrade_Ethan) ★0 — 
    - [ASGDLO/freqtrade_RemotePairList](https://github.com/ASGDLO/freqtrade_RemotePairList) ★0 — 
- [baxr6](https://github.com/baxr6)（第 2 层，star 合计 8）
    - [baxr6/FreqForge](https://github.com/baxr6/FreqForge) ★4 — The Freqtrade Strategy & Backtesting Platform - Build • Test • Analyze • Optimize
    - [baxr6/NFIForge](https://github.com/baxr6/NFIForge) ★3 — Self-hosted real-time dashboard for freqtrade bots: live positions, risk, funding, signal 
    - [baxr6/Progress_Indicators](https://github.com/baxr6/Progress_Indicators) ★1 — 4EXT NG Progress Indicators
    - [baxr6/BTCGate](https://github.com/baxr6/BTCGate) ★0 — Per-coin regime engine for Freqtrade (turbulence from volume + funding, KAMA/EMA trend, li
- [blackcat1402](https://github.com/blackcat1402)（第 3 层，star 合计 8）
    - [blackcat1402/pinescript_automated_strategies_and_studies](https://github.com/blackcat1402/pinescript_automated_strategies_and_studies) ★5 — Trading indicators and strategies written in PineScript
    - [blackcat1402/pinescript-1](https://github.com/blackcat1402/pinescript-1) ★3 — collection of pine scripts for trading bot automation

## 五、重点候选（量化分>=2 且 star>=5）

- [pAulseperformance/awesome-pinescript](https://github.com/pAulseperformance/awesome-pinescript) ★2010 — A Comprehensive Collection of Everything Related to Tradingview Pine Script. 
- [davidzr/freqtrade-strategies](https://github.com/davidzr/freqtrade-strategies) ★566 — 
- [keithorange/PatternPy](https://github.com/keithorange/PatternPy) ★482 — 📈 PatternPy: A Python package revolutionizing trading analysis with high-speed pattern recognition, leveraging
- [just-nilux/awesome-tradingview](https://github.com/just-nilux/awesome-tradingview) ★468 — Curated list of noteworthy TradingView Strategies, Indicators and Alert Scripts for Trading Bots (PineScript)
- [jmrichardson/tuneta](https://github.com/jmrichardson/tuneta) ★463 — Intelligently optimizes technical indicators and optionally selects the least intercorrelated for use in machi
- [cloudQuant/backtrader](https://github.com/cloudQuant/backtrader) ★219 — Optimized Python fork of Backtrader for strategy backtesting and live trading, with vectorized and event-drive
- [cyberjunky/3commas-cyber-bots](https://github.com/cyberjunky/3commas-cyber-bots) ★219 — 3Commas bot helpers, AltRank, GalaxyScore, Watchlists, Auto-Compound, TrailingStopLoss, TakeProfitIncrement
- [imsatoshi/GeneTrader](https://github.com/imsatoshi/GeneTrader) ★204 — Genetic Algorithm Optimization for Trading Strategies
- [YuYuKunKun/chanlun.py](https://github.com/YuYuKunKun/chanlun.py) ★170 — 实现缠中说禅《教你炒股票108课》(缠论) 笔 线段 中枢 的识别 以及TradingView 前端 Backtrader 回测
- [hugoguerrap/crypto-claude-desk](https://github.com/hugoguerrap/crypto-claude-desk) ★124 — Multi-agent cryptocurrency intelligence system built with Claude Code. 6 AI agents, 66 MCP tools, Agent Teams,
- [just-nilux/awesome-freqtrade](https://github.com/just-nilux/awesome-freqtrade) ★100 — A continuously updated collection of Freqtrade and FreqAI Resources, Code Snippets, Strategies
- [just-nilux/legendary_ta](https://github.com/just-nilux/legendary_ta) ★70 — Python Trading Indicators for Freqtrade. Mostly conversion of MT4 and TradingView indicators.
- [keithorange/HUGE_FreqTrade_Strategy_Collection](https://github.com/keithorange/HUGE_FreqTrade_Strategy_Collection) ★59 — A lot (HUGE AMOUNT) of freqtrade strategies pulled from github and other sources. 
- [stefanoviana/deepalpha](https://github.com/stefanoviana/deepalpha) ★59 — AI crypto trading bot with deep neural network (84.9% accuracy, 25 coins). BiLSTM + Attention trained on GPU. 
- [keithorange/CryptoSuperScreener](https://github.com/keithorange/CryptoSuperScreener) ★54 — 🚀 CRYPTO SUPER SCREENER 🚀 Forget TradingView. THIS is the BEST Screener for Crypto (ALL exchanges supported by
- [DutchCryptoDad/FreqtradeInstallAndConfig](https://github.com/DutchCryptoDad/FreqtradeInstallAndConfig) ★53 — Installation and configuration of a Freqtrade trading bot on Linux Mint
- [DutchCryptoDad/SecureFreqtradeServer](https://github.com/DutchCryptoDad/SecureFreqtradeServer) ★47 — Tips to secure your Freqtrade bot server
- [DigiTuccar/HistoricalDataForTradeBacktest](https://github.com/DigiTuccar/HistoricalDataForTradeBacktest) ★39 — 
- [DutchCryptoDad/FreqtradeHyperoptGuide](https://github.com/DutchCryptoDad/FreqtradeHyperoptGuide) ★34 — Repository that belongs to my hyperparameter optimisation video on Youtube
- [cloudQuant/alphalens](https://github.com/cloudQuant/alphalens) ★30 — Performance analysis of predictive (alpha) factors
- [ivanproskuryakov/ta-search](https://github.com/ivanproskuryakov/ta-search) ★30 — Trade entry indicator detection library
- [DutchCryptoDad/FreqtradeMultibot](https://github.com/DutchCryptoDad/FreqtradeMultibot) ★25 — Repository belonging to the Freqtrade multibot Youtube video
- [xsa-dev/hyperliquid-backtest](https://github.com/xsa-dev/hyperliquid-backtest) ★22 — 
- [darkvolg/trendrider-strategy](https://github.com/darkvolg/trendrider-strategy) ★22 — Open-source Freqtrade strategy from the TrendRider crypto bot. Live stats: trendrider.net/live
- [DutchCryptoDad/FreqtradePlotting](https://github.com/DutchCryptoDad/FreqtradePlotting) ★21 — Github repository belonging to the youtube video about Freqtrade plotting
- [pAulseperformance/Binance-StochasticRSI](https://github.com/pAulseperformance/Binance-StochasticRSI) ★21 — Binance StochasticRSI Indicator
- [DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners](https://github.com/DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners) ★18 — Files belonging to my Youtube video "Freqtrade Bot strategy development for beginners"
- [DutchCryptoDad/FreqtradeServiceDockerInstallLinux](https://github.com/DutchCryptoDad/FreqtradeServiceDockerInstallLinux) ★16 — Install Docker and Freqtrade trading bot as a Linux service
- [DutchCryptoDad/FreqtradeDataAnalysisWithJupyterNotebooks](https://github.com/DutchCryptoDad/FreqtradeDataAnalysisWithJupyterNotebooks) ★15 — Repository beloning to the video Freqtrade data analysis with Jupyter Notebooks
- [stefanoviana/crypto-pump-scanner](https://github.com/stefanoviana/crypto-pump-scanner) ★15 — Real-time crypto pump detector for Bybit. Monitors 500+ pairs every 3s, auto-trades volume spikes with TP casc
- [nodalytics/metatrader-terminal](https://github.com/nodalytics/metatrader-terminal) ★14 — MetaTrader Terminals with APIs(REST and Websockets)
- [keithorange/FreqTradeCustomOrders](https://github.com/keithorange/FreqTradeCustomOrders) ★14 — Enhance your trading with advanced custom order placements, including specialized trailing stops and more, usi
- [handiko/TradingStrategy-Public](https://github.com/handiko/TradingStrategy-Public) ★14 — My collections of several trading strategies i made for anyone to use
- [cyberjunky/freqtrade-cyber-bots](https://github.com/cyberjunky/freqtrade-cyber-bots) ★14 — Freqtrade bot helpers and strategies
- [DutchCryptoDad/FreqtradeUtillityCommands](https://github.com/DutchCryptoDad/FreqtradeUtillityCommands) ★12 — Overview of Freqtrade utillity commandfs
- [darkvolg/Trading](https://github.com/darkvolg/Trading) ★12 — Open-source crypto trading strategy for Freqtrade. Multi-indicator confluence + hyperopt-tuned. Live performan
- [just-nilux/freqtrade_questdb](https://github.com/just-nilux/freqtrade_questdb) ★11 — Freqtrade consumer strategy to receive the dataframes of producers and store them in QuestDB for storage or fu
- [cloudQuant/backtrader_web](https://github.com/cloudQuant/backtrader_web) ★11 — AI for Investor: web-based full-cycle Backtrader strategy platform (Vue 3 + FastAPI) covering research, AI str
- [fearless-spider/IKH-Quant-Connect](https://github.com/fearless-spider/IKH-Quant-Connect) ★10 — Ichimoku Kinko Hyo strategy powered by Quant Connect for Python
- [handiko/Polymarket-Market-Finder](https://github.com/handiko/Polymarket-Market-Finder) ★10 — Deterministically find the binary outcome crypto market on Polymarket using real-time timestamp
- [handiko/Reverse-RSI-Forex-Strategy](https://github.com/handiko/Reverse-RSI-Forex-Strategy) ★10 — TradingView - Reverse RSI Forex Scalper
- [cloudQuant/fincore](https://github.com/cloudQuant/fincore) ★9 — Quantitative performance & risk analytics: 150+ financial metrics, portfolio optimization, Monte Carlo simulat
- [YuYuKunKun/chanlun.c99](https://github.com/YuYuKunKun/chanlun.c99) ★9 — 缠论多层次技术分析库。Python参考实现 +   C99高性能移植，双版输出逐笔完全一致。Python C API原生扩展  ，多线程安全，K线多周期合成，变动即重建架构。
- [AzureKn1ght/AMM-Volume-Bot](https://github.com/AzureKn1ght/AMM-Volume-Bot) ★8 — AMM Volume Bot
- [ASGDLO/Quantitative-Binance-Futures](https://github.com/ASGDLO/Quantitative-Binance-Futures) ★7 — old spot version to futures trading mode
- [Henrikmatos/crypto-screener](https://github.com/Henrikmatos/crypto-screener) ★7 — Application for calculating the ratings based on the indicators (SMA 20, SMA 50, SMA 200), oscillators (RSI) a
- [vlameiras/tradingview-webhook-integration](https://github.com/vlameiras/tradingview-webhook-integration) ★6 — A trading bot that receives signals from TradingView and automates trades on Binance, with potential for custo
- [keithorange/FreqTrade_Helpers](https://github.com/keithorange/FreqTrade_Helpers) ★6 — Helpers and Tools and Various Scripts Making FreqTrade 10000000000000x better
- [DutchCryptoDad/Freqtrade-user-Interface-and-REST-API](https://github.com/DutchCryptoDad/Freqtrade-user-Interface-and-REST-API) ★6 — Set up Freqtrade with graphical user interface and REST API
- [beemo88/OrderFlowTradingAlgoSierraChart](https://github.com/beemo88/OrderFlowTradingAlgoSierraChart) ★6 — This repository contains an order flow trading strategy implemented for Sierra Chart. 
- [mfzhang/20250613_DUO-AI-TradingBot](https://github.com/mfzhang/20250613_DUO-AI-TradingBot) ★6 — Reflective AI-powered crypto trading bot using Freqtrade, Bitvavo, GPT, and Grok for autonomous learning..
- [handiko/Trading-Strategy-Development-Example](https://github.com/handiko/Trading-Strategy-Development-Example) ★6 — Example of trading strategy development on MQL5
- [handiko/machine-learning-stock-backtesting](https://github.com/handiko/machine-learning-stock-backtesting) ★6 — Can a machine learning model beat buy-and-hold on Indonesian stocks? This project builds, tests, and rigorousl
- [cyberjunky/freqtrade-strategies](https://github.com/cyberjunky/freqtrade-strategies) ★6 — My freqtrade strategies
- [hrodrig/freqhub](https://github.com/hrodrig/freqhub) ★6 — Freqhub is a multi-bot dashboard for Freqtrade, designed to monitor and control multiple trading bot instances
- [nodalytics/nt_adapters](https://github.com/nodalytics/nt_adapters) ★5 — Custom Nautilus Trader Adapters 
- [santatic/bitter](https://github.com/santatic/bitter) ★5 — Trading robot base on TypeScript
- [keithorange/FastLoad_FreqUI_MultiBots](https://github.com/keithorange/FastLoad_FreqUI_MultiBots) ★5 — Quickly Load MULTIPLE FreqTrade strategies/bots into FreqUI! No more MANUAL typing! From file! 
- [just-nilux/ProfitView-Syntax-Library](https://github.com/just-nilux/ProfitView-Syntax-Library) ★5 — A collection of snippets to use with ProfitView
- [cloudQuant/backtrader_cpp](https://github.com/cloudQuant/backtrader_cpp) ★5 — rewrite backtrader in cpp

## 六、README 已克隆（按 star 前 100）

| 仓库 | star | 本地文件 |
| --- | ---: | --- |
| pAulseperformance/awesome-pinescript | 2010 | readmes/pAulseperformance__awesome-pinescript/README.md |
| keithorange/PatternPy | 482 | readmes/keithorange__PatternPy/README.md |
| just-nilux/awesome-tradingview | 468 | readmes/just-nilux__awesome-tradingview/README.md |
| jmrichardson/tuneta | 463 | readmes/jmrichardson__tuneta/README.md |
| cloudQuant/backtrader | 219 | readmes/cloudQuant__backtrader/README.md |
| cyberjunky/3commas-cyber-bots | 219 | readmes/cyberjunky__3commas-cyber-bots/README.md |
| imsatoshi/GeneTrader | 204 | readmes/imsatoshi__GeneTrader/README.md |
| YuYuKunKun/chanlun.py | 170 | readmes/YuYuKunKun__chanlun.py/README.md |
| hugoguerrap/crypto-claude-desk | 124 | readmes/hugoguerrap__crypto-claude-desk/README.md |
| handiko/Arduino-APRS | 120 | readmes/handiko__Arduino-APRS/README.md |
| just-nilux/awesome-freqtrade | 100 | readmes/just-nilux__awesome-freqtrade/README.md |
| 14790897/my-strategies | 76 | readmes/14790897__my-strategies/README.md |
| just-nilux/legendary_ta | 70 | readmes/just-nilux__legendary_ta/README.md |
| keithorange/HUGE_FreqTrade_Strategy_Collection | 59 | readmes/keithorange__HUGE_FreqTrade_Strategy_Collection/README.md |
| stefanoviana/deepalpha | 59 | readmes/stefanoviana__deepalpha/README.md |
| keithorange/CryptoSuperScreener | 54 | readmes/keithorange__CryptoSuperScreener/README.md |
| DutchCryptoDad/FreqtradeInstallAndConfig | 53 | readmes/DutchCryptoDad__FreqtradeInstallAndConfig/README.md |
| DutchCryptoDad/SecureFreqtradeServer | 47 | readmes/DutchCryptoDad__SecureFreqtradeServer/README.md |
| handiko/gr-APRS | 41 | readmes/handiko__gr-APRS/README.md |
| louis-cai/daily-indie-radar | 39 | readmes/louis-cai__daily-indie-radar/README.md |
| DutchCryptoDad/FreqtradeHyperoptGuide | 34 | readmes/DutchCryptoDad__FreqtradeHyperoptGuide/README.md |
| cloudQuant/alphalens | 30 | readmes/cloudQuant__alphalens/README.md |
| pAulseperformance/cryptopanic_scraper | 30 | readmes/pAulseperformance__cryptopanic_scraper/README.md |
| ivanproskuryakov/ta-search | 30 | readmes/ivanproskuryakov__ta-search/README.md |
| handiko/Dorji-TX-Shield | 28 | readmes/handiko__Dorji-TX-Shield/README.md |
| DutchCryptoDad/FreqtradeMultibot | 25 | readmes/DutchCryptoDad__FreqtradeMultibot/README.md |
| kowhi/Freqai-Strategy | 23 | readmes/kowhi__Freqai-Strategy/README.md |
| xsa-dev/hyperliquid-backtest | 22 | readmes/xsa-dev__hyperliquid-backtest/README.md |
| darkvolg/trendrider-strategy | 22 | readmes/darkvolg__trendrider-strategy/README.md |
| DutchCryptoDad/FreqtradePlotting | 21 | readmes/DutchCryptoDad__FreqtradePlotting/README.md |
| pAulseperformance/Binance-StochasticRSI | 21 | readmes/pAulseperformance__Binance-StochasticRSI/README.md |
| 14790897/ldo_coin | 18 | readmes/14790897__ldo_coin/README.md |
| DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners | 18 | readmes/DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners/README.md |
| DutchCryptoDad/continue | 17 | readmes/DutchCryptoDad__continue/README.md |
| cloudQuant/pymt5 | 17 | readmes/cloudQuant__pymt5/README.md |
| cyberjunky/AI---LLMs-For-Automated-Trading | 17 | readmes/cyberjunky__AI---LLMs-For-Automated-Trading/README.md |
| DutchCryptoDad/FreqtradeServiceDockerInstallLinux | 16 | readmes/DutchCryptoDad__FreqtradeServiceDockerInstallLinux/README.md |
| DutchCryptoDad/FreqtradeDataAnalysisWithJupyterNotebooks | 15 | readmes/DutchCryptoDad__FreqtradeDataAnalysisWithJupyterNotebooks/README.md |
| syuraj/smart-money | 15 | readmes/syuraj__smart-money/README.md |
| pi-2r/Quant-Science | 15 | readmes/pi-2r__Quant-Science/README.md |
| stefanoviana/crypto-pump-scanner | 15 | readmes/stefanoviana__crypto-pump-scanner/README.md |
| keithorange/FreqTradeCustomOrders | 14 | readmes/keithorange__FreqTradeCustomOrders/README.md |
| nodalytics/metatrader-terminal | 14 | readmes/nodalytics__metatrader-terminal/README.md |
| handiko/TradingStrategy-Public | 14 | readmes/handiko__TradingStrategy-Public/README.md |
| cyberjunky/freqtrade-cyber-bots | 14 | readmes/cyberjunky__freqtrade-cyber-bots/README.md |
| DutchCryptoDad/FreqtradeUtillityCommands | 12 | readmes/DutchCryptoDad__FreqtradeUtillityCommands/README.md |
| bep20/bep20-token-generator | 12 | readmes/bep20__bep20-token-generator/README.md |
| darkvolg/Trading | 12 | readmes/darkvolg__Trading/README.md |
| cloudQuant/backtrader_web | 11 | readmes/cloudQuant__backtrader_web/README.md |
| just-nilux/freqtrade_questdb | 11 | readmes/just-nilux__freqtrade_questdb/README.md |
| vlameiras/poe-trade-parser | 10 | readmes/vlameiras__poe-trade-parser/README.md |
| fearless-spider/IKH-Quant-Connect | 10 | readmes/fearless-spider__IKH-Quant-Connect/README.md |
| handiko/Polymarket-Market-Finder | 10 | readmes/handiko__Polymarket-Market-Finder/README.md |
| handiko/Reverse-RSI-Forex-Strategy | 10 | readmes/handiko__Reverse-RSI-Forex-Strategy/README.md |
| cloudQuant/fincore | 9 | readmes/cloudQuant__fincore/README.md |
| pAulseperformance/cryptopanic_API_Wrapper | 9 | readmes/pAulseperformance__cryptopanic_API_Wrapper/README.md |
| cyberjunky/home-assistant-bitaxe_monitor | 9 | readmes/cyberjunky__home-assistant-bitaxe_monitor/README.md |
| YuYuKunKun/chanlun.c99 | 9 | readmes/YuYuKunKun__chanlun.c99/README.md |
| amoghkini/Algo-Trading-Framework | 9 | readmes/amoghkini__Algo-Trading-Framework/README.md |
| AzureKn1ght/AMM-Volume-Bot | 8 | readmes/AzureKn1ght__AMM-Volume-Bot/README.md |
| AzureKn1ght/philosopher | 8 | readmes/AzureKn1ght__philosopher/README.md |
| vlameiras/poe-trade-scraper | 7 | readmes/vlameiras__poe-trade-scraper/README.md |
| ASGDLO/Quantitative-Binance-Futures | 7 | readmes/ASGDLO__Quantitative-Binance-Futures/README.md |
| Henrikmatos/crypto-screener | 7 | readmes/Henrikmatos__crypto-screener/README.md |
| cyberjunky/home-assistant-bitvavo | 7 | readmes/cyberjunky__home-assistant-bitvavo/README.md |
| vlameiras/tradingview-webhook-integration | 6 | readmes/vlameiras__tradingview-webhook-integration/README.md |
| DutchCryptoDad/Freqtrade-user-Interface-and-REST-API | 6 | readmes/DutchCryptoDad__Freqtrade-user-Interface-and-REST-API/README.md |
| beemo88/OrderFlowTradingAlgoSierraChart | 6 | readmes/beemo88__OrderFlowTradingAlgoSierraChart/README.md |
| mfzhang/20250613_DUO-AI-TradingBot | 6 | readmes/mfzhang__20250613_DUO-AI-TradingBot/README.md |
| Tapanhaz/FlatTrade-OptionChainStreamer | 6 | readmes/Tapanhaz__FlatTrade-OptionChainStreamer/README.md |
| handiko/Trading-Strategy-Development-Example | 6 | readmes/handiko__Trading-Strategy-Development-Example/README.md |
| handiko/machine-learning-stock-backtesting | 6 | readmes/handiko__machine-learning-stock-backtesting/README.md |
| handiko/Multi-Carrier-QPSK | 6 | readmes/handiko__Multi-Carrier-QPSK/README.md |
| hrodrig/freqhub | 6 | readmes/hrodrig__freqhub/README.md |
| cyberjunky/freqtrade-strategies | 6 | readmes/cyberjunky__freqtrade-strategies/README.md |
| ygowill/ChatgptVoiceUnlock | 5 | readmes/ygowill__ChatgptVoiceUnlock/README.md |
| santatic/bitter | 5 | readmes/santatic__bitter/README.md |
| keithorange/FastLoad_FreqUI_MultiBots | 5 | readmes/keithorange__FastLoad_FreqUI_MultiBots/README.md |
| nodalytics/nt_adapters | 5 | readmes/nodalytics__nt_adapters/README.md |
| keithorange/FreeQuantumRandomGenerator | 5 | readmes/keithorange__FreeQuantumRandomGenerator/README.md |
| DutchCryptoDad/dutchcryptodad | 5 | readmes/DutchCryptoDad__dutchcryptodad/README.md |
| just-nilux/ProfitView-Syntax-Library | 5 | readmes/just-nilux__ProfitView-Syntax-Library/README.md |
| cloudQuant/backtrader_cpp | 5 | readmes/cloudQuant__backtrader_cpp/README.md |
| mfzhang/20250610_bitunix-automated-crypto-trading | 5 | readmes/mfzhang__20250610_bitunix-automated-crypto-trading/README.md |
| blackcat1402/pinescript_automated_strategies_and_studies | 5 | readmes/blackcat1402__pinescript_automated_strategies_and_studies/README.md |
| forex24/tv_ib | 5 | readmes/forex24__tv_ib/README.md |
| amer2040/Jup-arbitrage-with-Core | 5 | readmes/amer2040__Jup-arbitrage-with-Core/README.md |
| amircp/cTrader-Layer | 5 | readmes/amircp__cTrader-Layer/README.md |
| handiko/RSI-2-Stock-Trading-Strategy-Pinescript | 5 | readmes/handiko__RSI-2-Stock-Trading-Strategy-Pinescript/README.md |
| DutchCryptoDad/rag | 4 | readmes/DutchCryptoDad__rag/README.md |
| cloudQuant/woniunote | 4 | readmes/cloudQuant__woniunote/README.md |
| baxr6/FreqForge | 4 | readmes/baxr6__FreqForge/README.md |
| DutchCryptoDad/FreqtradeTelegram | 4 | readmes/DutchCryptoDad__FreqtradeTelegram/README.md |
| MapleFrogStudio/hobbytrader | 4 | readmes/MapleFrogStudio__hobbytrader/README.md |
| MapleFrogStudio/algo_vibes_SP500_RSI | 4 | readmes/MapleFrogStudio__algo_vibes_SP500_RSI/README.md |
| handiko/RSI-2-Portfolio-Trading-Strategy-Backtester | 4 | readmes/handiko__RSI-2-Portfolio-Trading-Strategy-Backtester/README.md |
| keithorange/SuperFastBacktest | 3 | readmes/keithorange__SuperFastBacktest/README.md |
| jifengthu/high-frequency-trading-system-simulation | 3 | readmes/jifengthu__high-frequency-trading-system-simulation/README.md |
| Khanhlinhdang/FuturesTrading | 3 | readmes/Khanhlinhdang__FuturesTrading/README.md |
| just-nilux/awesome-ml-trading | 3 | readmes/just-nilux__awesome-ml-trading/README.md |

## 七、待补清单

- 起点仓库 566 个 star 者：归档仓库名单被隐藏，无法获取（不是脚本问题）。
- 官方 freqtrade 主仓与官方策略仓：按要求本轮不抓，下一轮加入后可补进第 1 层。
- 未克隆到 README 的 42 个：无 README、默认分支名异常、或网络失败（可用同命令补跑）。
- 只对“量化相关且非 fork”的仓库展开 star/fork（否则请求量爆炸）；其余仓库只留元数据。
- 网络抖动（SSL EOF）会造成个别仓库名单缺失，重跑对应 stage 可补齐。
