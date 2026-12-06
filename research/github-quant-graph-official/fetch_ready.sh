#!/bin/bash
# clone every repo in strategies.md (shallow) and copy the listed strategy files
set -u
DEST="$1"
if [ -z "$DEST" ]; then DEST=./strategies_src; fi
mkdir -p "$DEST"
cd "$DEST" || exit 1
PICKED="$DEST/_picked"; mkdir -p "$PICKED"
[ -d "14790897__freqtrade-strategy" ] || git clone --depth 1 "https://github.com/14790897/freqtrade-strategy.git" "14790897__freqtrade-strategy" || echo "FAILED 14790897/freqtrade-strategy"
cp "14790897__freqtrade-strategy/user_data/strategies/EV.py" "$PICKED/14790897__freqtrade-strategy__user_data__strategies__EV.py" 2>/dev/null || true
cp "14790897__freqtrade-strategy/user_data/strategies/E0V1E.py" "$PICKED/14790897__freqtrade-strategy__user_data__strategies__E0V1E.py" 2>/dev/null || true
cp "14790897__freqtrade-strategy/user_data/strategies/NASOSv5_mod4_E0V1E.py" "$PICKED/14790897__freqtrade-strategy__user_data__strategies__NASOSv5_mod4_E0V1E.py" 2>/dev/null || true
cp "14790897__freqtrade-strategy/user_data/strategies/originale/NASOSv5_mod3.py" "$PICKED/14790897__freqtrade-strategy__user_data__strategies__originale__NASOSv5_mod3.py" 2>/dev/null || true
cp "14790897__freqtrade-strategy/user_data/strategies/originale/ElliotV8_original_ichiv3.py" "$PICKED/14790897__freqtrade-strategy__user_data__strategies__originale__ElliotV8_original_ichiv3.py" 2>/dev/null || true
cp "14790897__freqtrade-strategy/user_data/strategies/Scalping.py" "$PICKED/14790897__freqtrade-strategy__user_data__strategies__Scalping.py" 2>/dev/null || true
cp "14790897__freqtrade-strategy/user_data/strategies/originale/fakeout-strategy.py" "$PICKED/14790897__freqtrade-strategy__user_data__strategies__originale__fakeout-strategy.py" 2>/dev/null || true
[ -d "14790897__my-strategies" ] || git clone --depth 1 "https://github.com/14790897/my-strategies.git" "14790897__my-strategies" || echo "FAILED 14790897/my-strategies"
cp "14790897__my-strategies/LSTM/AlexStrategyFinalV90.py" "$PICKED/14790897__my-strategies__LSTM__AlexStrategyFinalV90.py" 2>/dev/null || true
cp "14790897__my-strategies/E0V1E/E0V1E.py" "$PICKED/14790897__my-strategies__E0V1E__E0V1E.py" 2>/dev/null || true
cp "14790897__my-strategies/negative example/kamafama/KamaFama_2.py" "$PICKED/14790897__my-strategies__negative example__kamafama__KamaFama_2.py" 2>/dev/null || true
cp "14790897__my-strategies/AHR999/ahr999_freqtrade.py" "$PICKED/14790897__my-strategies__AHR999__ahr999_freqtrade.py" 2>/dev/null || true
[ -d "6Kmfi6HP__ft-userdata-llm-share" ] || git clone --depth 1 "https://github.com/6Kmfi6HP/ft-userdata-llm-share.git" "6Kmfi6HP__ft-userdata-llm-share" || echo "FAILED 6Kmfi6HP/ft-userdata-llm-share"
cp "6Kmfi6HP__ft-userdata-llm-share/user_data/strategies/LLMFunctionStrategy.py" "$PICKED/6Kmfi6HP__ft-userdata-llm-share__user_data__strategies__LLMFunctionStrategy.py" 2>/dev/null || true
[ -d "896779967__Hands-Deep-Freq" ] || git clone --depth 1 "https://github.com/896779967/Hands-Deep-Freq.git" "896779967__Hands-Deep-Freq" || echo "FAILED 896779967/Hands-Deep-Freq"
cp "896779967__Hands-Deep-Freq/strategies/VolumeSurgeStrategy.py" "$PICKED/896779967__Hands-Deep-Freq__strategies__VolumeSurgeStrategy.py" 2>/dev/null || true
cp "896779967__Hands-Deep-Freq/strategies/MultiIndicatorAdaptiveStrategy.py" "$PICKED/896779967__Hands-Deep-Freq__strategies__MultiIndicatorAdaptiveStrategy.py" 2>/dev/null || true
cp "896779967__Hands-Deep-Freq/strategies/SmartVolumeSurge_Short.py" "$PICKED/896779967__Hands-Deep-Freq__strategies__SmartVolumeSurge_Short.py" 2>/dev/null || true
cp "896779967__Hands-Deep-Freq/strategies/SmartVolumeSurgeStrategy.py" "$PICKED/896779967__Hands-Deep-Freq__strategies__SmartVolumeSurgeStrategy.py" 2>/dev/null || true
[ -d "999suntin__freqtrade" ] || git clone --depth 1 "https://github.com/999suntin/freqtrade.git" "999suntin__freqtrade" || echo "FAILED 999suntin/freqtrade"
cp "999suntin__freqtrade/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/999suntin__freqtrade__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "999suntin__freqtrade/freqtrade/strategy/interface.py" "$PICKED/999suntin__freqtrade__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "ACodePorter__freqtrade-future" ] || git clone --depth 1 "https://github.com/ACodePorter/freqtrade-future.git" "ACodePorter__freqtrade-future" || echo "FAILED ACodePorter/freqtrade-future"
cp "ACodePorter__freqtrade-future/user_data/strategies/AdvancedFuturesStrategy.py" "$PICKED/ACodePorter__freqtrade-future__user_data__strategies__AdvancedFuturesStrategy.py" 2>/dev/null || true
cp "ACodePorter__freqtrade-future/user_data/strategies/RossCameronFuturesStrategy.py" "$PICKED/ACodePorter__freqtrade-future__user_data__strategies__RossCameronFuturesStrategy.py" 2>/dev/null || true
cp "ACodePorter__freqtrade-future/user_data/strategies/FuturesAIRiskStrategy.py" "$PICKED/ACodePorter__freqtrade-future__user_data__strategies__FuturesAIRiskStrategy.py" 2>/dev/null || true
cp "ACodePorter__freqtrade-future/user_data/strategies/SimpleFuturesStrategy.py" "$PICKED/ACodePorter__freqtrade-future__user_data__strategies__SimpleFuturesStrategy.py" 2>/dev/null || true
[ -d "ASGDLO__Quantitative-Binance-Futures" ] || git clone --depth 1 "https://github.com/ASGDLO/Quantitative-Binance-Futures.git" "ASGDLO__Quantitative-Binance-Futures" || echo "FAILED ASGDLO/Quantitative-Binance-Futures"
cp "ASGDLO__Quantitative-Binance-Futures/Quantopianist/freqtrade/strategy/interface.py" "$PICKED/ASGDLO__Quantitative-Binance-Futures__Quantopianist__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "ASGDLO__freqtrade_stuff_strategies" ] || git clone --depth 1 "https://github.com/ASGDLO/freqtrade_stuff_strategies.git" "ASGDLO__freqtrade_stuff_strategies" || echo "FAILED ASGDLO/freqtrade_stuff_strategies"
cp "ASGDLO__freqtrade_stuff_strategies/NostalgiaForInfinityV7_SMAv2_1 (1).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__NostalgiaForInfinityV7_SMAv2_1 (1).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/BeastBotXBLR6.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__BeastBotXBLR6.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/BB_RPB_TSL_BI-v4_EWO2-v3.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__BB_RPB_TSL_BI-v4_EWO2-v3.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/CombinedBinHAndClucV8.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__CombinedBinHAndClucV8.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/FrayNew-HyperOpt (1).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__FrayNew-HyperOpt (1).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/FRAYSTRAT-BTCUSDT-1H.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__FRAYSTRAT-BTCUSDT-1H.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/FrayLIVEBTC15m.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__FrayLIVEBTC15m.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/NFI731_BUSD.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__NFI731_BUSD.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/BB_RPB_TSL_SMA_Tranz_1_5_2_MAIN (9).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__BB_RPB_TSL_SMA_Tranz_1_5_2_MAIN (9).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/TrailingBuyStratClucBBRPBMODE.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__TrailingBuyStratClucBBRPBMODE.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/ClucHAnix_BB_RPB_MOD_trailing_buy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__ClucHAnix_BB_RPB_MOD_trailing_buy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/MacheteV8bRallimod.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__MacheteV8bRallimod.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/BB_RPB_3c.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__BB_RPB_3c.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/LongShortRangeTradingMachetesV1-1.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__LongShortRangeTradingMachetesV1-1.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/SAR (1).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__SAR (1).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Dyna_opti.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Dyna_opti.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/TrailingBuy_ClucHAnix_5m_E0V1E_by_TraNz.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__TrailingBuy_ClucHAnix_5m_E0V1E_by_TraNz.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/ClucHAnix2.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__ClucHAnix2.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/ep3mas2.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__ep3mas2.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/MabStra.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__MabStra.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/precognition (1).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__precognition (1).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/multima.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__multima.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/CCIStrategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__CCIStrategy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Chained.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Chained.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Zeus_HO (1).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Zeus_HO (1).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Saturn5.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Saturn5.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/ClucCrypROI.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__ClucCrypROI.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Apollo11_TB_MOD_TranZ.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Apollo11_TB_MOD_TranZ.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/ClucCrypSlow (1).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__ClucCrypSlow (1).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/MoniGoManiHyperStrategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__MoniGoManiHyperStrategy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/NostalgiaForInfinityXw (2).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__NostalgiaForInfinityXw (2).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/HourBasedStrategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__HourBasedStrategy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Cluc4werk.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Cluc4werk.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/StochRSITEMA.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__StochRSITEMA.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/CofiBitStrategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__CofiBitStrategy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/HLHB.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__HLHB.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/tbedit (2).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__tbedit (2).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/NostalgiaForInfinityNext.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/NFIX_BB_RPB.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__NFIX_BB_RPB.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/NostalgiaForInfinityX.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__NostalgiaForInfinityX.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Solipsis-Con.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Solipsis-Con.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Supertrend.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Supertrend.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/TuplaBollinger.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__TuplaBollinger.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/QuickBuyStrategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__QuickBuyStrategy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/BBRSI.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__BBRSI.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/MACDCCI.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__MACDCCI.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/ScalpingCCI.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__ScalpingCCI.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Ichimoku_SenkouSpanCross.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Ichimoku_SenkouSpanCross.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/RenkoYolo.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__RenkoYolo.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/BlueEyes_MPP_v1.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__BlueEyes_MPP_v1.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/IchimokuStrategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__IchimokuStrategy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/XtraThicc.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__XtraThicc.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/new_turtle.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__new_turtle.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Miku_PP_v3.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Miku_PP_v3.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/UpSliceStrategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__UpSliceStrategy.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/SolipsisMM.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__SolipsisMM.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/TrailingBuySellStrat (1).py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__TrailingBuySellStrat (1).py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Pmax.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Pmax.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Schism-v1.6.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Schism-v1.6.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Solipsis-tradedbexp.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Solipsis-tradedbexp.py" 2>/dev/null || true
cp "ASGDLO__freqtrade_stuff_strategies/Prediction_Strategy.py" "$PICKED/ASGDLO__freqtrade_stuff_strategies__Prediction_Strategy.py" 2>/dev/null || true
[ -d "ASGDLO__stra" ] || git clone --depth 1 "https://github.com/ASGDLO/stra.git" "ASGDLO__stra" || echo "FAILED ASGDLO/stra"
cp "ASGDLO__stra/ROCR100.py" "$PICKED/ASGDLO__stra__ROCR100.py" 2>/dev/null || true
cp "ASGDLO__stra/Obelisk_Ichimoku_ZEMA_v1.py" "$PICKED/ASGDLO__stra__Obelisk_Ichimoku_ZEMA_v1.py" 2>/dev/null || true
cp "ASGDLO__stra/OTTPivotStrategy.py" "$PICKED/ASGDLO__stra__OTTPivotStrategy.py" 2>/dev/null || true
cp "ASGDLO__stra/MOTT.py" "$PICKED/ASGDLO__stra__MOTT.py" 2>/dev/null || true
cp "ASGDLO__stra/ROTT.py" "$PICKED/ASGDLO__stra__ROTT.py" 2>/dev/null || true
cp "ASGDLO__stra/PHL2_YIGITBOX.py" "$PICKED/ASGDLO__stra__PHL2_YIGITBOX.py" 2>/dev/null || true
cp "ASGDLO__stra/CHOP.py" "$PICKED/ASGDLO__stra__CHOP.py" 2>/dev/null || true
cp "ASGDLO__stra/PivotBandStrategy.py" "$PICKED/ASGDLO__stra__PivotBandStrategy.py" 2>/dev/null || true
cp "ASGDLO__stra/PivotChaikinStrategy.py" "$PICKED/ASGDLO__stra__PivotChaikinStrategy.py" 2>/dev/null || true
cp "ASGDLO__stra/RectangleBottomStrategy.py" "$PICKED/ASGDLO__stra__RectangleBottomStrategy.py" 2>/dev/null || true
cp "ASGDLO__stra/TillsonT3Strategy.py" "$PICKED/ASGDLO__stra__TillsonT3Strategy.py" 2>/dev/null || true
cp "ASGDLO__stra/TrendChannelStrategy.py" "$PICKED/ASGDLO__stra__TrendChannelStrategy.py" 2>/dev/null || true
[ -d "Artesania-Honuras__OpenBB" ] || git clone --depth 1 "https://github.com/Artesania-Honuras/OpenBB.git" "Artesania-Honuras__OpenBB" || echo "FAILED Artesania-Honuras/OpenBB"
cp "Artesania-Honuras__OpenBB/strategies/rotacion_momentum.py" "$PICKED/Artesania-Honuras__OpenBB__strategies__rotacion_momentum.py" 2>/dev/null || true
cp "Artesania-Honuras__OpenBB/strategies/StrategyContextoOpenBB.py" "$PICKED/Artesania-Honuras__OpenBB__strategies__StrategyContextoOpenBB.py" 2>/dev/null || true
[ -d "Aurang-z3b__Freqtrade-Manual-strategy" ] || git clone --depth 1 "https://github.com/Aurang-z3b/Freqtrade-Manual-strategy.git" "Aurang-z3b__Freqtrade-Manual-strategy" || echo "FAILED Aurang-z3b/Freqtrade-Manual-strategy"
cp "Aurang-z3b__Freqtrade-Manual-strategy/user_data/strategies/MyAdvancedStrategy.py" "$PICKED/Aurang-z3b__Freqtrade-Manual-strategy__user_data__strategies__MyAdvancedStrategy.py" 2>/dev/null || true
[ -d "Bachhsunkid__agent-to-earn" ] || git clone --depth 1 "https://github.com/Bachhsunkid/agent-to-earn.git" "Bachhsunkid__agent-to-earn" || echo "FAILED Bachhsunkid/agent-to-earn"
cp "Bachhsunkid__agent-to-earn/user_data/strategies/live/long_breakout_60_exit_30.py" "$PICKED/Bachhsunkid__agent-to-earn__user_data__strategies__live__long_breakout_60_exit_30.py" 2>/dev/null || true
[ -d "Black-J08__freqtrade-config-strategies" ] || git clone --depth 1 "https://github.com/Black-J08/freqtrade-config-strategies.git" "Black-J08__freqtrade-config-strategies" || echo "FAILED Black-J08/freqtrade-config-strategies"
cp "Black-J08__freqtrade-config-strategies/user_data/strategies/momentum.py" "$PICKED/Black-J08__freqtrade-config-strategies__user_data__strategies__momentum.py" 2>/dev/null || true
[ -d "Branly76__DecoBbDca" ] || git clone --depth 1 "https://github.com/Branly76/DecoBbDca.git" "Branly76__DecoBbDca" || echo "FAILED Branly76/DecoBbDca"
cp "Branly76__DecoBbDca/user_data/strategies/DecoBbDca_1.py" "$PICKED/Branly76__DecoBbDca__user_data__strategies__DecoBbDca_1.py" 2>/dev/null || true
[ -d "CattonNyan__freqtrade-vibe-strategies" ] || git clone --depth 1 "https://github.com/CattonNyan/freqtrade-vibe-strategies.git" "CattonNyan__freqtrade-vibe-strategies" || echo "FAILED CattonNyan/freqtrade-vibe-strategies"
cp "CattonNyan__freqtrade-vibe-strategies/strategies/KoreanStarterStrategy.py" "$PICKED/CattonNyan__freqtrade-vibe-strategies__strategies__KoreanStarterStrategy.py" 2>/dev/null || true
cp "CattonNyan__freqtrade-vibe-strategies/strategies/MultiTimeframeAtrStrategy.py" "$PICKED/CattonNyan__freqtrade-vibe-strategies__strategies__MultiTimeframeAtrStrategy.py" 2>/dev/null || true
cp "CattonNyan__freqtrade-vibe-strategies/strategies/VibeRsiStrategy.py" "$PICKED/CattonNyan__freqtrade-vibe-strategies__strategies__VibeRsiStrategy.py" 2>/dev/null || true
[ -d "Chae0220__txt_file" ] || git clone --depth 1 "https://github.com/Chae0220/txt_file.git" "Chae0220__txt_file" || echo "FAILED Chae0220/txt_file"
cp "Chae0220__txt_file/NostalgiaForInfinityNext.py" "$PICKED/Chae0220__txt_file__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "Chae0220__txt_file/NFI7HO2.py" "$PICKED/Chae0220__txt_file__NFI7HO2.py" 2>/dev/null || true
cp "Chae0220__txt_file/Combined_NFIv6_SMA.py" "$PICKED/Chae0220__txt_file__Combined_NFIv6_SMA.py" 2>/dev/null || true
cp "Chae0220__txt_file/ElliotV2.py" "$PICKED/Chae0220__txt_file__ElliotV2.py" 2>/dev/null || true
cp "Chae0220__txt_file/NostalgiaForInfinityV5MultiOffsetAndHO.py" "$PICKED/Chae0220__txt_file__NostalgiaForInfinityV5MultiOffsetAndHO.py" 2>/dev/null || true
cp "Chae0220__txt_file/NotAnotherSMAOffsetStrategyX1.py" "$PICKED/Chae0220__txt_file__NotAnotherSMAOffsetStrategyX1.py" 2>/dev/null || true
cp "Chae0220__txt_file/NotAnotherSMAOffsetStrategy.py" "$PICKED/Chae0220__txt_file__NotAnotherSMAOffsetStrategy.py" 2>/dev/null || true
cp "Chae0220__txt_file/NostalgiaForInfinityNext_ChangeToTower_V2.py" "$PICKED/Chae0220__txt_file__NostalgiaForInfinityNext_ChangeToTower_V2.py" 2>/dev/null || true
cp "Chae0220__txt_file/NFINextMultiOffsetAndHO.py" "$PICKED/Chae0220__txt_file__NFINextMultiOffsetAndHO.py" 2>/dev/null || true
cp "Chae0220__txt_file/NostalgiaForInfinityV8_9_1.py" "$PICKED/Chae0220__txt_file__NostalgiaForInfinityV8_9_1.py" 2>/dev/null || true
cp "Chae0220__txt_file/SMAIP3.py" "$PICKED/Chae0220__txt_file__SMAIP3.py" 2>/dev/null || true
cp "Chae0220__txt_file/adx_strategytsedit.py" "$PICKED/Chae0220__txt_file__adx_strategytsedit.py" 2>/dev/null || true
[ -d "Chae0220__txt_file2" ] || git clone --depth 1 "https://github.com/Chae0220/txt_file2.git" "Chae0220__txt_file2" || echo "FAILED Chae0220/txt_file2"
cp "Chae0220__txt_file2/SMAOG.py" "$PICKED/Chae0220__txt_file2__SMAOG.py" 2>/dev/null || true
cp "Chae0220__txt_file2/SMAOffsetProtectOptV1Mod2.py" "$PICKED/Chae0220__txt_file2__SMAOffsetProtectOptV1Mod2.py" 2>/dev/null || true
[ -d "ChaseRun__CryptoBot" ] || git clone --depth 1 "https://github.com/ChaseRun/CryptoBot.git" "ChaseRun__CryptoBot" || echo "FAILED ChaseRun/CryptoBot"
cp "ChaseRun__CryptoBot/user_data/strategies/CombinedBinHAndClucV8.py" "$PICKED/ChaseRun__CryptoBot__user_data__strategies__CombinedBinHAndClucV8.py" 2>/dev/null || true
[ -d "ChaseRun__trading-bot" ] || git clone --depth 1 "https://github.com/ChaseRun/trading-bot.git" "ChaseRun__trading-bot" || echo "FAILED ChaseRun/trading-bot"
cp "ChaseRun__trading-bot/user_data/strategies/Solipsis_v5.py" "$PICKED/ChaseRun__trading-bot__user_data__strategies__Solipsis_v5.py" 2>/dev/null || true
cp "ChaseRun__trading-bot/user_data/strategies/BinCluckin_V6_FIRST.py" "$PICKED/ChaseRun__trading-bot__user_data__strategies__BinCluckin_V6_FIRST.py" 2>/dev/null || true
[ -d "ChinaWallace__transaction_push" ] || git clone --depth 1 "https://github.com/ChinaWallace/transaction_push.git" "ChinaWallace__transaction_push" || echo "FAILED ChinaWallace/transaction_push"
cp "ChinaWallace__transaction_push/app/strategies/supertrend_strategy.py" "$PICKED/ChinaWallace__transaction_push__app__strategies__supertrend_strategy.py" 2>/dev/null || true
cp "ChinaWallace__transaction_push/app/strategies/base_strategy.py" "$PICKED/ChinaWallace__transaction_push__app__strategies__base_strategy.py" 2>/dev/null || true
[ -d "Chshjohnnyhappy119__btc-strategy-lab" ] || git clone --depth 1 "https://github.com/Chshjohnnyhappy119/btc-strategy-lab.git" "Chshjohnnyhappy119__btc-strategy-lab" || echo "FAILED Chshjohnnyhappy119/btc-strategy-lab"
cp "Chshjohnnyhappy119__btc-strategy-lab/user_data/strategies/BtcHybrid.py" "$PICKED/Chshjohnnyhappy119__btc-strategy-lab__user_data__strategies__BtcHybrid.py" 2>/dev/null || true
cp "Chshjohnnyhappy119__btc-strategy-lab/user_data/strategies/EmaCrossFlow.py" "$PICKED/Chshjohnnyhappy119__btc-strategy-lab__user_data__strategies__EmaCrossFlow.py" 2>/dev/null || true
cp "Chshjohnnyhappy119__btc-strategy-lab/user_data/strategies/EmaCrossFunding.py" "$PICKED/Chshjohnnyhappy119__btc-strategy-lab__user_data__strategies__EmaCrossFunding.py" 2>/dev/null || true
cp "Chshjohnnyhappy119__btc-strategy-lab/user_data/strategies/EmaCross.py" "$PICKED/Chshjohnnyhappy119__btc-strategy-lab__user_data__strategies__EmaCross.py" 2>/dev/null || true
cp "Chshjohnnyhappy119__btc-strategy-lab/user_data/strategies/EmaEnsemble.py" "$PICKED/Chshjohnnyhappy119__btc-strategy-lab__user_data__strategies__EmaEnsemble.py" 2>/dev/null || true
cp "Chshjohnnyhappy119__btc-strategy-lab/user_data/strategies/EmaEnsembleVariants.py" "$PICKED/Chshjohnnyhappy119__btc-strategy-lab__user_data__strategies__EmaEnsembleVariants.py" 2>/dev/null || true
[ -d "Cxleb001__avax-agentic-wealth-copilot" ] || git clone --depth 1 "https://github.com/Cxleb001/avax-agentic-wealth-copilot.git" "Cxleb001__avax-agentic-wealth-copilot" || echo "FAILED Cxleb001/avax-agentic-wealth-copilot"
cp "Cxleb001__avax-agentic-wealth-copilot/user_data/strategies/mini_reversion_strategy.py" "$PICKED/Cxleb001__avax-agentic-wealth-copilot__user_data__strategies__mini_reversion_strategy.py" 2>/dev/null || true
[ -d "DatianLee__trading-strategies" ] || git clone --depth 1 "https://github.com/DatianLee/trading-strategies.git" "DatianLee__trading-strategies" || echo "FAILED DatianLee/trading-strategies"
cp "DatianLee__trading-strategies/user_data/strategies/S9_MFT_Aggressive_TrendAcceleration.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S9_MFT_Aggressive_TrendAcceleration.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S1_HFT_Conservative_MicroTrend_Scalper.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S1_HFT_Conservative_MicroTrend_Scalper.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S10_LFT_Aggressive_RegimeSwitch_Trend.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S10_LFT_Aggressive_RegimeSwitch_Trend.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S2_HFT_Aggressive_MeanReversion_Fade.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S2_HFT_Aggressive_MeanReversion_Fade.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S3_MFT_Conservative_TrendPullback.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S3_MFT_Conservative_TrendPullback.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S8_HFT_Progressive_Orderflow_Impulse.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S8_HFT_Progressive_Orderflow_Impulse.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S4_MFT_Progressive_BreakoutRetest.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S4_MFT_Progressive_BreakoutRetest.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S5_LFT_Conservative_MTF_TrendReversal.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S5_LFT_Conservative_MTF_TrendReversal.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S6_LFT_Progressive_Momentum_Rotation.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S6_LFT_Progressive_Momentum_Rotation.py" 2>/dev/null || true
cp "DatianLee__trading-strategies/user_data/strategies/S7_Event_Volatility_Shock_Strategy.py" "$PICKED/DatianLee__trading-strategies__user_data__strategies__S7_Event_Volatility_Shock_Strategy.py" 2>/dev/null || true
[ -d "DaxxTrias__NFI_FQ" ] || git clone --depth 1 "https://github.com/DaxxTrias/NFI_FQ.git" "DaxxTrias__NFI_FQ" || echo "FAILED DaxxTrias/NFI_FQ"
cp "DaxxTrias__NFI_FQ/user_data/strategies/NostalgiaForInfinityX.py" "$PICKED/DaxxTrias__NFI_FQ__user_data__strategies__NostalgiaForInfinityX.py" 2>/dev/null || true
cp "DaxxTrias__NFI_FQ/user_data/strategies/Legacy/NostalgiaForInfinityNext.py" "$PICKED/DaxxTrias__NFI_FQ__user_data__strategies__Legacy__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "DaxxTrias__NFI_FQ/user_data/strategies/Legacy/NostalgiaForInfinityNextGen.py" "$PICKED/DaxxTrias__NFI_FQ__user_data__strategies__Legacy__NostalgiaForInfinityNextGen.py" 2>/dev/null || true
[ -d "DerSalvador__freqtrade-k8s-helm-chart" ] || git clone --depth 1 "https://github.com/DerSalvador/freqtrade-k8s-helm-chart.git" "DerSalvador__freqtrade-k8s-helm-chart" || echo "FAILED DerSalvador/freqtrade-k8s-helm-chart"
cp "DerSalvador__freqtrade-k8s-helm-chart/strategies/stratetgy_123124312412.py" "$PICKED/DerSalvador__freqtrade-k8s-helm-chart__strategies__stratetgy_123124312412.py" 2>/dev/null || true
cp "DerSalvador__freqtrade-k8s-helm-chart/strategies/StrategyScalpingFast2.py" "$PICKED/DerSalvador__freqtrade-k8s-helm-chart__strategies__StrategyScalpingFast2.py" 2>/dev/null || true
cp "DerSalvador__freqtrade-k8s-helm-chart/strategies/Strategy001_custom_exit.py" "$PICKED/DerSalvador__freqtrade-k8s-helm-chart__strategies__Strategy001_custom_exit.py" 2>/dev/null || true
cp "DerSalvador__freqtrade-k8s-helm-chart/strategies/Strategy001.py" "$PICKED/DerSalvador__freqtrade-k8s-helm-chart__strategies__Strategy001.py" 2>/dev/null || true
[ -d "DerSalvador__nateemma-strategies" ] || git clone --depth 1 "https://github.com/DerSalvador/nateemma-strategies.git" "DerSalvador__nateemma-strategies" || echo "FAILED DerSalvador/nateemma-strategies"
cp "DerSalvador__nateemma-strategies/archived/Strategy003.py" "$PICKED/DerSalvador__nateemma-strategies__archived__Strategy003.py" 2>/dev/null || true
[ -d "DucTran2511__crypto-trading-lab" ] || git clone --depth 1 "https://github.com/DucTran2511/crypto-trading-lab.git" "DucTran2511__crypto-trading-lab" || echo "FAILED DucTran2511/crypto-trading-lab"
cp "DucTran2511__crypto-trading-lab/user_data/strategies/BollingerMeanReversion.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__BollingerMeanReversion.py" 2>/dev/null || true
cp "DucTran2511__crypto-trading-lab/user_data/strategies/ATRAdaptiveMeanReversion.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__ATRAdaptiveMeanReversion.py" 2>/dev/null || true
cp "DucTran2511__crypto-trading-lab/user_data/strategies/MultiTimeframeTrend.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__MultiTimeframeTrend.py" 2>/dev/null || true
cp "DucTran2511__crypto-trading-lab/user_data/strategies/MACDVolume.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__MACDVolume.py" 2>/dev/null || true
cp "DucTran2511__crypto-trading-lab/user_data/strategies/RSITrend.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__RSITrend.py" 2>/dev/null || true
cp "DucTran2511__crypto-trading-lab/user_data/strategies/EMACrossover.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__EMACrossover.py" 2>/dev/null || true
cp "DucTran2511__crypto-trading-lab/user_data/strategies/DonchianBreakout.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__DonchianBreakout.py" 2>/dev/null || true
cp "DucTran2511__crypto-trading-lab/user_data/strategies/TimeSeriesMomentumSpot.py" "$PICKED/DucTran2511__crypto-trading-lab__user_data__strategies__TimeSeriesMomentumSpot.py" 2>/dev/null || true
[ -d "DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners" ] || git clone --depth 1 "https://github.com/DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners.git" "DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners" || echo "FAILED DutchCryptoDad/FreqtradeBotStrategyDevelopmentForBeginners"
cp "DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners/SmaRsiStrategy.py" "$PICKED/DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners__SmaRsiStrategy.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners/MacdStrategy.py" "$PICKED/DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners__MacdStrategy.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners/MyStrategyTemplate.py" "$PICKED/DutchCryptoDad__FreqtradeBotStrategyDevelopmentForBeginners__MyStrategyTemplate.py" 2>/dev/null || true
[ -d "DutchCryptoDad__FreqtradeHyperoptGuide" ] || git clone --depth 1 "https://github.com/DutchCryptoDad/FreqtradeHyperoptGuide.git" "DutchCryptoDad__FreqtradeHyperoptGuide" || echo "FAILED DutchCryptoDad/FreqtradeHyperoptGuide"
cp "DutchCryptoDad__FreqtradeHyperoptGuide/MyAwesomeStrategy.py" "$PICKED/DutchCryptoDad__FreqtradeHyperoptGuide__MyAwesomeStrategy.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradeHyperoptGuide/SmaCrossStrat.py" "$PICKED/DutchCryptoDad__FreqtradeHyperoptGuide__SmaCrossStrat.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradeHyperoptGuide/RsiStrat.py" "$PICKED/DutchCryptoDad__FreqtradeHyperoptGuide__RsiStrat.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradeHyperoptGuide/RsiStrategy.py" "$PICKED/DutchCryptoDad__FreqtradeHyperoptGuide__RsiStrategy.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradeHyperoptGuide/SmaCrossStrategy.py" "$PICKED/DutchCryptoDad__FreqtradeHyperoptGuide__SmaCrossStrategy.py" 2>/dev/null || true
[ -d "DutchCryptoDad__FreqtradeMultibot" ] || git clone --depth 1 "https://github.com/DutchCryptoDad/FreqtradeMultibot.git" "DutchCryptoDad__FreqtradeMultibot" || echo "FAILED DutchCryptoDad/FreqtradeMultibot"
cp "DutchCryptoDad__FreqtradeMultibot/strategies/MyNewStrategy.py" "$PICKED/DutchCryptoDad__FreqtradeMultibot__strategies__MyNewStrategy.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradeMultibot/strategies/SmaRsiStrategy.py" "$PICKED/DutchCryptoDad__FreqtradeMultibot__strategies__SmaRsiStrategy.py" 2>/dev/null || true
[ -d "DutchCryptoDad__FreqtradePlotting" ] || git clone --depth 1 "https://github.com/DutchCryptoDad/FreqtradePlotting.git" "DutchCryptoDad__FreqtradePlotting" || echo "FAILED DutchCryptoDad/FreqtradePlotting"
cp "DutchCryptoDad__FreqtradePlotting/kcx_strat_prod.py" "$PICKED/DutchCryptoDad__FreqtradePlotting__kcx_strat_prod.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradePlotting/kcx_strat_prod_plot.py" "$PICKED/DutchCryptoDad__FreqtradePlotting__kcx_strat_prod_plot.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradePlotting/SmaRsiStrategy.py" "$PICKED/DutchCryptoDad__FreqtradePlotting__SmaRsiStrategy.py" 2>/dev/null || true
cp "DutchCryptoDad__FreqtradePlotting/SmaRsiStrategy_plot.py" "$PICKED/DutchCryptoDad__FreqtradePlotting__SmaRsiStrategy_plot.py" 2>/dev/null || true
[ -d "EdgeLuck__freqtrade-open-interest" ] || git clone --depth 1 "https://github.com/EdgeLuck/freqtrade-open-interest.git" "EdgeLuck__freqtrade-open-interest" || echo "FAILED EdgeLuck/freqtrade-open-interest"
cp "EdgeLuck__freqtrade-open-interest/example_strategy.py" "$PICKED/EdgeLuck__freqtrade-open-interest__example_strategy.py" 2>/dev/null || true
[ -d "Frank9932__freqtrade_strategies" ] || git clone --depth 1 "https://github.com/Frank9932/freqtrade_strategies.git" "Frank9932__freqtrade_strategies" || echo "FAILED Frank9932/freqtrade_strategies"
cp "Frank9932__freqtrade_strategies/b_/sample_strategy.py" "$PICKED/Frank9932__freqtrade_strategies__b___sample_strategy.py" 2>/dev/null || true
[ -d "GeorgeMurAlkh__freqtrade-stuff" ] || git clone --depth 1 "https://github.com/GeorgeMurAlkh/freqtrade-stuff.git" "GeorgeMurAlkh__freqtrade-stuff" || echo "FAILED GeorgeMurAlkh/freqtrade-stuff"
cp "GeorgeMurAlkh__freqtrade-stuff/user_data/strategies/TheRealPullbackV2.py" "$PICKED/GeorgeMurAlkh__freqtrade-stuff__user_data__strategies__TheRealPullbackV2.py" 2>/dev/null || true
cp "GeorgeMurAlkh__freqtrade-stuff/user_data/strategies/CombinedBinHAndClucV2.py" "$PICKED/GeorgeMurAlkh__freqtrade-stuff__user_data__strategies__CombinedBinHAndClucV2.py" 2>/dev/null || true
cp "GeorgeMurAlkh__freqtrade-stuff/user_data/strategies/SMAOffsetV2.py" "$PICKED/GeorgeMurAlkh__freqtrade-stuff__user_data__strategies__SMAOffsetV2.py" 2>/dev/null || true
cp "GeorgeMurAlkh__freqtrade-stuff/user_data/strategies/MinmaxF.py" "$PICKED/GeorgeMurAlkh__freqtrade-stuff__user_data__strategies__MinmaxF.py" 2>/dev/null || true
[ -d "GucciThief__digital-ocean-freqtrade" ] || git clone --depth 1 "https://github.com/GucciThief/digital-ocean-freqtrade.git" "GucciThief__digital-ocean-freqtrade" || echo "FAILED GucciThief/digital-ocean-freqtrade"
cp "GucciThief__digital-ocean-freqtrade/freqtrade/strategy/interface.py" "$PICKED/GucciThief__digital-ocean-freqtrade__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "HANSAFUNC__freqtrade_strategies" ] || git clone --depth 1 "https://github.com/HANSAFUNC/freqtrade_strategies.git" "HANSAFUNC__freqtrade_strategies" || echo "FAILED HANSAFUNC/freqtrade_strategies"
cp "HANSAFUNC__freqtrade_strategies/strategies/AWATRCT.py" "$PICKED/HANSAFUNC__freqtrade_strategies__strategies__AWATRCT.py" 2>/dev/null || true
cp "HANSAFUNC__freqtrade_strategies/strategies/ARIMA_MTF_CS.py" "$PICKED/HANSAFUNC__freqtrade_strategies__strategies__ARIMA_MTF_CS.py" 2>/dev/null || true
cp "HANSAFUNC__freqtrade_strategies/strategies/Best5m.py" "$PICKED/HANSAFUNC__freqtrade_strategies__strategies__Best5m.py" 2>/dev/null || true
[ -d "HainesCaius__freqtradestrat" ] || git clone --depth 1 "https://github.com/HainesCaius/freqtradestrat.git" "HainesCaius__freqtradestrat" || echo "FAILED HainesCaius/freqtradestrat"
cp "HainesCaius__freqtradestrat/bbrsi_strat.py" "$PICKED/HainesCaius__freqtradestrat__bbrsi_strat.py" 2>/dev/null || true
[ -d "HanGuWon__algorithm_trading" ] || git clone --depth 1 "https://github.com/HanGuWon/algorithm_trading.git" "HanGuWon__algorithm_trading" || echo "FAILED HanGuWon/algorithm_trading"
cp "HanGuWon__algorithm_trading/user_data/strategies/VolatilityRotationMR.py" "$PICKED/HanGuWon__algorithm_trading__user_data__strategies__VolatilityRotationMR.py" 2>/dev/null || true
[ -d "HanGuWon__binance-crypto-scanning-bot" ] || git clone --depth 1 "https://github.com/HanGuWon/binance-crypto-scanning-bot.git" "HanGuWon__binance-crypto-scanning-bot" || echo "FAILED HanGuWon/binance-crypto-scanning-bot"
cp "HanGuWon__binance-crypto-scanning-bot/integrations/freqtrade/user_data/strategies/SignalParityFuturesStrategy.py" "$PICKED/HanGuWon__binance-crypto-scanning-bot__integrations__freqtrade__user_data__strategies__SignalParityFuturesStrategy.py" 2>/dev/null || true
[ -d "HanishDhanwalkar__VisionTrade" ] || git clone --depth 1 "https://github.com/HanishDhanwalkar/VisionTrade.git" "HanishDhanwalkar__VisionTrade" || echo "FAILED HanishDhanwalkar/VisionTrade"
cp "HanishDhanwalkar__VisionTrade/fretrade_templates/FreqaiExampleHybridStrategy.py" "$PICKED/HanishDhanwalkar__VisionTrade__fretrade_templates__FreqaiExampleHybridStrategy.py" 2>/dev/null || true
cp "HanishDhanwalkar__VisionTrade/fretrade_templates/FreqaiExampleStrategy.py" "$PICKED/HanishDhanwalkar__VisionTrade__fretrade_templates__FreqaiExampleStrategy.py" 2>/dev/null || true
[ -d "Haoyun8__Freqai11.py" ] || git clone --depth 1 "https://github.com/Haoyun8/Freqai11.py.git" "Haoyun8__Freqai11.py" || echo "FAILED Haoyun8/Freqai11.py"
cp "Haoyun8__Freqai11.py/NFI5MOHO_WIP.py" "$PICKED/Haoyun8__Freqai11.py__NFI5MOHO_WIP.py" 2>/dev/null || true
[ -d "IvanLetteri__AITA---Strategies" ] || git clone --depth 1 "https://github.com/IvanLetteri/AITA---Strategies.git" "IvanLetteri__AITA---Strategies" || echo "FAILED IvanLetteri/AITA---Strategies"
cp "IvanLetteri__AITA---Strategies/reinforced-smooth-scalp-berlinguyinca/ReinforcedSmoothScalp.py" "$PICKED/IvanLetteri__AITA---Strategies__reinforced-smooth-scalp-berlinguyinca__ReinforcedSmoothScalp.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/demasmacrossover/DemaSmaCrossoverHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__demasmacrossover__DemaSmaCrossoverHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/supertrend-soriano/SupertrendHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__supertrend-soriano__SupertrendHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/supertrend-soriano/Supertrend_commented.py" "$PICKED/IvanLetteri__AITA---Strategies__supertrend-soriano__Supertrend_commented.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/mabstra-azizi/mabStra.py" "$PICKED/IvanLetteri__AITA---Strategies__mabstra-azizi__mabStra.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/heracles-azizi/Heracles.py" "$PICKED/IvanLetteri__AITA---Strategies__heracles-azizi__Heracles.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/rsi-stoch-macd/powerxhopt.py" "$PICKED/IvanLetteri__AITA---Strategies__rsi-stoch-macd__powerxhopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/simple-berlinguyinca/SimpleHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__simple-berlinguyinca__SimpleHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/vulcan/VulcanHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__vulcan__VulcanHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/smooth-scalp-berlinguyinca/SmoothScalp.py" "$PICKED/IvanLetteri__AITA---Strategies__smooth-scalp-berlinguyinca__SmoothScalp.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/adxmomentum-berlinguyinca/ADXMomentumHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__adxmomentum-berlinguyinca__ADXMomentumHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/keltnerchannel-rsi/keltnerchannel-rsi.py" "$PICKED/IvanLetteri__AITA---Strategies__keltnerchannel-rsi__keltnerchannel-rsi.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/sma-rsi/SmaRsiHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__sma-rsi__SmaRsiHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/rsi-stoch-macd/powerx.py" "$PICKED/IvanLetteri__AITA---Strategies__rsi-stoch-macd__powerx.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/scalp-berlinguyinca/Scalp.py" "$PICKED/IvanLetteri__AITA---Strategies__scalp-berlinguyinca__Scalp.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/demasmacrossover/DemaSmaCrossover.py" "$PICKED/IvanLetteri__AITA---Strategies__demasmacrossover__DemaSmaCrossover.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/demasmacrossover/DemaSmaCrossoverPlot.py" "$PICKED/IvanLetteri__AITA---Strategies__demasmacrossover__DemaSmaCrossoverPlot.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/simple-berlinguyinca/Simple.py" "$PICKED/IvanLetteri__AITA---Strategies__simple-berlinguyinca__Simple.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/vulcan/Vulcan.py" "$PICKED/IvanLetteri__AITA---Strategies__vulcan__Vulcan.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/hlhb-huck-loves-her-bucks/hlhb.py" "$PICKED/IvanLetteri__AITA---Strategies__hlhb-huck-loves-her-bucks__hlhb.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/bb_riding/bollinger_talib-keep.py" "$PICKED/IvanLetteri__AITA---Strategies__bb_riding__bollinger_talib-keep.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/nfix/NostalgiaForInfinityX.py" "$PICKED/IvanLetteri__AITA---Strategies__nfix__NostalgiaForInfinityX.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/adxsmas-berlinguyinca/AdxSmasHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__adxsmas-berlinguyinca__AdxSmasHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/golden-death-cross/SmaCrossoverHopt.py" "$PICKED/IvanLetteri__AITA---Strategies__golden-death-cross__SmaCrossoverHopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/sma-macd-crossover/sma-macd-crossover.py" "$PICKED/IvanLetteri__AITA---Strategies__sma-macd-crossover__sma-macd-crossover.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_absoluteprice.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_absoluteprice.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_atr.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_atr.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_atr_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_atr_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_dcd.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_dcd.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_dcd_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_dcd_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/hilo-macd/hilo_strat.py" "$PICKED/IvanLetteri__AITA---Strategies__hilo-macd__hilo_strat.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/sma-rsi/SmaRsiCrossover.py" "$PICKED/IvanLetteri__AITA---Strategies__sma-rsi__SmaRsiCrossover.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/ts_ks_crossover_DCD/ts-ks-crossover.py" "$PICKED/IvanLetteri__AITA---Strategies__ts_ks_crossover_DCD__ts-ks-crossover.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/hilo-macd/hilohopt.py" "$PICKED/IvanLetteri__AITA---Strategies__hilo-macd__hilohopt.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/adxmomentum-berlinguyinca/ADXMomentum.py" "$PICKED/IvanLetteri__AITA---Strategies__adxmomentum-berlinguyinca__ADXMomentum.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_indicator.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_indicator.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_indicator_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_indicator_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_offset.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_offset.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_offset_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_offset_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_openprice.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_openprice.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_openprice_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_openprice_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_pair.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_pair.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_pair_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_pair_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_stepped.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_stepped.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_stepped_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_stepped_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_time.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_time.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_time_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_time_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/customstoploss_examples/sma_sl_trail_fullcomment.py" "$PICKED/IvanLetteri__AITA---Strategies__customstoploss_examples__sma_sl_trail_fullcomment.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/golden-death-cross/SmaCrossover.py" "$PICKED/IvanLetteri__AITA---Strategies__golden-death-cross__SmaCrossover.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/hilo-macd/hilo.py" "$PICKED/IvanLetteri__AITA---Strategies__hilo-macd__hilo.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/bb_riding/bb_riding.py" "$PICKED/IvanLetteri__AITA---Strategies__bb_riding__bb_riding.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/supertrend-soriano/tripple_supertrend_1d.py" "$PICKED/IvanLetteri__AITA---Strategies__supertrend-soriano__tripple_supertrend_1d.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/godstra-Azizi/GodStra.py" "$PICKED/IvanLetteri__AITA---Strategies__godstra-Azizi__GodStra.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/godstra-Azizi/GodStra_annotated.py" "$PICKED/IvanLetteri__AITA---Strategies__godstra-Azizi__GodStra_annotated.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/tdsequential-berlinguyinca/TDSequentialStrategy.py" "$PICKED/IvanLetteri__AITA---Strategies__tdsequential-berlinguyinca__TDSequentialStrategy.py" 2>/dev/null || true
cp "IvanLetteri__AITA---Strategies/bb_riding/bb_riding_strat.py" "$PICKED/IvanLetteri__AITA---Strategies__bb_riding__bb_riding_strat.py" 2>/dev/null || true
[ -d "Jalgoz__trading-plan" ] || git clone --depth 1 "https://github.com/Jalgoz/trading-plan.git" "Jalgoz__trading-plan" || echo "FAILED Jalgoz/trading-plan"
cp "Jalgoz__trading-plan/strategies/EmaCrossRsi.py" "$PICKED/Jalgoz__trading-plan__strategies__EmaCrossRsi.py" 2>/dev/null || true
cp "Jalgoz__trading-plan/strategies/FreqaiLightgbm.py" "$PICKED/Jalgoz__trading-plan__strategies__FreqaiLightgbm.py" 2>/dev/null || true
[ -d "Jason767445898__Atrade" ] || git clone --depth 1 "https://github.com/Jason767445898/Atrade.git" "Jason767445898__Atrade" || echo "FAILED Jason767445898/Atrade"
cp "Jason767445898__Atrade/user_data/backtest_results/backtest-result-2026-02-16_09-43-13/backtest-result-2026-02-16_09-43-13_DualHalfTrendStrategy.py" "$PICKED/Jason767445898__Atrade__user_data__backtest_results__backtest-result-2026-02-16_09-43-13__backtest-result-2026-02-16_09-43-13_DualHalfTrendStrategy.py" 2>/dev/null || true
[ -d "JuanParker1__thetest.gq" ] || git clone --depth 1 "https://github.com/JuanParker1/thetest.gq.git" "JuanParker1__thetest.gq" || echo "FAILED JuanParker1/thetest.gq"
cp "JuanParker1__thetest.gq/NFI/NostalgiaForInfinityX.py" "$PICKED/JuanParker1__thetest.gq__NFI__NostalgiaForInfinityX.py" 2>/dev/null || true
[ -d "KIMQI001__trend_zone" ] || git clone --depth 1 "https://github.com/KIMQI001/trend_zone.git" "KIMQI001__trend_zone" || echo "FAILED KIMQI001/trend_zone"
cp "KIMQI001__trend_zone/SMAOffSetStrategy.py" "$PICKED/KIMQI001__trend_zone__SMAOffSetStrategy.py" 2>/dev/null || true
[ -d "Kyle-Kao2023__p1-overdrive-ns" ] || git clone --depth 1 "https://github.com/Kyle-Kao2023/p1-overdrive-ns.git" "Kyle-Kao2023__p1-overdrive-ns" || echo "FAILED Kyle-Kao2023/p1-overdrive-ns"
cp "Kyle-Kao2023__p1-overdrive-ns/adapters/freqtrade/ExternalDecisionStrategy.py" "$PICKED/Kyle-Kao2023__p1-overdrive-ns__adapters__freqtrade__ExternalDecisionStrategy.py" 2>/dev/null || true
[ -d "LazyPigPig__freqtrade-grid" ] || git clone --depth 1 "https://github.com/LazyPigPig/freqtrade-grid.git" "LazyPigPig__freqtrade-grid" || echo "FAILED LazyPigPig/freqtrade-grid"
cp "LazyPigPig__freqtrade-grid/freqtrade/templates/FreqaiExampleHybridStrategy.py" "$PICKED/LazyPigPig__freqtrade-grid__freqtrade__templates__FreqaiExampleHybridStrategy.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/LazyPigPig__freqtrade-grid__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_WTDCA_Strategy_Future.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_WTDCA_Strategy_Future.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_DCA_Strategy_Future_Both.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_DCA_Strategy_Future_Both.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_DCA_Strategy_Future_Long.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_DCA_Strategy_Future_Long.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_DCA_Strategy_Future_Short.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_DCA_Strategy_Future_Short.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_GRID_Strategy_Future.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_GRID_Strategy_Future.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_GRID_Strategy_Future_Long.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_GRID_Strategy_Future_Long.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_GRID_Strategy_Spot.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_GRID_Strategy_Spot.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_WTDCA_Strategy.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_WTDCA_Strategy.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/DCA.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__DCA.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_DCA_Strategy_Future.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_DCA_Strategy_Future.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/ADX_PRICE_GRID_Strategy_Future_Short.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__ADX_PRICE_GRID_Strategy_Future_Short.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/freqtrade/strategy/interface.py" "$PICKED/LazyPigPig__freqtrade-grid__freqtrade__strategy__interface.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/DCA_GRID_Strategy.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__DCA_GRID_Strategy.py" 2>/dev/null || true
cp "LazyPigPig__freqtrade-grid/user_data/strategies/REBALANCE.py" "$PICKED/LazyPigPig__freqtrade-grid__user_data__strategies__REBALANCE.py" 2>/dev/null || true
[ -d "Lord1Egypt__atum" ] || git clone --depth 1 "https://github.com/Lord1Egypt/atum.git" "Lord1Egypt__atum" || echo "FAILED Lord1Egypt/atum"
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/BB_RPB_TSL_BI.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__BB_RPB_TSL_BI.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Viprasol-Tech_freqtrade-strategy/ViprasolEmaStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Viprasol-Tech_freqtrade-strategy__ViprasolEmaStrategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/CyberImmortal_clawdrive/strategy_eth_1h_quality.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__CyberImmortal_clawdrive__strategy_eth_1h_quality.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ynstf_Good-Freqtrade-Strategies/E0V1E_53_Sharpe.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ynstf_Good-Freqtrade-Strategies__E0V1E_53_Sharpe.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/KelterOptimizedV2.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__KelterOptimizedV2.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/MMR-19_freqtrade-strategies/BinClucMadSMADevelop.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__MMR-19_freqtrade-strategies__BinClucMadSMADevelop.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ynstf_Good-Freqtrade-Strategies/Claude.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ynstf_Good-Freqtrade-Strategies__Claude.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/MMR-19_freqtrade-strategies/Tesla7.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__MMR-19_freqtrade-strategies__Tesla7.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ynstf_Good-Freqtrade-Strategies/V8ichi.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ynstf_Good-Freqtrade-Strategies__V8ichi.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Tsapu_T41-ML-brocolli/NASOSv4.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Tsapu_T41-ML-brocolli__NASOSv4.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Tsapu_T41-ML-brocolli/NotAnotherSMAOffsetStrategyHOv3.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Tsapu_T41-ML-brocolli__NotAnotherSMAOffsetStrategyHOv3.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Tsapu_T41-ML-brocolli/ElliotV8.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Tsapu_T41-ML-brocolli__ElliotV8.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ken2190_Freqtrade-Strategy/Supertrend.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ken2190_Freqtrade-Strategy__Supertrend.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ken2190_freqtrade-strategies-4/titanium.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ken2190_freqtrade-strategies-4__titanium.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/Solipsis5.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__Solipsis5.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/ClucMay72018.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__ClucMay72018.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/dieumerci8_freqtrade-strategy-builder/SafeEmaRsiStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__dieumerci8_freqtrade-strategy-builder__SafeEmaRsiStrategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/keltnerhopt.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__keltnerhopt.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Tsapu_T41-ML-brocolli/diamond.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Tsapu_T41-ML-brocolli__diamond.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/myownipgit_freqtrade-monitoring-stack/DefaultStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__myownipgit_freqtrade-monitoring-stack__DefaultStrategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/StarterStrategy_V01.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__StarterStrategy_V01.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ynstf_Good-Freqtrade-Strategies/FullyDynamicStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ynstf_Good-Freqtrade-Strategies__FullyDynamicStrategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ynstf_Good-Freqtrade-Strategies/EnhancedIndicatorStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ynstf_Good-Freqtrade-Strategies__EnhancedIndicatorStrategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ken2190_Freqtrade-Strategy/BBRSI.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ken2190_Freqtrade-Strategy__BBRSI.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/EnhancedCointPairsStrategy_V01.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__EnhancedCointPairsStrategy_V01.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/abweb3_Freqtrade-Strategies/SuperLeverageShortB.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__abweb3_Freqtrade-Strategies__SuperLeverageShortB.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ynstf_Good-Freqtrade-Strategies/ichiV1.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ynstf_Good-Freqtrade-Strategies__ichiV1.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Tsapu_T41-ML-brocolli/NostalgiaForInfinityX.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Tsapu_T41-ML-brocolli__NostalgiaForInfinityX.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/NFIX.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__NFIX.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Bederf_leah-freqtrade-strategies/LeahAI.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Bederf_leah-freqtrade-strategies__LeahAI.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/AverageStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__AverageStrategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/PatternRecognition.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__PatternRecognition.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ingpawat_freqtrade-strategy-with-backtest/GoldHedgeZeroMACD.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ingpawat_freqtrade-strategy-with-backtest__GoldHedgeZeroMACD.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/EMAVWAPStrategy_V01.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__EMAVWAPStrategy_V01.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/govinda777_bot_freqtrade_strategies/CombinedBinHAndCluc.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__govinda777_bot_freqtrade_strategies__CombinedBinHAndCluc.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/aplicy-com_guarded-trader/Baseline4h.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__aplicy-com_guarded-trader__Baseline4h.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kamelch_freqtrade-strategy-lab/bollinger_macd_adx_4h.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kamelch_freqtrade-strategy-lab__bollinger_macd_adx_4h.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Tsapu_T41-ML-brocolli/BrocolliV1.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Tsapu_T41-ML-brocolli__BrocolliV1.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ken2190_freqtrade-strategies-4/SmaCrossoverHopt.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ken2190_freqtrade-strategies-4__SmaCrossoverHopt.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kamelch_freqtrade-strategy-lab/macd_adx_4h.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kamelch_freqtrade-strategy-lab__macd_adx_4h.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ken2190_freqtrade-strategies-4/keltnerchannel.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ken2190_freqtrade-strategies-4__keltnerchannel.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/AdaptiveTrendStrategy_V02.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__AdaptiveTrendStrategy_V02.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/AdaptiveTrendStrategy_V01_ShortOnly.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__AdaptiveTrendStrategy_V01_ShortOnly.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/CointPairsStrategy_V01.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__CointPairsStrategy_V01.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/XSMomentumStrategy_V01.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__XSMomentumStrategy_V01.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jimmyfsm_KERRIGAN-Trading-Lab/EliteScalper5m.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jimmyfsm_KERRIGAN-Trading-Lab__EliteScalper5m.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/aplicy-com_guarded-trader/C05EmaFlip4h.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__aplicy-com_guarded-trader__C05EmaFlip4h.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/VolatilitySystem.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__VolatilitySystem.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Bederf_leah-freqtrade-strategies/LeahClock4.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Bederf_leah-freqtrade-strategies__LeahClock4.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/A1_ROFI_V02.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__A1_ROFI_V02.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/EnsembleDonchianStrategy_V01.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__EnsembleDonchianStrategy_V01.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jtscwhitney_freqtrade-strategy-lab/S1_FundingRateTiming_V01.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jtscwhitney_freqtrade-strategy-lab__S1_FundingRateTiming_V01.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/AonaSuzutsuki_FreqtradeStrategies/ClassicGridTrading.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__AonaSuzutsuki_FreqtradeStrategies__ClassicGridTrading.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/aplicy-com_guarded-trader/C01Tsmom1d.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__aplicy-com_guarded-trader__C01Tsmom1d.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/sebastianspicker_schrodingers-quant/H1ChannelBreakout.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__sebastianspicker_schrodingers-quant__H1ChannelBreakout.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/kristenmo20_freqtrade-strategies/HeikinAshiStrategySMA.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__kristenmo20_freqtrade-strategies__HeikinAshiStrategySMA.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Bederf_leah-freqtrade-strategies/Leah_E015_Trend.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Bederf_leah-freqtrade-strategies__Leah_E015_Trend.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/Bederf_leah-freqtrade-strategies/LeahClock4_A2.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__Bederf_leah-freqtrade-strategies__LeahClock4_A2.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/ingpawat_freqtrade-strategy-with-backtest/MACDZeroCrossStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__ingpawat_freqtrade-strategy-with-backtest__MACDZeroCrossStrategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/jimmyfsm_KERRIGAN-Trading-Lab/TrendBot42.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__jimmyfsm_KERRIGAN-Trading-Lab__TrendBot42.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/PyneSys_pynecore-examples/strategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__PyneSys_pynecore-examples__strategy.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/PyneSys_pynecore-examples/strategy-1.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__PyneSys_pynecore-examples__strategy-1.py" 2>/dev/null || true
cp "Lord1Egypt__atum/strategy-library/python/freqtrade/PelleNybe_Crypto-MCP-Server---by-Corax-CoLAB/McpEnhancedStrategy.py" "$PICKED/Lord1Egypt__atum__strategy-library__python__freqtrade__PelleNybe_Crypto-MCP-Server---by-Corax-CoLAB__McpEnhancedStrategy.py" 2>/dev/null || true
[ -d "LuaySakr__TradingBot_Freqtrade" ] || git clone --depth 1 "https://github.com/LuaySakr/TradingBot_Freqtrade.git" "LuaySakr__TradingBot_Freqtrade" || echo "FAILED LuaySakr/TradingBot_Freqtrade"
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/maninew.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__maninew.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/many.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__many.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/manybtc.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__manybtc.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/manytest.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__manytest.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/marketciphertest.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__marketciphertest.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/marketcypher.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__marketcypher.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/divergences.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__divergences.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/helkin.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__helkin.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/macd-strategy.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__macd-strategy.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/reinforced_scalp.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__reinforced_scalp.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/test.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__test.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/Obelisk_3EMA_StochRSI_ATR.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__Obelisk_3EMA_StochRSI_ATR.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/bband-rsi.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__bband-rsi.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/strategy1.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__strategy1.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/wavetrend.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__wavetrend.py" 2>/dev/null || true
cp "LuaySakr__TradingBot_Freqtrade/user_data/strategies/ichimoku.py" "$PICKED/LuaySakr__TradingBot_Freqtrade__user_data__strategies__ichimoku.py" 2>/dev/null || true
[ -d "LuaySakr__zahma" ] || git clone --depth 1 "https://github.com/LuaySakr/zahma.git" "LuaySakr__zahma" || echo "FAILED LuaySakr/zahma"
cp "LuaySakr__zahma/freqtrade/strategies/EMA200StrongCross.py" "$PICKED/LuaySakr__zahma__freqtrade__strategies__EMA200StrongCross.py" 2>/dev/null || true
[ -d "MBWu__learn_wave_trade" ] || git clone --depth 1 "https://github.com/MBWu/learn_wave_trade.git" "MBWu__learn_wave_trade" || echo "FAILED MBWu/learn_wave_trade"
cp "MBWu__learn_wave_trade/strategies/freqtrade/WaveSupportStrategy.py" "$PICKED/MBWu__learn_wave_trade__strategies__freqtrade__WaveSupportStrategy.py" 2>/dev/null || true
[ -d "Mandark-droid__EverGetChandelierExit" ] || git clone --depth 1 "https://github.com/Mandark-droid/EverGetChandelierExit.git" "Mandark-droid__EverGetChandelierExit" || echo "FAILED Mandark-droid/EverGetChandelierExit"
cp "Mandark-droid__EverGetChandelierExit/user_data/strategies/EverGetChandelierExit.py" "$PICKED/Mandark-droid__EverGetChandelierExit__user_data__strategies__EverGetChandelierExit.py" 2>/dev/null || true
cp "Mandark-droid__EverGetChandelierExit/user_data/strategies/EverGetChandelierExitSMAOffSet.py" "$PICKED/Mandark-droid__EverGetChandelierExit__user_data__strategies__EverGetChandelierExitSMAOffSet.py" 2>/dev/null || true
cp "Mandark-droid__EverGetChandelierExit/user_data/strategies/SMAOffset_Hippocritical_dca.py" "$PICKED/Mandark-droid__EverGetChandelierExit__user_data__strategies__SMAOffset_Hippocritical_dca.py" 2>/dev/null || true
cp "Mandark-droid__EverGetChandelierExit/legacy/NostalgiaForInfinityNext.py" "$PICKED/Mandark-droid__EverGetChandelierExit__legacy__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "Mandark-droid__EverGetChandelierExit/legacy/NostalgiaForInfinityNextGen.py" "$PICKED/Mandark-droid__EverGetChandelierExit__legacy__NostalgiaForInfinityNextGen.py" 2>/dev/null || true
[ -d "MattYudha__Trading-bou----matt" ] || git clone --depth 1 "https://github.com/MattYudha/Trading-bou----matt.git" "MattYudha__Trading-bou----matt" || echo "FAILED MattYudha/Trading-bou----matt"
cp "MattYudha__Trading-bou----matt/user_data/strategies/MyMACDStrategy.py" "$PICKED/MattYudha__Trading-bou----matt__user_data__strategies__MyMACDStrategy.py" 2>/dev/null || true
[ -d "Michalo303__TradeBot1" ] || git clone --depth 1 "https://github.com/Michalo303/TradeBot1.git" "Michalo303__TradeBot1" || echo "FAILED Michalo303/TradeBot1"
cp "Michalo303__TradeBot1/user_data/strategies/NostalgiaForInfinityX7.py" "$PICKED/Michalo303__TradeBot1__user_data__strategies__NostalgiaForInfinityX7.py" 2>/dev/null || true
[ -d "Michalo303__eurusd-agent-bot" ] || git clone --depth 1 "https://github.com/Michalo303/eurusd-agent-bot.git" "Michalo303__eurusd-agent-bot" || echo "FAILED Michalo303/eurusd-agent-bot"
cp "Michalo303__eurusd-agent-bot/crypto_freqtrade/user_data/strategies/PullbackTrendReclaim.py" "$PICKED/Michalo303__eurusd-agent-bot__crypto_freqtrade__user_data__strategies__PullbackTrendReclaim.py" 2>/dev/null || true
[ -d "MunkeyBalls__goddard" ] || git clone --depth 1 "https://github.com/MunkeyBalls/goddard.git" "MunkeyBalls__goddard" || echo "FAILED MunkeyBalls/goddard"
cp "MunkeyBalls__goddard/Apollo11.py" "$PICKED/MunkeyBalls__goddard__Apollo11.py" 2>/dev/null || true
cp "MunkeyBalls__goddard/Saturn5.py" "$PICKED/MunkeyBalls__goddard__Saturn5.py" 2>/dev/null || true
[ -d "Odelf18__odelf-bot" ] || git clone --depth 1 "https://github.com/Odelf18/odelf-bot.git" "Odelf18__odelf-bot" || echo "FAILED Odelf18/odelf-bot"
cp "Odelf18__odelf-bot/bot/user_data/strategies/OdelfPulse.py" "$PICKED/Odelf18__odelf-bot__bot__user_data__strategies__OdelfPulse.py" 2>/dev/null || true
cp "Odelf18__odelf-bot/bot/user_data/strategies/OdelfTrend.py" "$PICKED/Odelf18__odelf-bot__bot__user_data__strategies__OdelfTrend.py" 2>/dev/null || true
[ -d "PyaeHeinTun__beta_bot" ] || git clone --depth 1 "https://github.com/PyaeHeinTun/beta_bot.git" "PyaeHeinTun__beta_bot" || echo "FAILED PyaeHeinTun/beta_bot"
cp "PyaeHeinTun__beta_bot/beta_bot/strategy/lorentizen_classification_strategy.py" "$PICKED/PyaeHeinTun__beta_bot__beta_bot__strategy__lorentizen_classification_strategy.py" 2>/dev/null || true
[ -d "Rikj000__MoniGoMani" ] || git clone --depth 1 "https://github.com/Rikj000/MoniGoMani.git" "Rikj000__MoniGoMani" || echo "FAILED Rikj000/MoniGoMani"
cp "Rikj000__MoniGoMani/user_data/strategies/MoniGoManiHyperStrategy.py" "$PICKED/Rikj000__MoniGoMani__user_data__strategies__MoniGoManiHyperStrategy.py" 2>/dev/null || true
[ -d "RockSecLab__brale-core" ] || git clone --depth 1 "https://github.com/RockSecLab/brale-core.git" "RockSecLab__brale-core" || echo "FAILED RockSecLab/brale-core"
cp "RockSecLab__brale-core/dockerfile/configs/brale_shared_strategy.py" "$PICKED/RockSecLab__brale-core__dockerfile__configs__brale_shared_strategy.py" 2>/dev/null || true
[ -d "ShahAnuj2610__my-freqtrade" ] || git clone --depth 1 "https://github.com/ShahAnuj2610/my-freqtrade.git" "ShahAnuj2610__my-freqtrade" || echo "FAILED ShahAnuj2610/my-freqtrade"
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/BB_RPB_TSL.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__BB_RPB_TSL.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/NASOSRv6_private_Reinuvader_20211121.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__NASOSRv6_private_Reinuvader_20211121.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/BB_RTR.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__BB_RTR.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/MultiMA_TSL.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__MultiMA_TSL.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/CombinedBinHAndClucV8Hyper.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__CombinedBinHAndClucV8Hyper.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/NFI5MOHO_WIP.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__NFI5MOHO_WIP.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/NostalgiaForInfinityV3.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__NostalgiaForInfinityV3.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/BigZ04_TSL3.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__BigZ04_TSL3.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/Solipsis_v5.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__Solipsis_v5.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/CombinedBinHAndClucV6H.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__CombinedBinHAndClucV6H.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/ClucHAnix_5mTB1.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__ClucHAnix_5mTB1.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/NASOSv4.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__NASOSv4.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/SMAOffsetProtectOptV0.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__SMAOffsetProtectOptV0.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/ClucHAnix_BB_RPB.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__ClucHAnix_BB_RPB.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/MacheteV8bRallimod2.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__MacheteV8bRallimod2.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/Supertrend.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__Supertrend.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/RSIDivergence.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__RSIDivergence.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/Obelisk_Ichimoku_ZEMA_v1.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__Obelisk_Ichimoku_ZEMA_v1.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/Uptrend.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__Uptrend.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/ClucHAnix2.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__ClucHAnix2.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/EnsembleStrategy.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__EnsembleStrategy.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/SMAOffset.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__SMAOffset.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/CombinedBinHAndClucV6.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__CombinedBinHAndClucV6.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/CombinedBinHClucAndMADV6.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__CombinedBinHClucAndMADV6.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/Obelisk_Ichimoku_Slow_v1_3.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__Obelisk_Ichimoku_Slow_v1_3.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/nfiv7155.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__nfiv7155.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/NfiNextModded.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__NfiNextModded.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/SuperTrendPure.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__SuperTrendPure.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/AwesomeMacd.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__AwesomeMacd.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/XebTradeStrat.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__XebTradeStrat.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/DoesNothingStrategy.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__DoesNothingStrategy.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/GodStra.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__GodStra.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/BuyAllSellAllStrategy.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__BuyAllSellAllStrategy.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/tbedit.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__tbedit.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/AutoArimaTripleV1.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__AutoArimaTripleV1.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade/user_data/strategies/CryptoPrediction.py" "$PICKED/ShahAnuj2610__my-freqtrade__user_data__strategies__CryptoPrediction.py" 2>/dev/null || true
[ -d "ShahAnuj2610__my-freqtrade-nfi-nextgen" ] || git clone --depth 1 "https://github.com/ShahAnuj2610/my-freqtrade-nfi-nextgen.git" "ShahAnuj2610__my-freqtrade-nfi-nextgen" || echo "FAILED ShahAnuj2610/my-freqtrade-nfi-nextgen"
cp "ShahAnuj2610__my-freqtrade-nfi-nextgen/user_data/strategies/NostalgiaForInfinityX.py" "$PICKED/ShahAnuj2610__my-freqtrade-nfi-nextgen__user_data__strategies__NostalgiaForInfinityX.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade-nfi-nextgen/user_data/strategies/NostalgiaForInfinityNext.py" "$PICKED/ShahAnuj2610__my-freqtrade-nfi-nextgen__user_data__strategies__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "ShahAnuj2610__my-freqtrade-nfi-nextgen/user_data/strategies/tbedit.py" "$PICKED/ShahAnuj2610__my-freqtrade-nfi-nextgen__user_data__strategies__tbedit.py" 2>/dev/null || true
[ -d "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files" ] || git clone --depth 1 "https://github.com/Skytraders-Fork/My-Freqtrade-Crypto-Trading-Bot-Files.git" "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files" || echo "FAILED Skytraders-Fork/My-Freqtrade-Crypto-Trading-Bot-Files"
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/strategies/rsi_stochrsi_macd_ema.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__strategies__rsi_stochrsi_macd_ema.py" 2>/dev/null || true
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/strategies/rsi_bb_macd.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__strategies__rsi_bb_macd.py" 2>/dev/null || true
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/strategies/adx.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__strategies__adx.py" 2>/dev/null || true
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/strategies/bbrsi.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__strategies__bbrsi.py" 2>/dev/null || true
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/hyperopt/RSI_STOCHRSI_MACD_EMA_OPT.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__hyperopt__RSI_STOCHRSI_MACD_EMA_OPT.py" 2>/dev/null || true
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/hyperopt/rsi_bb_macd_opt.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__hyperopt__rsi_bb_macd_opt.py" 2>/dev/null || true
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/hyperopt/adx_opt.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__hyperopt__adx_opt.py" 2>/dev/null || true
cp "Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files/hyperopt/bbrsi_opt.py" "$PICKED/Skytraders-Fork__My-Freqtrade-Crypto-Trading-Bot-Files__hyperopt__bbrsi_opt.py" 2>/dev/null || true
[ -d "Skytraders__freqtrade-strategies" ] || git clone --depth 1 "https://github.com/Skytraders/freqtrade-strategies.git" "Skytraders__freqtrade-strategies" || echo "FAILED Skytraders/freqtrade-strategies"
cp "Skytraders__freqtrade-strategies/BBRSIStochHyperStrategy.py" "$PICKED/Skytraders__freqtrade-strategies__BBRSIStochHyperStrategy.py" 2>/dev/null || true
cp "Skytraders__freqtrade-strategies/BBRSIHyperStrategy.py" "$PICKED/Skytraders__freqtrade-strategies__BBRSIHyperStrategy.py" 2>/dev/null || true
cp "Skytraders__freqtrade-strategies/CombinedBinHAndClucHyperStrategy.py" "$PICKED/Skytraders__freqtrade-strategies__CombinedBinHAndClucHyperStrategy.py" 2>/dev/null || true
cp "Skytraders__freqtrade-strategies/ReinforcedQuickieHyperStrategy.py" "$PICKED/Skytraders__freqtrade-strategies__ReinforcedQuickieHyperStrategy.py" 2>/dev/null || true
cp "Skytraders__freqtrade-strategies/QuickieHyperStrategy.py" "$PICKED/Skytraders__freqtrade-strategies__QuickieHyperStrategy.py" 2>/dev/null || true
[ -d "Stibra1__Multitimeframe_bot" ] || git clone --depth 1 "https://github.com/Stibra1/Multitimeframe_bot.git" "Stibra1__Multitimeframe_bot" || echo "FAILED Stibra1/Multitimeframe_bot"
cp "Stibra1__Multitimeframe_bot/Multitimeframe.py" "$PICKED/Stibra1__Multitimeframe_bot__Multitimeframe.py" 2>/dev/null || true
[ -d "The0ps__stuff" ] || git clone --depth 1 "https://github.com/The0ps/stuff.git" "The0ps__stuff" || echo "FAILED The0ps/stuff"
cp "The0ps__stuff/freq/macdcrossover.py" "$PICKED/The0ps__stuff__freq__macdcrossover.py" 2>/dev/null || true
cp "The0ps__stuff/freq/macd.py" "$PICKED/The0ps__stuff__freq__macd.py" 2>/dev/null || true
cp "The0ps__stuff/freq/macd_short.py" "$PICKED/The0ps__stuff__freq__macd_short.py" 2>/dev/null || true
cp "The0ps__stuff/freq/all_entry_strategy_long.py" "$PICKED/The0ps__stuff__freq__all_entry_strategy_long.py" 2>/dev/null || true
[ -d "TheoBrigitte__freqtrade" ] || git clone --depth 1 "https://github.com/TheoBrigitte/freqtrade.git" "TheoBrigitte__freqtrade" || echo "FAILED TheoBrigitte/freqtrade"
cp "TheoBrigitte__freqtrade/strategies/BinHV45/BinHV45_stash.py" "$PICKED/TheoBrigitte__freqtrade__strategies__BinHV45__BinHV45_stash.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/1h/AdxSmas.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__1h__AdxSmas.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/1h/AwesomeMacd.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__1h__AwesomeMacd.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/1h/BbandRsi.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__1h__BbandRsi.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/MACDStrategy/MACDStrategy_crossed.py" "$PICKED/TheoBrigitte__freqtrade__strategies__MACDStrategy__MACDStrategy_crossed.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/MultiRSI.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__MultiRSI.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/freqtrade-strategies-that-work/RSIDirectionalWithTrend.py" "$PICKED/TheoBrigitte__freqtrade__strategies__freqtrade-strategies-that-work__RSIDirectionalWithTrend.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/1h/ADXMomentum.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__1h__ADXMomentum.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/1h/Freqtrade_backtest_validation_freqtrade1.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__1h__Freqtrade_backtest_validation_freqtrade1.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/1h/TechnicalExampleStrategy.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__1h__TechnicalExampleStrategy.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/rsiqui/Rsiqui.py" "$PICKED/TheoBrigitte__freqtrade__strategies__rsiqui__Rsiqui.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/freqtrade-strategies-that-work/EMAPriceCrossoverWithThreshold.py" "$PICKED/TheoBrigitte__freqtrade__strategies__freqtrade-strategies-that-work__EMAPriceCrossoverWithThreshold.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/rsiqui/Rsiqui_protections.py" "$PICKED/TheoBrigitte__freqtrade__strategies__rsiqui__Rsiqui_protections.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/freqtrade-strategies-that-work/DoubleEMACrossoverWithTrend.py" "$PICKED/TheoBrigitte__freqtrade__strategies__freqtrade-strategies-that-work__DoubleEMACrossoverWithTrend.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/freqtrade-strategies/BreakEven.py" "$PICKED/TheoBrigitte__freqtrade__strategies__freqtrade-strategies__BreakEven.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/berlinguyinca/1h/DoesNothingStrategy.py" "$PICKED/TheoBrigitte__freqtrade__strategies__berlinguyinca__1h__DoesNothingStrategy.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/momentum/momentum.py" "$PICKED/TheoBrigitte__freqtrade__strategies__momentum__momentum.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/momentum/momentum_long.py" "$PICKED/TheoBrigitte__freqtrade__strategies__momentum__momentum_long.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/BinHV45/BinHV45_kanaxe.py" "$PICKED/TheoBrigitte__freqtrade__strategies__BinHV45__BinHV45_kanaxe.py" 2>/dev/null || true
cp "TheoBrigitte__freqtrade/strategies/moon/ToTheMoon.py" "$PICKED/TheoBrigitte__freqtrade__strategies__moon__ToTheMoon.py" 2>/dev/null || true
[ -d "Thirdman333__ft_userdata" ] || git clone --depth 1 "https://github.com/Thirdman333/ft_userdata.git" "Thirdman333__ft_userdata" || echo "FAILED Thirdman333/ft_userdata"
cp "Thirdman333__ft_userdata/user_data/strategies/NostalgiaForInfinityX.py" "$PICKED/Thirdman333__ft_userdata__user_data__strategies__NostalgiaForInfinityX.py" 2>/dev/null || true
[ -d "TomtomEh__freqtrade-stuffs" ] || git clone --depth 1 "https://github.com/TomtomEh/freqtrade-stuffs.git" "TomtomEh__freqtrade-stuffs" || echo "FAILED TomtomEh/freqtrade-stuffs"
cp "TomtomEh__freqtrade-stuffs/user_data/strategies/OBOnly.py" "$PICKED/TomtomEh__freqtrade-stuffs__user_data__strategies__OBOnly.py" 2>/dev/null || true
cp "TomtomEh__freqtrade-stuffs/user_data/strategies/OBOnlyWSv2_volume.py" "$PICKED/TomtomEh__freqtrade-stuffs__user_data__strategies__OBOnlyWSv2_volume.py" 2>/dev/null || true
cp "TomtomEh__freqtrade-stuffs/user_data/strategies/OBOnlyWSnext.py" "$PICKED/TomtomEh__freqtrade-stuffs__user_data__strategies__OBOnlyWSnext.py" 2>/dev/null || true
[ -d "TomtomEh__freqtrade-websocket" ] || git clone --depth 1 "https://github.com/TomtomEh/freqtrade-websocket.git" "TomtomEh__freqtrade-websocket" || echo "FAILED TomtomEh/freqtrade-websocket"
cp "TomtomEh__freqtrade-websocket/user_data/strategies/BinanceStream.py" "$PICKED/TomtomEh__freqtrade-websocket__user_data__strategies__BinanceStream.py" 2>/dev/null || true
[ -d "TreborNamor__freqtrade_strategies" ] || git clone --depth 1 "https://github.com/TreborNamor/freqtrade_strategies.git" "TreborNamor__freqtrade_strategies" || echo "FAILED TreborNamor/freqtrade_strategies"
cp "TreborNamor__freqtrade_strategies/strategies/Bandtastic.py" "$PICKED/TreborNamor__freqtrade_strategies__strategies__Bandtastic.py" 2>/dev/null || true
cp "TreborNamor__freqtrade_strategies/strategies/Trend_Strength_Directional.py" "$PICKED/TreborNamor__freqtrade_strategies__strategies__Trend_Strength_Directional.py" 2>/dev/null || true
cp "TreborNamor__freqtrade_strategies/strategies/bbrsi.py" "$PICKED/TreborNamor__freqtrade_strategies__strategies__bbrsi.py" 2>/dev/null || true
cp "TreborNamor__freqtrade_strategies/strategies/macd_recovery.py" "$PICKED/TreborNamor__freqtrade_strategies__strategies__macd_recovery.py" 2>/dev/null || true
cp "TreborNamor__freqtrade_strategies/strategies/adx_strategy.py" "$PICKED/TreborNamor__freqtrade_strategies__strategies__adx_strategy.py" 2>/dev/null || true
[ -d "TrickBaker__freqtrade-repos" ] || git clone --depth 1 "https://github.com/TrickBaker/freqtrade-repos.git" "TrickBaker__freqtrade-repos" || echo "FAILED TrickBaker/freqtrade-repos"
cp "TrickBaker__freqtrade-repos/user_data/strategies/ReinforcedSmoothScalp.py" "$PICKED/TrickBaker__freqtrade-repos__user_data__strategies__ReinforcedSmoothScalp.py" 2>/dev/null || true
cp "TrickBaker__freqtrade-repos/user_data/strategies/FreqaiExampleStrategy.py" "$PICKED/TrickBaker__freqtrade-repos__user_data__strategies__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "TrickBaker__freqtrade-repos/user_data/strategies/ReinforcedQuickie.py" "$PICKED/TrickBaker__freqtrade-repos__user_data__strategies__ReinforcedQuickie.py" 2>/dev/null || true
cp "TrickBaker__freqtrade-repos/user_data/strategies/Simple.py" "$PICKED/TrickBaker__freqtrade-repos__user_data__strategies__Simple.py" 2>/dev/null || true
cp "TrickBaker__freqtrade-repos/user_data/strategies/DevilStrategy.py" "$PICKED/TrickBaker__freqtrade-repos__user_data__strategies__DevilStrategy.py" 2>/dev/null || true
[ -d "WKoniczynski__freqtrade_bot" ] || git clone --depth 1 "https://github.com/WKoniczynski/freqtrade_bot.git" "WKoniczynski__freqtrade_bot" || echo "FAILED WKoniczynski/freqtrade_bot"
cp "WKoniczynski__freqtrade_bot/user_data/strategies/swing_high_to_sky.py" "$PICKED/WKoniczynski__freqtrade_bot__user_data__strategies__swing_high_to_sky.py" 2>/dev/null || true
cp "WKoniczynski__freqtrade_bot/user_data/strategies/ma_crossover_strategy.py" "$PICKED/WKoniczynski__freqtrade_bot__user_data__strategies__ma_crossover_strategy.py" 2>/dev/null || true
cp "WKoniczynski__freqtrade_bot/user_data/strategies/rsi_strategy.py" "$PICKED/WKoniczynski__freqtrade_bot__user_data__strategies__rsi_strategy.py" 2>/dev/null || true
cp "WKoniczynski__freqtrade_bot/user_data/strategies/strategy001.py" "$PICKED/WKoniczynski__freqtrade_bot__user_data__strategies__strategy001.py" 2>/dev/null || true
cp "WKoniczynski__freqtrade_bot/user_data/strategies/bollinger_band_strategy.py" "$PICKED/WKoniczynski__freqtrade_bot__user_data__strategies__bollinger_band_strategy.py" 2>/dev/null || true
[ -d "WaritDev__freqtrade-data-driven" ] || git clone --depth 1 "https://github.com/WaritDev/freqtrade-data-driven.git" "WaritDev__freqtrade-data-driven" || echo "FAILED WaritDev/freqtrade-data-driven"
cp "WaritDev__freqtrade-data-driven/user_data/strategies/long_zigzag_strategy_optimize.py" "$PICKED/WaritDev__freqtrade-data-driven__user_data__strategies__long_zigzag_strategy_optimize.py" 2>/dev/null || true
cp "WaritDev__freqtrade-data-driven/user_data/strategies/long_zigzag_strategy.py" "$PICKED/WaritDev__freqtrade-data-driven__user_data__strategies__long_zigzag_strategy.py" 2>/dev/null || true
[ -d "abhi1010__backtrader-strategies-compendium" ] || git clone --depth 1 "https://github.com/abhi1010/backtrader-strategies-compendium.git" "abhi1010__backtrader-strategies-compendium" || echo "FAILED abhi1010/backtrader-strategies-compendium"
cp "abhi1010__backtrader-strategies-compendium/strategies/Obelisk_Ichimoku_ZEMA_v1.py" "$PICKED/abhi1010__backtrader-strategies-compendium__strategies__Obelisk_Ichimoku_ZEMA_v1.py" 2>/dev/null || true
[ -d "abydongroup__abydon-strategies" ] || git clone --depth 1 "https://github.com/abydongroup/abydon-strategies.git" "abydongroup__abydon-strategies" || echo "FAILED abydongroup/abydon-strategies"
cp "abydongroup__abydon-strategies/abydon-wbtc-ver1.0.py" "$PICKED/abydongroup__abydon-strategies__abydon-wbtc-ver1.0.py" 2>/dev/null || true
cp "abydongroup__abydon-strategies/abydon-keltner.py" "$PICKED/abydongroup__abydon-strategies__abydon-keltner.py" 2>/dev/null || true
cp "abydongroup__abydon-strategies/abydon-macd.py" "$PICKED/abydongroup__abydon-strategies__abydon-macd.py" 2>/dev/null || true
[ -d "adevrent__freqtrade_custom_strats" ] || git clone --depth 1 "https://github.com/adevrent/freqtrade_custom_strats.git" "adevrent__freqtrade_custom_strats" || echo "FAILED adevrent/freqtrade_custom_strats"
cp "adevrent__freqtrade_custom_strats/strats/pandaspivotsstable.py" "$PICKED/adevrent__freqtrade_custom_strats__strats__pandaspivotsstable.py" 2>/dev/null || true
cp "adevrent__freqtrade_custom_strats/strats/knifecatcher.py" "$PICKED/adevrent__freqtrade_custom_strats__strats__knifecatcher.py" 2>/dev/null || true
cp "adevrent__freqtrade_custom_strats/strats/knifecatcherstable.py" "$PICKED/adevrent__freqtrade_custom_strats__strats__knifecatcherstable.py" 2>/dev/null || true
cp "adevrent__freqtrade_custom_strats/strats/pandaspivots.py" "$PICKED/adevrent__freqtrade_custom_strats__strats__pandaspivots.py" 2>/dev/null || true
cp "adevrent__freqtrade_custom_strats/strats/trendfollow.py" "$PICKED/adevrent__freqtrade_custom_strats__strats__trendfollow.py" 2>/dev/null || true
cp "adevrent__freqtrade_custom_strats/strats/wavetrend.py" "$PICKED/adevrent__freqtrade_custom_strats__strats__wavetrend.py" 2>/dev/null || true
cp "adevrent__freqtrade_custom_strats/strats/argrelextrema.py" "$PICKED/adevrent__freqtrade_custom_strats__strats__argrelextrema.py" 2>/dev/null || true
[ -d "adrmarabuco__projeto-deeplearning-2024.2" ] || git clone --depth 1 "https://github.com/adrmarabuco/projeto-deeplearning-2024.2.git" "adrmarabuco__projeto-deeplearning-2024.2" || echo "FAILED adrmarabuco/projeto-deeplearning-2024.2"
cp "adrmarabuco__projeto-deeplearning-2024.2/lab/user_data/strategies/DoubleMARLStrategy.py" "$PICKED/adrmarabuco__projeto-deeplearning-2024.2__lab__user_data__strategies__DoubleMARLStrategy.py" 2>/dev/null || true
cp "adrmarabuco__projeto-deeplearning-2024.2/lab/user_data/strategies/ChronosRLStrategy.py" "$PICKED/adrmarabuco__projeto-deeplearning-2024.2__lab__user_data__strategies__ChronosRLStrategy.py" 2>/dev/null || true
cp "adrmarabuco__projeto-deeplearning-2024.2/lab/user_data/strategies/MABBStrategy.py" "$PICKED/adrmarabuco__projeto-deeplearning-2024.2__lab__user_data__strategies__MABBStrategy.py" 2>/dev/null || true
cp "adrmarabuco__projeto-deeplearning-2024.2/lab/user_data/strategies/DoubleMAStrategy.py" "$PICKED/adrmarabuco__projeto-deeplearning-2024.2__lab__user_data__strategies__DoubleMAStrategy.py" 2>/dev/null || true
cp "adrmarabuco__projeto-deeplearning-2024.2/lab/user_data/strategies/BHStrategy.py" "$PICKED/adrmarabuco__projeto-deeplearning-2024.2__lab__user_data__strategies__BHStrategy.py" 2>/dev/null || true
cp "adrmarabuco__projeto-deeplearning-2024.2/lab/user_data/strategies/RandomAgentStrategy.py" "$PICKED/adrmarabuco__projeto-deeplearning-2024.2__lab__user_data__strategies__RandomAgentStrategy.py" 2>/dev/null || true
[ -d "aidinstinct__kthulutrade" ] || git clone --depth 1 "https://github.com/aidinstinct/kthulutrade.git" "aidinstinct__kthulutrade" || echo "FAILED aidinstinct/kthulutrade"
cp "aidinstinct__kthulutrade/user_data/strategies/Solipsis_v5.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Solipsis_v5.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/heraclesDOGEBTCBULL.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__heraclesDOGEBTCBULL.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/heraclesBTCBULL.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__heraclesBTCBULL.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/Heracles.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Heracles.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/Hacklemost.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Hacklemost.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/Cluckie.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Cluckie.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/KAMACCIRSI.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__KAMACCIRSI.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/Lateralus.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Lateralus.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/KamaRsi2.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__KamaRsi2.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/Ichis.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Ichis.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/FisherHull.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__FisherHull.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/BinHV45.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__BinHV45.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/HacklemoreX.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__HacklemoreX.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/mabStra.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__mabStra.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/plasma_cutter.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__plasma_cutter.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/Enchilada.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Enchilada.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/GodStra.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__GodStra.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/freqtrade/strategy/interface.py" "$PICKED/aidinstinct__kthulutrade__freqtrade__strategy__interface.py" 2>/dev/null || true
cp "aidinstinct__kthulutrade/user_data/strategies/Infinite_ROI.py" "$PICKED/aidinstinct__kthulutrade__user_data__strategies__Infinite_ROI.py" 2>/dev/null || true
[ -d "alisalavati__freq" ] || git clone --depth 1 "https://github.com/alisalavati/freq.git" "alisalavati__freq" || echo "FAILED alisalavati/freq"
cp "alisalavati__freq/user_data/strategies/futures/FReinforcedStrategy.py" "$PICKED/alisalavati__freq__user_data__strategies__futures__FReinforcedStrategy.py" 2>/dev/null || true
cp "alisalavati__freq/user_data/strategies/futures/FAdxSmaStrategy.py" "$PICKED/alisalavati__freq__user_data__strategies__futures__FAdxSmaStrategy.py" 2>/dev/null || true
cp "alisalavati__freq/user_data/strategies/Strategy001_custom_exit.py" "$PICKED/alisalavati__freq__user_data__strategies__Strategy001_custom_exit.py" 2>/dev/null || true
cp "alisalavati__freq/user_data/strategies/futures/TrendFollowingStrategy.py" "$PICKED/alisalavati__freq__user_data__strategies__futures__TrendFollowingStrategy.py" 2>/dev/null || true
cp "alisalavati__freq/user_data/strategies/Strategy001.py" "$PICKED/alisalavati__freq__user_data__strategies__Strategy001.py" 2>/dev/null || true
[ -d "anakein__beastbotXB" ] || git clone --depth 1 "https://github.com/anakein/beastbotXB.git" "anakein__beastbotXB" || echo "FAILED anakein/beastbotXB"
cp "anakein__beastbotXB/working/NWEv6_new.py" "$PICKED/anakein__beastbotXB__working__NWEv6_new.py" 2>/dev/null || true
cp "anakein__beastbotXB/working/NWEv6.py" "$PICKED/anakein__beastbotXB__working__NWEv6.py" 2>/dev/null || true
[ -d "angrywatermelon69__Strato" ] || git clone --depth 1 "https://github.com/angrywatermelon69/Strato.git" "angrywatermelon69__Strato" || echo "FAILED angrywatermelon69/Strato"
cp "angrywatermelon69__Strato/strato.py" "$PICKED/angrywatermelon69__Strato__strato.py" 2>/dev/null || true
cp "angrywatermelon69__Strato/hyperstrato.py" "$PICKED/angrywatermelon69__Strato__hyperstrato.py" 2>/dev/null || true
[ -d "astrafeng__CryptoQuantX" ] || git clone --depth 1 "https://github.com/astrafeng/CryptoQuantX.git" "astrafeng__CryptoQuantX" || echo "FAILED astrafeng/CryptoQuantX"
cp "astrafeng__CryptoQuantX/BreakoutCatcher/Break1h.py" "$PICKED/astrafeng__CryptoQuantX__BreakoutCatcher__Break1h.py" 2>/dev/null || true
cp "astrafeng__CryptoQuantX/TrendCatcher/TrendCatcher.py" "$PICKED/astrafeng__CryptoQuantX__TrendCatcher__TrendCatcher.py" 2>/dev/null || true
[ -d "baxr6__BTCGate" ] || git clone --depth 1 "https://github.com/baxr6/BTCGate.git" "baxr6__BTCGate" || echo "FAILED baxr6/BTCGate"
cp "baxr6__BTCGate/user_data/strategies/BTCGateMonitor.py" "$PICKED/baxr6__BTCGate__user_data__strategies__BTCGateMonitor.py" 2>/dev/null || true
[ -d "beatyman__freqtradeX" ] || git clone --depth 1 "https://github.com/beatyman/freqtradeX.git" "beatyman__freqtradeX" || echo "FAILED beatyman/freqtradeX"
cp "beatyman__freqtradeX/user_data/strategies/ChanStructStrategy.py" "$PICKED/beatyman__freqtradeX__user_data__strategies__ChanStructStrategy.py" 2>/dev/null || true
[ -d "belugaming__freqtrade-fast" ] || git clone --depth 1 "https://github.com/belugaming/freqtrade-fast.git" "belugaming__freqtrade-fast" || echo "FAILED belugaming/freqtrade-fast"
cp "belugaming__freqtrade-fast/FastMACDMemeStrategy.py" "$PICKED/belugaming__freqtrade-fast__FastMACDMemeStrategy.py" 2>/dev/null || true
[ -d "bleriot14__strategyies" ] || git clone --depth 1 "https://github.com/bleriot14/strategyies.git" "bleriot14__strategyies" || echo "FAILED bleriot14/strategyies"
cp "bleriot14__strategyies/sma_rsi_atr.py" "$PICKED/bleriot14__strategyies__sma_rsi_atr.py" 2>/dev/null || true
[ -d "bleriot14__tolga_dema" ] || git clone --depth 1 "https://github.com/bleriot14/tolga_dema.git" "bleriot14__tolga_dema" || echo "FAILED bleriot14/tolga_dema"
cp "bleriot14__tolga_dema/ft_userdata/user_data/strategies/dema.py" "$PICKED/bleriot14__tolga_dema__ft_userdata__user_data__strategies__dema.py" 2>/dev/null || true
[ -d "botum__sure-indicator" ] || git clone --depth 1 "https://github.com/botum/sure-indicator.git" "botum__sure-indicator" || echo "FAILED botum/sure-indicator"
cp "botum__sure-indicator/user_data/strategies/sure001.py" "$PICKED/botum__sure-indicator__user_data__strategies__sure001.py" 2>/dev/null || true
[ -d "botum__trendline-indicator" ] || git clone --depth 1 "https://github.com/botum/trendline-indicator.git" "botum__trendline-indicator" || echo "FAILED botum/trendline-indicator"
cp "botum__trendline-indicator/user_data/strategies/trendOHCL001.py" "$PICKED/botum__trendline-indicator__user_data__strategies__trendOHCL001.py" 2>/dev/null || true
cp "botum__trendline-indicator/user_data/strategies/trend001.py" "$PICKED/botum__trendline-indicator__user_data__strategies__trend001.py" 2>/dev/null || true
[ -d "buildermaleon__crypto-bots" ] || git clone --depth 1 "https://github.com/buildermaleon/crypto-bots.git" "buildermaleon__crypto-bots" || echo "FAILED buildermaleon/crypto-bots"
cp "buildermaleon__crypto-bots/freqtrade/user_data/strategies/DefaultStrategy.py" "$PICKED/buildermaleon__crypto-bots__freqtrade__user_data__strategies__DefaultStrategy.py" 2>/dev/null || true
[ -d "butmocks__forFun" ] || git clone --depth 1 "https://github.com/butmocks/forFun.git" "butmocks__forFun" || echo "FAILED butmocks/forFun"
cp "butmocks__forFun/Diamond.py" "$PICKED/butmocks__forFun__Diamond.py" 2>/dev/null || true
[ -d "butmocks__react2" ] || git clone --depth 1 "https://github.com/butmocks/react2.git" "butmocks__react2" || echo "FAILED butmocks/react2"
cp "butmocks__react2/Bot/bot9/src/testFiles/Diamond.py" "$PICKED/butmocks__react2__Bot__bot9__src__testFiles__Diamond.py" 2>/dev/null || true
[ -d "cadilhe__freqtrade_2020_tcc" ] || git clone --depth 1 "https://github.com/cadilhe/freqtrade_2020_tcc.git" "cadilhe__freqtrade_2020_tcc" || echo "FAILED cadilhe/freqtrade_2020_tcc"
cp "cadilhe__freqtrade_2020_tcc/user_data/strategies/berlinguyinca/DoesNothingStrategy.py" "$PICKED/cadilhe__freqtrade_2020_tcc__user_data__strategies__berlinguyinca__DoesNothingStrategy.py" 2>/dev/null || true
[ -d "catman77__algotrade_strategies" ] || git clone --depth 1 "https://github.com/catman77/algotrade_strategies.git" "catman77__algotrade_strategies" || echo "FAILED catman77/algotrade_strategies"
cp "catman77__algotrade_strategies/archieved/UTWithSTCStrategy.py" "$PICKED/catman77__algotrade_strategies__archieved__UTWithSTCStrategy.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/archieved/knn_strategy.py" "$PICKED/catman77__algotrade_strategies__archieved__knn_strategy.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/archieved/UT_BOT_Strategy.py" "$PICKED/catman77__algotrade_strategies__archieved__UT_BOT_Strategy.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/ai_powered_scalping_strategy_v1.py" "$PICKED/catman77__algotrade_strategies__ai_powered_scalping_strategy_v1.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/archieved/scalping_strategy.py" "$PICKED/catman77__algotrade_strategies__archieved__scalping_strategy.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/archieved/FadxSmaStrategy.py" "$PICKED/catman77__algotrade_strategies__archieved__FadxSmaStrategy.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/archieved/SVMStrategy.py" "$PICKED/catman77__algotrade_strategies__archieved__SVMStrategy.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/archieved/ut_strategy.py" "$PICKED/catman77__algotrade_strategies__archieved__ut_strategy.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/archieved/VolatilitySystem.py" "$PICKED/catman77__algotrade_strategies__archieved__VolatilitySystem.py" 2>/dev/null || true
cp "catman77__algotrade_strategies/lorentizen_classification_strategy.py" "$PICKED/catman77__algotrade_strategies__lorentizen_classification_strategy.py" 2>/dev/null || true
[ -d "ccaadaro__RL_Trading" ] || git clone --depth 1 "https://github.com/ccaadaro/RL_Trading.git" "ccaadaro__RL_Trading" || echo "FAILED ccaadaro/RL_Trading"
cp "ccaadaro__RL_Trading/InstitutionalDollarStrategy.py" "$PICKED/ccaadaro__RL_Trading__InstitutionalDollarStrategy.py" 2>/dev/null || true
[ -d "ch99q__freqtrade_dataset" ] || git clone --depth 1 "https://github.com/ch99q/freqtrade_dataset.git" "ch99q__freqtrade_dataset" || echo "FAILED ch99q/freqtrade_dataset"
cp "ch99q__freqtrade_dataset/user_data/strategies/strategy.py" "$PICKED/ch99q__freqtrade_dataset__user_data__strategies__strategy.py" 2>/dev/null || true
cp "ch99q__freqtrade_dataset/user_data/strategies/DoesNothing.py" "$PICKED/ch99q__freqtrade_dataset__user_data__strategies__DoesNothing.py" 2>/dev/null || true
[ -d "ckelsel__freqtrade_result" ] || git clone --depth 1 "https://github.com/ckelsel/freqtrade_result.git" "ckelsel__freqtrade_result" || echo "FAILED ckelsel/freqtrade_result"
cp "ckelsel__freqtrade_result/strategies/GptStrategy.py" "$PICKED/ckelsel__freqtrade_result__strategies__GptStrategy.py" 2>/dev/null || true
cp "ckelsel__freqtrade_result/strategies/my_strategy.py" "$PICKED/ckelsel__freqtrade_result__strategies__my_strategy.py" 2>/dev/null || true
cp "ckelsel__freqtrade_result/strategies/big_amount.py" "$PICKED/ckelsel__freqtrade_result__strategies__big_amount.py" 2>/dev/null || true
cp "ckelsel__freqtrade_result/strategies/ma8.py" "$PICKED/ckelsel__freqtrade_result__strategies__ma8.py" 2>/dev/null || true
cp "ckelsel__freqtrade_result/strategies/ma_roi.py" "$PICKED/ckelsel__freqtrade_result__strategies__ma_roi.py" 2>/dev/null || true
cp "ckelsel__freqtrade_result/strategies/sm_ema_4h.py" "$PICKED/ckelsel__freqtrade_result__strategies__sm_ema_4h.py" 2>/dev/null || true
cp "ckelsel__freqtrade_result/strategies/CustomStrategy.py" "$PICKED/ckelsel__freqtrade_result__strategies__CustomStrategy.py" 2>/dev/null || true
[ -d "clutch70__freqtrade_public" ] || git clone --depth 1 "https://github.com/clutch70/freqtrade_public.git" "clutch70__freqtrade_public" || echo "FAILED clutch70/freqtrade_public"
cp "clutch70__freqtrade_public/strats/smart_money_strategy.py" "$PICKED/clutch70__freqtrade_public__strats__smart_money_strategy.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/Pineapple.py" "$PICKED/clutch70__freqtrade_public__strats__Pineapple.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/Diamond.py" "$PICKED/clutch70__freqtrade_public__strats__Diamond.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/MultiMa.py" "$PICKED/clutch70__freqtrade_public__strats__MultiMa.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/Apollo11.py" "$PICKED/clutch70__freqtrade_public__strats__Apollo11.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/Saturn5.py" "$PICKED/clutch70__freqtrade_public__strats__Saturn5.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/HourBasedStrategy.py" "$PICKED/clutch70__freqtrade_public__strats__HourBasedStrategy.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/NostalgiaForInfinityX.py" "$PICKED/clutch70__freqtrade_public__strats__NostalgiaForInfinityX.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/AwesomeMacd.py" "$PICKED/clutch70__freqtrade_public__strats__AwesomeMacd.py" 2>/dev/null || true
cp "clutch70__freqtrade_public/strats/BreakEven.py" "$PICKED/clutch70__freqtrade_public__strats__BreakEven.py" 2>/dev/null || true
[ -d "codebytelabs__KineticEmpire" ] || git clone --depth 1 "https://github.com/codebytelabs/KineticEmpire.git" "codebytelabs__KineticEmpire" || echo "FAILED codebytelabs/KineticEmpire"
cp "codebytelabs__KineticEmpire/src/kinetic_empire/strategy/kinetic_empire.py" "$PICKED/codebytelabs__KineticEmpire__src__kinetic_empire__strategy__kinetic_empire.py" 2>/dev/null || true
[ -d "codemasterlike__freqtrade" ] || git clone --depth 1 "https://github.com/codemasterlike/freqtrade.git" "codemasterlike__freqtrade" || echo "FAILED codemasterlike/freqtrade"
cp "codemasterlike__freqtrade/freqtrade/strategy/default_strategy.py" "$PICKED/codemasterlike__freqtrade__freqtrade__strategy__default_strategy.py" 2>/dev/null || true
cp "codemasterlike__freqtrade/freqtrade/strategy/interface.py" "$PICKED/codemasterlike__freqtrade__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "coffeecloudgit__freqai-strategies" ] || git clone --depth 1 "https://github.com/coffeecloudgit/freqai-strategies.git" "coffeecloudgit__freqai-strategies" || echo "FAILED coffeecloudgit/freqai-strategies"
cp "coffeecloudgit__freqai-strategies/quickadapter/user_data/strategies/QuickAdapterV3.py" "$PICKED/coffeecloudgit__freqai-strategies__quickadapter__user_data__strategies__QuickAdapterV3.py" 2>/dev/null || true
cp "coffeecloudgit__freqai-strategies/ReforceXY/user_data/strategies/RLAgentStrategy.py" "$PICKED/coffeecloudgit__freqai-strategies__ReforceXY__user_data__strategies__RLAgentStrategy.py" 2>/dev/null || true
[ -d "coin-trade__strat_DavF27" ] || git clone --depth 1 "https://github.com/coin-trade/strat_DavF27.git" "coin-trade__strat_DavF27" || echo "FAILED coin-trade/strat_DavF27"
cp "coin-trade__strat_DavF27/MacheteV8b.py" "$PICKED/coin-trade__strat_DavF27__MacheteV8b.py" 2>/dev/null || true
cp "coin-trade__strat_DavF27/IchisV1.py" "$PICKED/coin-trade__strat_DavF27__IchisV1.py" 2>/dev/null || true
[ -d "cyberjunky__AI-Agent-Trading-System" ] || git clone --depth 1 "https://github.com/cyberjunky/AI-Agent-Trading-System.git" "cyberjunky__AI-Agent-Trading-System" || echo "FAILED cyberjunky/AI-Agent-Trading-System"
cp "cyberjunky__AI-Agent-Trading-System/strategies/AIAgentTradingStrategy_MultiTimeframe.py" "$PICKED/cyberjunky__AI-Agent-Trading-System__strategies__AIAgentTradingStrategy_MultiTimeframe.py" 2>/dev/null || true
[ -d "cyberjunky__Bot-Trading" ] || git clone --depth 1 "https://github.com/cyberjunky/Bot-Trading.git" "cyberjunky__Bot-Trading" || echo "FAILED cyberjunky/Bot-Trading"
cp "cyberjunky__Bot-Trading/user_data/strategies/LiquidationHunterFreq.py" "$PICKED/cyberjunky__Bot-Trading__user_data__strategies__LiquidationHunterFreq.py" 2>/dev/null || true
[ -d "cyberjunky__DUO-AI-TradingBot" ] || git clone --depth 1 "https://github.com/cyberjunky/DUO-AI-TradingBot.git" "cyberjunky__DUO-AI-TradingBot" || echo "FAILED cyberjunky/DUO-AI-TradingBot"
cp "cyberjunky__DUO-AI-TradingBot/ft_userdata/user_data/strategies/DUOAI_Strategy.py" "$PICKED/cyberjunky__DUO-AI-TradingBot__ft_userdata__user_data__strategies__DUOAI_Strategy.py" 2>/dev/null || true
[ -d "cyberjunky__ares-trading-system" ] || git clone --depth 1 "https://github.com/cyberjunky/ares-trading-system.git" "cyberjunky__ares-trading-system" || echo "FAILED cyberjunky/ares-trading-system"
cp "cyberjunky__ares-trading-system/ares/strategies/AresAIStrategy.py" "$PICKED/cyberjunky__ares-trading-system__ares__strategies__AresAIStrategy.py" 2>/dev/null || true
[ -d "cyberjunky__freqtrade-cyber-bots" ] || git clone --depth 1 "https://github.com/cyberjunky/freqtrade-cyber-bots.git" "cyberjunky__freqtrade-cyber-bots" || echo "FAILED cyberjunky/freqtrade-cyber-bots"
cp "cyberjunky__freqtrade-cyber-bots/base_strategy.py" "$PICKED/cyberjunky__freqtrade-cyber-bots__base_strategy.py" 2>/dev/null || true
[ -d "cyberjunky__freqtrade-strategies" ] || git clone --depth 1 "https://github.com/cyberjunky/freqtrade-strategies.git" "cyberjunky__freqtrade-strategies" || echo "FAILED cyberjunky/freqtrade-strategies"
cp "cyberjunky__freqtrade-strategies/user_data/strategies/MostOfAll.py" "$PICKED/cyberjunky__freqtrade-strategies__user_data__strategies__MostOfAll.py" 2>/dev/null || true
cp "cyberjunky__freqtrade-strategies/user_data/strategies/SeeYouLaterTSL.py" "$PICKED/cyberjunky__freqtrade-strategies__user_data__strategies__SeeYouLaterTSL.py" 2>/dev/null || true
cp "cyberjunky__freqtrade-strategies/user_data/strategies/SeeYouLater.py" "$PICKED/cyberjunky__freqtrade-strategies__user_data__strategies__SeeYouLater.py" 2>/dev/null || true
[ -d "cyberjunky__freqtrade_strategy" ] || git clone --depth 1 "https://github.com/cyberjunky/freqtrade_strategy.git" "cyberjunky__freqtrade_strategy" || echo "FAILED cyberjunky/freqtrade_strategy"
cp "cyberjunky__freqtrade_strategy/strategies/E0V1E.py" "$PICKED/cyberjunky__freqtrade_strategy__strategies__E0V1E.py" 2>/dev/null || true
cp "cyberjunky__freqtrade_strategy/strategies/NostalgiaForInfinityX4.py" "$PICKED/cyberjunky__freqtrade_strategy__strategies__NostalgiaForInfinityX4.py" 2>/dev/null || true
cp "cyberjunky__freqtrade_strategy/strategies/BigTrader.py" "$PICKED/cyberjunky__freqtrade_strategy__strategies__BigTrader.py" 2>/dev/null || true
[ -d "danialmor__VERTEX" ] || git clone --depth 1 "https://github.com/danialmor/VERTEX.git" "danialmor__VERTEX" || echo "FAILED danialmor/VERTEX"
cp "danialmor__VERTEX/trading/freqtrade/freqtrade/templates/FreqaiExampleHybridStrategy.py" "$PICKED/danialmor__VERTEX__trading__freqtrade__freqtrade__templates__FreqaiExampleHybridStrategy.py" 2>/dev/null || true
cp "danialmor__VERTEX/trading/freqtrade/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/danialmor__VERTEX__trading__freqtrade__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "danialmor__VERTEX/trading/freqtrade/freqtrade/strategy/interface.py" "$PICKED/danialmor__VERTEX__trading__freqtrade__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "darkvolg__Trading" ] || git clone --depth 1 "https://github.com/darkvolg/Trading.git" "darkvolg__Trading" || echo "FAILED darkvolg/Trading"
cp "darkvolg__Trading/FreqtradeBot/user_data/strategies/TrendRiderStrategy.py" "$PICKED/darkvolg__Trading__FreqtradeBot__user_data__strategies__TrendRiderStrategy.py" 2>/dev/null || true
cp "darkvolg__Trading/FreqtradeBot/user_data/strategies/TrendRiderStrategy_public.py" "$PICKED/darkvolg__Trading__FreqtradeBot__user_data__strategies__TrendRiderStrategy_public.py" 2>/dev/null || true
cp "darkvolg__Trading/FreqtradeBot/user_data/strategies/SupertrendStrategy.py" "$PICKED/darkvolg__Trading__FreqtradeBot__user_data__strategies__SupertrendStrategy.py" 2>/dev/null || true
[ -d "darkvolg__trendrider-strategy" ] || git clone --depth 1 "https://github.com/darkvolg/trendrider-strategy.git" "darkvolg__trendrider-strategy" || echo "FAILED darkvolg/trendrider-strategy"
cp "darkvolg__trendrider-strategy/TrendRiderStrategy.py" "$PICKED/darkvolg__trendrider-strategy__TrendRiderStrategy.py" 2>/dev/null || true
[ -d "denny8023__Freqtrade-MiMo-strategy" ] || git clone --depth 1 "https://github.com/denny8023/Freqtrade-MiMo-strategy.git" "denny8023__Freqtrade-MiMo-strategy" || echo "FAILED denny8023/Freqtrade-MiMo-strategy"
cp "denny8023__Freqtrade-MiMo-strategy/strategies/MiMoStrategy.py" "$PICKED/denny8023__Freqtrade-MiMo-strategy__strategies__MiMoStrategy.py" 2>/dev/null || true
cp "denny8023__Freqtrade-MiMo-strategy/strategies/MiMoStrategyBaseline.py" "$PICKED/denny8023__Freqtrade-MiMo-strategy__strategies__MiMoStrategyBaseline.py" 2>/dev/null || true
cp "denny8023__Freqtrade-MiMo-strategy/strategies/MiMoStrategyAI.py" "$PICKED/denny8023__Freqtrade-MiMo-strategy__strategies__MiMoStrategyAI.py" 2>/dev/null || true
[ -d "derek-walter__GCT" ] || git clone --depth 1 "https://github.com/derek-walter/GCT.git" "derek-walter__GCT" || echo "FAILED derek-walter/GCT"
cp "derek-walter__GCT/freqtrade/optimize/default_hyperopt.py" "$PICKED/derek-walter__GCT__freqtrade__optimize__default_hyperopt.py" 2>/dev/null || true
cp "derek-walter__GCT/freqtrade/strategy/interface.py" "$PICKED/derek-walter__GCT__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "devknowscode__freqtrade-strategies" ] || git clone --depth 1 "https://github.com/devknowscode/freqtrade-strategies.git" "devknowscode__freqtrade-strategies" || echo "FAILED devknowscode/freqtrade-strategies"
cp "devknowscode__freqtrade-strategies/user_data/strategies/NOTankAi_15.py" "$PICKED/devknowscode__freqtrade-strategies__user_data__strategies__NOTankAi_15.py" 2>/dev/null || true
cp "devknowscode__freqtrade-strategies/user_data/strategies/PlottingStrategy.py" "$PICKED/devknowscode__freqtrade-strategies__user_data__strategies__PlottingStrategy.py" 2>/dev/null || true
cp "devknowscode__freqtrade-strategies/user_data/strategies/StarterStrategy.py" "$PICKED/devknowscode__freqtrade-strategies__user_data__strategies__StarterStrategy.py" 2>/dev/null || true
cp "devknowscode__freqtrade-strategies/user_data/strategies/GPTScalping.py" "$PICKED/devknowscode__freqtrade-strategies__user_data__strategies__GPTScalping.py" 2>/dev/null || true
cp "devknowscode__freqtrade-strategies/user_data/strategies/DCAScalping.py" "$PICKED/devknowscode__freqtrade-strategies__user_data__strategies__DCAScalping.py" 2>/dev/null || true
[ -d "devsmitra__trading" ] || git clone --depth 1 "https://github.com/devsmitra/trading.git" "devsmitra__trading" || echo "FAILED devsmitra/trading"
cp "devsmitra__trading/user_data/strategies/NadarayaWatson.py" "$PICKED/devsmitra__trading__user_data__strategies__NadarayaWatson.py" 2>/dev/null || true
[ -d "djienne__AVELLANEDA_MARKET_MAKING_FREQTRADE" ] || git clone --depth 1 "https://github.com/djienne/AVELLANEDA_MARKET_MAKING_FREQTRADE.git" "djienne__AVELLANEDA_MARKET_MAKING_FREQTRADE" || echo "FAILED djienne/AVELLANEDA_MARKET_MAKING_FREQTRADE"
cp "djienne__AVELLANEDA_MARKET_MAKING_FREQTRADE/user_data/strategies/avellaneda.py" "$PICKED/djienne__AVELLANEDA_MARKET_MAKING_FREQTRADE__user_data__strategies__avellaneda.py" 2>/dev/null || true
[ -d "djienne__COPY_WALLET_HYPERLIQUID" ] || git clone --depth 1 "https://github.com/djienne/COPY_WALLET_HYPERLIQUID.git" "djienne__COPY_WALLET_HYPERLIQUID" || echo "FAILED djienne/COPY_WALLET_HYPERLIQUID"
cp "djienne__COPY_WALLET_HYPERLIQUID/user_data/strategies/COPY_HL.py" "$PICKED/djienne__COPY_WALLET_HYPERLIQUID__user_data__strategies__COPY_HL.py" 2>/dev/null || true
[ -d "djienne__HARMONIC_Freqtrade" ] || git clone --depth 1 "https://github.com/djienne/HARMONIC_Freqtrade.git" "djienne__HARMONIC_Freqtrade" || echo "FAILED djienne/HARMONIC_Freqtrade"
cp "djienne__HARMONIC_Freqtrade/user_data/strategies/HARMONIC.py" "$PICKED/djienne__HARMONIC_Freqtrade__user_data__strategies__HARMONIC.py" 2>/dev/null || true
[ -d "djienne__ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen" ] || git clone --depth 1 "https://github.com/djienne/ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen.git" "djienne__ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen" || echo "FAILED djienne/ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen"
cp "djienne__ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen/freqtrade_live/user_data/strategies/LightGBMStrategy.py" "$PICKED/djienne__ML_Trading_Strategy_Crypto_BTC_LightGBM_Jansen__freqtrade_live__user_data__strategies__LightGBMStrategy.py" 2>/dev/null || true
[ -d "djienne__Pair_Trading_Jansen" ] || git clone --depth 1 "https://github.com/djienne/Pair_Trading_Jansen.git" "djienne__Pair_Trading_Jansen" || echo "FAILED djienne/Pair_Trading_Jansen"
cp "djienne__Pair_Trading_Jansen/freqtrade_live/user_data/strategies/PairTradingJansen.py" "$PICKED/djienne__Pair_Trading_Jansen__freqtrade_live__user_data__strategies__PairTradingJansen.py" 2>/dev/null || true
[ -d "djienne__VOLUME_FARMER_HL" ] || git clone --depth 1 "https://github.com/djienne/VOLUME_FARMER_HL.git" "djienne__VOLUME_FARMER_HL" || echo "FAILED djienne/VOLUME_FARMER_HL"
cp "djienne__VOLUME_FARMER_HL/user_data/strategies/VOLUME_FARMER.py" "$PICKED/djienne__VOLUME_FARMER_HL__user_data__strategies__VOLUME_FARMER.py" 2>/dev/null || true
[ -d "djienne__YOUTUBE_STRATEGIES_FREQTRADE" ] || git clone --depth 1 "https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE.git" "djienne__YOUTUBE_STRATEGIES_FREQTRADE" || echo "FAILED djienne/YOUTUBE_STRATEGIES_FREQTRADE"
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/BB_RPB_TSL/user_data/strategies/BB_RPB_TSL.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__BB_RPB_TSL__user_data__strategies__BB_RPB_TSL.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/Marty_EMA/user_data/strategies/EMA3RSI_mtf.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__Marty_EMA__user_data__strategies__EMA3RSI_mtf.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/Marty_EMA/user_data/strategies/MartyEMA.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__Marty_EMA__user_data__strategies__MartyEMA.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/BigWill/user_data/strategies/BigWill.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__BigWill__user_data__strategies__BigWill.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/TRIX/user_data/strategies/TRIX.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__TRIX__user_data__strategies__TRIX.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/claude/user_data/strategies/Claude.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__claude__user_data__strategies__Claude.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/Market_Making/user_data/strategies/Market_Making.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__Market_Making__user_data__strategies__Market_Making.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/chatgpt/user_data/strategies/chatgpt.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__chatgpt__user_data__strategies__chatgpt.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/Ichimoku/user_data/strategies/IchimokuStrat.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__Ichimoku__user_data__strategies__IchimokuStrat.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/SuperReversal/user_data/strategies/SuperReversal_mtf.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__SuperReversal__user_data__strategies__SuperReversal_mtf.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/Trump_LIM/user_data/strategies/Trump_LIM.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__Trump_LIM__user_data__strategies__Trump_LIM.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/ARp/user_data/strategies/ARp.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__ARp__user_data__strategies__ARp.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/INTERMARKET_M2/user_data/strategies/INTERMARKET_M2.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__INTERMARKET_M2__user_data__strategies__INTERMARKET_M2.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/4Mousquetaires/user_data/strategies/QuatreMousquetaires.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__4Mousquetaires__user_data__strategies__QuatreMousquetaires.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/HEAD_SHOULDER/user_data/strategies/HEAD_SHOULDER.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__HEAD_SHOULDER__user_data__strategies__HEAD_SHOULDER.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/SUPPORT_RESISTANCE/user_data/strategies/SUPPORT_RESISTANCE.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__SUPPORT_RESISTANCE__user_data__strategies__SUPPORT_RESISTANCE.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/SIMPLE_RSI/user_data/strategies/SimpleRSI.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__SIMPLE_RSI__user_data__strategies__SimpleRSI.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/FLAGS/user_data/strategies/FLAGS.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__FLAGS__user_data__strategies__FLAGS.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/CME/user_data/strategies/CME.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__CME__user_data__strategies__CME.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/HMM_updated/user_data/strategies/HMMv3.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__HMM_updated__user_data__strategies__HMMv3.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Experiences/COPY_HL/user_data/strategies/COPY_HL.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Experiences__COPY_HL__user_data__strategies__COPY_HL.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/Donchian/user_data/strategies/donchian.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__Donchian__user_data__strategies__donchian.py" 2>/dev/null || true
cp "djienne__YOUTUBE_STRATEGIES_FREQTRADE/Strategies/DELTA_NEUTRAL/user_data/strategies/DELTA_NEUTRAL.py" "$PICKED/djienne__YOUTUBE_STRATEGIES_FREQTRADE__Strategies__DELTA_NEUTRAL__user_data__strategies__DELTA_NEUTRAL.py" 2>/dev/null || true
[ -d "docugs__freqtrade_strat" ] || git clone --depth 1 "https://github.com/docugs/freqtrade_strat.git" "docugs__freqtrade_strat" || echo "FAILED docugs/freqtrade_strat"
cp "docugs__freqtrade_strat/user_data/strategies/CombinedBinHClucAndMADV9.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__CombinedBinHClucAndMADV9.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/Comb_ho4_7_H9.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__Comb_ho4_7_H9.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/ElliotV5HO.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__ElliotV5HO.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/ElliotV5.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__ElliotV5.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/NFI5MOHO_WIP.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__NFI5MOHO_WIP.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/BigZ04_TSL1.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__BigZ04_TSL1.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/Inverse.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__Inverse.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/FrankenStrat.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__FrankenStrat.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/BigZ07.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__BigZ07.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/NotAnotherSMAOffsetStrategy_uzi3.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__NotAnotherSMAOffsetStrategy_uzi3.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/NotAnotherSMAOffsetStrategyModHO.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__NotAnotherSMAOffsetStrategyModHO.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/NASOSv4.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__NASOSv4.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/RalliV1.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__RalliV1.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/NotAnotherSMAOffsetStrategyHOv3_b.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__NotAnotherSMAOffsetStrategyHOv3_b.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/NotAnotherSMAOffSetStrategy_V2.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__NotAnotherSMAOffSetStrategy_V2.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/ElliotV8_original_ichiv2.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__ElliotV8_original_ichiv2.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/ElliotV4ChangedWithtrailstoploss.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__ElliotV4ChangedWithtrailstoploss.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/Nostalgia.py" "$PICKED/docugs__freqtrade_strat__Nostalgia.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/MacheteV8b.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__MacheteV8b.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/MultiMA_TSL.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__MultiMA_TSL.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/CombinedBinHAndClucHyperV0.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__CombinedBinHAndClucHyperV0.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/SMAOPv1_TTF.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__SMAOPv1_TTF.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/SMAOG.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__SMAOG.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/SMAIP3v2.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__SMAIP3v2.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/ElliotV4Changed.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__ElliotV4Changed.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/MultiOffsetLamboV0.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__MultiOffsetLamboV0.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/Dimond.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__Dimond.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/NotAnotherSMAOffsetStrategyLite.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__NotAnotherSMAOffsetStrategyLite.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/Zeus.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__Zeus.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/CombinedBinHAndCluc.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__CombinedBinHAndCluc.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/IchiV1.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__IchiV1.py" 2>/dev/null || true
cp "docugs__freqtrade_strat/user_data/strategies/normalizer.py" "$PICKED/docugs__freqtrade_strat__user_data__strategies__normalizer.py" 2>/dev/null || true
[ -d "dollin__freq_trade_strategies" ] || git clone --depth 1 "https://github.com/dollin/freq_trade_strategies.git" "dollin__freq_trade_strategies" || echo "FAILED dollin/freq_trade_strategies"
cp "dollin__freq_trade_strategies/strategies/template_strategy.py" "$PICKED/dollin__freq_trade_strategies__strategies__template_strategy.py" 2>/dev/null || true
cp "dollin__freq_trade_strategies/strategies/average_directional_movement_index.py" "$PICKED/dollin__freq_trade_strategies__strategies__average_directional_movement_index.py" 2>/dev/null || true
cp "dollin__freq_trade_strategies/strategies/rsi_strategy.py" "$PICKED/dollin__freq_trade_strategies__strategies__rsi_strategy.py" 2>/dev/null || true
cp "dollin__freq_trade_strategies/strategies/macd_strategy.py" "$PICKED/dollin__freq_trade_strategies__strategies__macd_strategy.py" 2>/dev/null || true
cp "dollin__freq_trade_strategies/strategies/multiple_rsi_strategy.py" "$PICKED/dollin__freq_trade_strategies__strategies__multiple_rsi_strategy.py" 2>/dev/null || true
cp "dollin__freq_trade_strategies/strategies/dollnei_test_strategy.py" "$PICKED/dollin__freq_trade_strategies__strategies__dollnei_test_strategy.py" 2>/dev/null || true
cp "dollin__freq_trade_strategies/strategies/ema_crossing_strategy.py" "$PICKED/dollin__freq_trade_strategies__strategies__ema_crossing_strategy.py" 2>/dev/null || true
[ -d "dx0dy__trade-stuff-public" ] || git clone --depth 1 "https://github.com/dx0dy/trade-stuff-public.git" "dx0dy__trade-stuff-public" || echo "FAILED dx0dy/trade-stuff-public"
cp "dx0dy__trade-stuff-public/user_data/strategies/sma_offset_strategy.py" "$PICKED/dx0dy__trade-stuff-public__user_data__strategies__sma_offset_strategy.py" 2>/dev/null || true
[ -d "enricogolfieri__yuccatrader" ] || git clone --depth 1 "https://github.com/enricogolfieri/yuccatrader.git" "enricogolfieri__yuccatrader" || echo "FAILED enricogolfieri/yuccatrader"
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/EgolStrategy.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__EgolStrategy.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/SuperMacd.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__SuperMacd.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/ReinforcedAverageStrategy.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__ReinforcedAverageStrategy.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/TheSimpleStrategy.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__TheSimpleStrategy.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/Supertrend.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__Supertrend.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/BbandRsi.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__BbandRsi.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/MacdCciStrategy.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__MacdCciStrategy.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/AdxSmas.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__AdxSmas.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/ADXMomentum.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__ADXMomentum.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/mabStra.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__mabStra.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/MACDStrategy.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__MACDStrategy.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/Heracles.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__Heracles.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/MacdCciCrossedStrategy.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__MacdCciCrossedStrategy.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/Diamond.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__Diamond.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/MultiMa.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__MultiMa.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/BinHV27.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__BinHV27.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/RSIStrategy.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__RSIStrategy.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/Strategy001_custom_sell.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__Strategy001_custom_sell.py" 2>/dev/null || true
cp "enricogolfieri__yuccatrader/user_data/strategies/example_only/custom_stoploss_with_psar.py" "$PICKED/enricogolfieri__yuccatrader__user_data__strategies__example_only__custom_stoploss_with_psar.py" 2>/dev/null || true
[ -d "erdincyasar__freqtrade_kanaxe" ] || git clone --depth 1 "https://github.com/erdincyasar/freqtrade_kanaxe.git" "erdincyasar__freqtrade_kanaxe" || echo "FAILED erdincyasar/freqtrade_kanaxe"
cp "erdincyasar__freqtrade_kanaxe/stash/NFI7HO.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__NFI7HO.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/NFI46Z.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__NFI46Z.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/NFI46OffsetHOA1.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__NFI46OffsetHOA1.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/NFI47.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__NFI47.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/BigZ04NextHO.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__BigZ04NextHO.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/V87XH.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__V87XH.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/obnly.py" "$PICKED/erdincyasar__freqtrade_kanaxe__obnly.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/MadV9HO.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__MadV9HO.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/ElliotV7.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__ElliotV7.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/testnew/NotAnotherSMAOffsetStrategy.py" "$PICKED/erdincyasar__freqtrade_kanaxe__testnew__NotAnotherSMAOffsetStrategy.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/nostaljiaforinfinitynext.py" "$PICKED/erdincyasar__freqtrade_kanaxe__nostaljiaforinfinitynext.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/cfrog.py" "$PICKED/erdincyasar__freqtrade_kanaxe__cfrog.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/CryptoFrogHO2.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__CryptoFrogHO2.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/CryptoFrogHO3A5.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__CryptoFrogHO3A5.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/CryptoFrogZ.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__CryptoFrogZ.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/Ornek.py" "$PICKED/erdincyasar__freqtrade_kanaxe__Ornek.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/bestV2.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__bestV2.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hma.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hma.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hmar.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hmar.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hma_stop.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hma_stop.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/sarhma.py" "$PICKED/erdincyasar__freqtrade_kanaxe__sarhma.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/volume1m.py" "$PICKED/erdincyasar__freqtrade_kanaxe__volume1m.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hmaorn.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hmaorn.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hma_down.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hma_down.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/nmvector.py" "$PICKED/erdincyasar__freqtrade_kanaxe__nmvector.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hma_minus.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hma_minus.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/minplus.py" "$PICKED/erdincyasar__freqtrade_kanaxe__minplus.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hma_d_scalp.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hma_d_scalp.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hma_up.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hma_up.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hmaornn.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hmaornn.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/heinki.py" "$PICKED/erdincyasar__freqtrade_kanaxe__heinki.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/mfi_adx.py" "$PICKED/erdincyasar__freqtrade_kanaxe__mfi_adx.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/ADXMomentumHO.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__ADXMomentumHO.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/joaorafaelm/EnsembleStrategy.py" "$PICKED/erdincyasar__freqtrade_kanaxe__joaorafaelm__EnsembleStrategy.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/adxfastd.py" "$PICKED/erdincyasar__freqtrade_kanaxe__adxfastd.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/Heracles.py" "$PICKED/erdincyasar__freqtrade_kanaxe__Heracles.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/Macddema.py" "$PICKED/erdincyasar__freqtrade_kanaxe__Macddema.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/hansen.py" "$PICKED/erdincyasar__freqtrade_kanaxe__hansen.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/radtest.py" "$PICKED/erdincyasar__freqtrade_kanaxe__radtest.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/BbandRsiHO.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__BbandRsiHO.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/BinHV45.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__BinHV45.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/macd_rec.py" "$PICKED/erdincyasar__freqtrade_kanaxe__macd_rec.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/yoyo.py" "$PICKED/erdincyasar__freqtrade_kanaxe__yoyo.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/brookmiles/ObeliskIM_v1_1.py" "$PICKED/erdincyasar__freqtrade_kanaxe__brookmiles__ObeliskIM_v1_1.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/stash/Low_BBHO2.py" "$PICKED/erdincyasar__freqtrade_kanaxe__stash__Low_BBHO2.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/ichi.py" "$PICKED/erdincyasar__freqtrade_kanaxe__ichi.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/RsiCci.py" "$PICKED/erdincyasar__freqtrade_kanaxe__RsiCci.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/RsiStop.py" "$PICKED/erdincyasar__freqtrade_kanaxe__RsiStop.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/heikin.py" "$PICKED/erdincyasar__freqtrade_kanaxe__heikin.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/vwap.py" "$PICKED/erdincyasar__freqtrade_kanaxe__vwap.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/brookmiles/Obelisk_Ichimoku_Slow_v1.py" "$PICKED/erdincyasar__freqtrade_kanaxe__brookmiles__Obelisk_Ichimoku_Slow_v1.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/EMAPriceCrossoverWithThreshold.py" "$PICKED/erdincyasar__freqtrade_kanaxe__EMAPriceCrossoverWithThreshold.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/RsiHyper.py" "$PICKED/erdincyasar__freqtrade_kanaxe__RsiHyper.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/StRsi.py" "$PICKED/erdincyasar__freqtrade_kanaxe__StRsi.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/strato.py" "$PICKED/erdincyasar__freqtrade_kanaxe__strato.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/mabStra.py" "$PICKED/erdincyasar__freqtrade_kanaxe__mabStra.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/tonyuxemascalper.py" "$PICKED/erdincyasar__freqtrade_kanaxe__tonyuxemascalper.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/Rsi.py" "$PICKED/erdincyasar__freqtrade_kanaxe__Rsi.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/adxstr.py" "$PICKED/erdincyasar__freqtrade_kanaxe__adxstr.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/RsiN.py" "$PICKED/erdincyasar__freqtrade_kanaxe__RsiN.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/brookmiles/EMA_Trailing_Stoploss.py" "$PICKED/erdincyasar__freqtrade_kanaxe__brookmiles__EMA_Trailing_Stoploss.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/brookmiles/Obelisk_TradePro_Ichi_v1_1.py" "$PICKED/erdincyasar__freqtrade_kanaxe__brookmiles__Obelisk_TradePro_Ichi_v1_1.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/brookmiles/EMA_Trailing_Stoploss_LessMagic.py" "$PICKED/erdincyasar__freqtrade_kanaxe__brookmiles__EMA_Trailing_Stoploss_LessMagic.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/brookmiles/ObeliskRSI_v6_1.py" "$PICKED/erdincyasar__freqtrade_kanaxe__brookmiles__ObeliskRSI_v6_1.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/normalizer.py" "$PICKED/erdincyasar__freqtrade_kanaxe__normalizer.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/NoLost.py" "$PICKED/erdincyasar__freqtrade_kanaxe__NoLost.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/GodStra.py" "$PICKED/erdincyasar__freqtrade_kanaxe__GodStra.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/buysell.py" "$PICKED/erdincyasar__freqtrade_kanaxe__buysell.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/brookmiles/Magic_Trailing_Stoploss.py" "$PICKED/erdincyasar__freqtrade_kanaxe__brookmiles__Magic_Trailing_Stoploss.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/NigerianPrince.py" "$PICKED/erdincyasar__freqtrade_kanaxe__NigerianPrince.py" 2>/dev/null || true
cp "erdincyasar__freqtrade_kanaxe/NewRsi.py" "$PICKED/erdincyasar__freqtrade_kanaxe__NewRsi.py" 2>/dev/null || true
[ -d "ericchegncn__CK_Quant" ] || git clone --depth 1 "https://github.com/ericchegncn/CK_Quant.git" "ericchegncn__CK_Quant" || echo "FAILED ericchegncn/CK_Quant"
cp "ericchegncn__CK_Quant/freqtrade/templates/FreqaiExampleHybridStrategy.py" "$PICKED/ericchegncn__CK_Quant__freqtrade__templates__FreqaiExampleHybridStrategy.py" 2>/dev/null || true
cp "ericchegncn__CK_Quant/desktop/resources/ckq_public_template.py" "$PICKED/ericchegncn__CK_Quant__desktop__resources__ckq_public_template.py" 2>/dev/null || true
cp "ericchegncn__CK_Quant/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/ericchegncn__CK_Quant__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "ericchegncn__CK_Quant/freqtrade/strategy/interface.py" "$PICKED/ericchegncn__CK_Quant__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "fangkuai455645__freq_aws" ] || git clone --depth 1 "https://github.com/fangkuai455645/freq_aws.git" "fangkuai455645__freq_aws" || echo "FAILED fangkuai455645/freq_aws"
cp "fangkuai455645__freq_aws/user_data/strategies/AlexBattleTankKillerV36.py" "$PICKED/fangkuai455645__freq_aws__user_data__strategies__AlexBattleTankKillerV36.py" 2>/dev/null || true
cp "fangkuai455645__freq_aws/user_data/strategies/AlexNexusForgeV7.py" "$PICKED/fangkuai455645__freq_aws__user_data__strategies__AlexNexusForgeV7.py" 2>/dev/null || true
cp "fangkuai455645__freq_aws/user_data/strategies/AlexBattleTankPro.py" "$PICKED/fangkuai455645__freq_aws__user_data__strategies__AlexBattleTankPro.py" 2>/dev/null || true
cp "fangkuai455645__freq_aws/user_data/strategies/ZaratustraDCA5.py" "$PICKED/fangkuai455645__freq_aws__user_data__strategies__ZaratustraDCA5.py" 2>/dev/null || true
cp "fangkuai455645__freq_aws/freqtrade/templates/FreqaiExampleHybridStrategy.py" "$PICKED/fangkuai455645__freq_aws__freqtrade__templates__FreqaiExampleHybridStrategy.py" 2>/dev/null || true
cp "fangkuai455645__freq_aws/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/fangkuai455645__freq_aws__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "fangkuai455645__freq_aws/freqtrade/strategy/interface.py" "$PICKED/fangkuai455645__freq_aws__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "freqtreder__githiv" ] || git clone --depth 1 "https://github.com/freqtreder/githiv.git" "freqtreder__githiv" || echo "FAILED freqtreder/githiv"
cp "freqtreder__githiv/BB_RPB_TSL_SMA_Tranz_1_5_2_MAIN.py" "$PICKED/freqtreder__githiv__BB_RPB_TSL_SMA_Tranz_1_5_2_MAIN.py" 2>/dev/null || true
[ -d "fridary__algo-trading-academy" ] || git clone --depth 1 "https://github.com/fridary/algo-trading-academy.git" "fridary__algo-trading-academy" || echo "FAILED fridary/algo-trading-academy"
cp "fridary__algo-trading-academy/user_data/strategies/CMEFutures_ES_30m.py" "$PICKED/fridary__algo-trading-academy__user_data__strategies__CMEFutures_ES_30m.py" 2>/dev/null || true
cp "fridary__algo-trading-academy/user_data/strategies/Forex_EURUSD_30m.py" "$PICKED/fridary__algo-trading-academy__user_data__strategies__Forex_EURUSD_30m.py" 2>/dev/null || true
cp "fridary__algo-trading-academy/user_data/strategies/TrendFollow_AAPL_30m.py" "$PICKED/fridary__algo-trading-academy__user_data__strategies__TrendFollow_AAPL_30m.py" 2>/dev/null || true
[ -d "fridary__ethereum-ai-trading-bot" ] || git clone --depth 1 "https://github.com/fridary/ethereum-ai-trading-bot.git" "fridary__ethereum-ai-trading-bot" || echo "FAILED fridary/ethereum-ai-trading-bot"
cp "fridary__ethereum-ai-trading-bot/strategies/MlCatboost.py" "$PICKED/fridary__ethereum-ai-trading-bot__strategies__MlCatboost.py" 2>/dev/null || true
cp "fridary__ethereum-ai-trading-bot/strategies/BBands.py" "$PICKED/fridary__ethereum-ai-trading-bot__strategies__BBands.py" 2>/dev/null || true
[ -d "froggleston__cryptofrog-strategies" ] || git clone --depth 1 "https://github.com/froggleston/cryptofrog-strategies.git" "froggleston__cryptofrog-strategies" || echo "FAILED froggleston/cryptofrog-strategies"
cp "froggleston__cryptofrog-strategies/CryptoFrog.py" "$PICKED/froggleston__cryptofrog-strategies__CryptoFrog.py" 2>/dev/null || true
[ -d "fukit0__trade-bot-freqtrade" ] || git clone --depth 1 "https://github.com/fukit0/trade-bot-freqtrade.git" "fukit0__trade-bot-freqtrade" || echo "FAILED fukit0/trade-bot-freqtrade"
cp "fukit0__trade-bot-freqtrade/user_data/strategies/hlhb.py" "$PICKED/fukit0__trade-bot-freqtrade__user_data__strategies__hlhb.py" 2>/dev/null || true
cp "fukit0__trade-bot-freqtrade/user_data/strategies/bbrsi2.py" "$PICKED/fukit0__trade-bot-freqtrade__user_data__strategies__bbrsi2.py" 2>/dev/null || true
cp "fukit0__trade-bot-freqtrade/user_data/strategies/BandCv5.py" "$PICKED/fukit0__trade-bot-freqtrade__user_data__strategies__BandCv5.py" 2>/dev/null || true
cp "fukit0__trade-bot-freqtrade/user_data/strategies/bbrsi_optimized.py" "$PICKED/fukit0__trade-bot-freqtrade__user_data__strategies__bbrsi_optimized.py" 2>/dev/null || true
cp "fukit0__trade-bot-freqtrade/user_data/strategies/onur_bbrsi.py" "$PICKED/fukit0__trade-bot-freqtrade__user_data__strategies__onur_bbrsi.py" 2>/dev/null || true
cp "fukit0__trade-bot-freqtrade/user_data/strategies/yabar-bbrsi.py" "$PICKED/fukit0__trade-bot-freqtrade__user_data__strategies__yabar-bbrsi.py" 2>/dev/null || true
cp "fukit0__trade-bot-freqtrade/user_data/hyperopts/bbrsi_opt.py" "$PICKED/fukit0__trade-bot-freqtrade__user_data__hyperopts__bbrsi_opt.py" 2>/dev/null || true
[ -d "fxmacrodata__examples" ] || git clone --depth 1 "https://github.com/fxmacrodata/examples.git" "fxmacrodata__examples" || echo "FAILED fxmacrodata/examples"
cp "fxmacrodata__examples/freqtrade/MacroSignalStrategy.py" "$PICKED/fxmacrodata__examples__freqtrade__MacroSignalStrategy.py" 2>/dev/null || true
[ -d "gejandco-cyber__geja" ] || git clone --depth 1 "https://github.com/gejandco-cyber/geja.git" "gejandco-cyber__geja" || echo "FAILED gejandco-cyber/geja"
cp "gejandco-cyber__geja/user_data/strategies/SignalStrategy.py" "$PICKED/gejandco-cyber__geja__user_data__strategies__SignalStrategy.py" 2>/dev/null || true
[ -d "genhack__ft_my" ] || git clone --depth 1 "https://github.com/genhack/ft_my.git" "genhack__ft_my" || echo "FAILED genhack/ft_my"
cp "genhack__ft_my/3b.py" "$PICKED/genhack__ft_my__3b.py" 2>/dev/null || true
cp "genhack__ft_my/ce.py" "$PICKED/genhack__ft_my__ce.py" 2>/dev/null || true
cp "genhack__ft_my/np.py" "$PICKED/genhack__ft_my__np.py" 2>/dev/null || true
cp "genhack__ft_my/try.py" "$PICKED/genhack__ft_my__try.py" 2>/dev/null || true
cp "genhack__ft_my/new_test.py" "$PICKED/genhack__ft_my__new_test.py" 2>/dev/null || true
[ -d "gleim__cqf" ] || git clone --depth 1 "https://github.com/gleim/cqf.git" "gleim__cqf" || echo "FAILED gleim/cqf"
cp "gleim__cqf/E3-submission/E3-GLEIM-SUBMISSION/v1.27/strategy/SurfMultiModel_v1_27.py" "$PICKED/gleim__cqf__E3-submission__E3-GLEIM-SUBMISSION__v1.27__strategy__SurfMultiModel_v1_27.py" 2>/dev/null || true
[ -d "guibvieira__freqtrade-crypto" ] || git clone --depth 1 "https://github.com/guibvieira/freqtrade-crypto.git" "guibvieira__freqtrade-crypto" || echo "FAILED guibvieira/freqtrade-crypto"
cp "guibvieira__freqtrade-crypto/user_data/strategies/TechnicalExampleStrategy.py" "$PICKED/guibvieira__freqtrade-crypto__user_data__strategies__TechnicalExampleStrategy.py" 2>/dev/null || true
[ -d "gundomi__laniakea" ] || git clone --depth 1 "https://github.com/gundomi/laniakea.git" "gundomi__laniakea" || echo "FAILED gundomi/laniakea"
cp "gundomi__laniakea/user_volumes/ankur/strategies/AlphaOne.py" "$PICKED/gundomi__laniakea__user_volumes__ankur__strategies__AlphaOne.py" 2>/dev/null || true
cp "gundomi__laniakea/user_volumes/ankur/strategies/SimpleRL.py" "$PICKED/gundomi__laniakea__user_volumes__ankur__strategies__SimpleRL.py" 2>/dev/null || true
cp "gundomi__laniakea/user_volumes/ankur_ml/strategies/ml.py" "$PICKED/gundomi__laniakea__user_volumes__ankur_ml__strategies__ml.py" 2>/dev/null || true
[ -d "gyc567__CryptoAggHarmonic" ] || git clone --depth 1 "https://github.com/gyc567/CryptoAggHarmonic.git" "gyc567__CryptoAggHarmonic" || echo "FAILED gyc567/CryptoAggHarmonic"
cp "gyc567__CryptoAggHarmonic/app/strategies/trend_rsi_strategy.py" "$PICKED/gyc567__CryptoAggHarmonic__app__strategies__trend_rsi_strategy.py" 2>/dev/null || true
[ -d "hammaal__freqstrategies" ] || git clone --depth 1 "https://github.com/hammaal/freqstrategies.git" "hammaal__freqstrategies" || echo "FAILED hammaal/freqstrategies"
cp "hammaal__freqstrategies/Rsiqui.py" "$PICKED/hammaal__freqstrategies__Rsiqui.py" 2>/dev/null || true
[ -d "henryle97__freqtrade_strategy" ] || git clone --depth 1 "https://github.com/henryle97/freqtrade_strategy.git" "henryle97__freqtrade_strategy" || echo "FAILED henryle97/freqtrade_strategy"
cp "henryle97__freqtrade_strategy/user_data_daily/strategies/bullish_day_strategy.py" "$PICKED/henryle97__freqtrade_strategy__user_data_daily__strategies__bullish_day_strategy.py" 2>/dev/null || true
cp "henryle97__freqtrade_strategy/user_data_h4/strategies/sonicr_strategy.py" "$PICKED/henryle97__freqtrade_strategy__user_data_h4__strategies__sonicr_strategy.py" 2>/dev/null || true
cp "henryle97__freqtrade_strategy/user_data_weekly/strategies/bullish_week_strategy.py" "$PICKED/henryle97__freqtrade_strategy__user_data_weekly__strategies__bullish_week_strategy.py" 2>/dev/null || true
[ -d "hippocritical__delist_scraper" ] || git clone --depth 1 "https://github.com/hippocritical/delist_scraper.git" "hippocritical__delist_scraper" || echo "FAILED hippocritical/delist_scraper"
cp "hippocritical__delist_scraper/delist_shorter_strategy.py" "$PICKED/hippocritical__delist_scraper__delist_shorter_strategy.py" 2>/dev/null || true
[ -d "hippocritical__strategies" ] || git clone --depth 1 "https://github.com/hippocritical/strategies.git" "hippocritical__strategies" || echo "FAILED hippocritical/strategies"
cp "hippocritical__strategies/SMAOffset_Hippocritical_dca/SMAOffset_Hippocritical_dca.py" "$PICKED/hippocritical__strategies__SMAOffset_Hippocritical_dca__SMAOffset_Hippocritical_dca.py" 2>/dev/null || true
[ -d "hrodrig__freqhub-strategies" ] || git clone --depth 1 "https://github.com/hrodrig/freqhub-strategies.git" "hrodrig__freqhub-strategies" || echo "FAILED hrodrig/freqhub-strategies"
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.MarkovRSI/MarkovRSIStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.MarkovRSI__MarkovRSIStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.MarkovFastEMA/MarkovFastEMAStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.MarkovFastEMA__MarkovFastEMAStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.MarkovVolume/MarkovVolumeStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.MarkovVolume__MarkovVolumeStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.Markov/MarkovStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.Markov__MarkovStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.EMACrossover/EMACrossoverStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.EMACrossover__EMACrossoverStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.FailureToReturn/FailureToReturnStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.FailureToReturn__FailureToReturnStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.IchiV1/IchiV1Strategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.IchiV1__IchiV1Strategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.RSI_Bollinger/RSI_BollingerStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.RSI_Bollinger__RSI_BollingerStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.RSIEMA50/RSIEMA50Strategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.RSIEMA50__RSIEMA50Strategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.BinHV45/BinHV45Strategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.BinHV45__BinHV45Strategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.MandelbrotFibonacci/MandelbrotFibonacciStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.MandelbrotFibonacci__MandelbrotFibonacciStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.TemplateStrategy/TemplateStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.TemplateStrategy__TemplateStrategy.py" 2>/dev/null || true
cp "hrodrig__freqhub-strategies/strategies/FreqHub.Strategy.MessageTest/MessageTestStrategy.py" "$PICKED/hrodrig__freqhub-strategies__strategies__FreqHub.Strategy.MessageTest__MessageTestStrategy.py" 2>/dev/null || true
[ -d "iM0hamed__freqtrade-strategies-crypto-trading-bot" ] || git clone --depth 1 "https://github.com/iM0hamed/freqtrade-strategies-crypto-trading-bot.git" "iM0hamed__freqtrade-strategies-crypto-trading-bot" || echo "FAILED iM0hamed/freqtrade-strategies-crypto-trading-bot"
cp "iM0hamed__freqtrade-strategies-crypto-trading-bot/TheForce/strategies/TheForce.py" "$PICKED/iM0hamed__freqtrade-strategies-crypto-trading-bot__TheForce__strategies__TheForce.py" 2>/dev/null || true
[ -d "imsatoshi__GeneTrader" ] || git clone --depth 1 "https://github.com/imsatoshi/GeneTrader.git" "imsatoshi__GeneTrader" || echo "FAILED imsatoshi/GeneTrader"
cp "imsatoshi__GeneTrader/daily_results/20241223/gen10/GeneTrader_gen10_1734895087_6007.py" "$PICKED/imsatoshi__GeneTrader__daily_results__20241223__gen10__GeneTrader_gen10_1734895087_6007.py" 2>/dev/null || true
cp "imsatoshi__GeneTrader/strategies/GeneStrategy.py" "$PICKED/imsatoshi__GeneTrader__strategies__GeneStrategy.py" 2>/dev/null || true
[ -d "imsatoshi__TradeClaw" ] || git clone --depth 1 "https://github.com/imsatoshi/TradeClaw.git" "imsatoshi__TradeClaw" || echo "FAILED imsatoshi/TradeClaw"
cp "imsatoshi__TradeClaw/freqtrade/strategies/TradeClaw.py" "$PICKED/imsatoshi__TradeClaw__freqtrade__strategies__TradeClaw.py" 2>/dev/null || true
[ -d "ipqhjjybj__trade_strategy" ] || git clone --depth 1 "https://github.com/ipqhjjybj/trade_strategy.git" "ipqhjjybj__trade_strategy" || echo "FAILED ipqhjjybj/trade_strategy"
cp "ipqhjjybj__trade_strategy/tumbler/template/freqtrade_strategy.py" "$PICKED/ipqhjjybj__trade_strategy__tumbler__template__freqtrade_strategy.py" 2>/dev/null || true
cp "ipqhjjybj__trade_strategy/tumbler/template/freqcode_template/a_strategy.py" "$PICKED/ipqhjjybj__trade_strategy__tumbler__template__freqcode_template__a_strategy.py" 2>/dev/null || true
cp "ipqhjjybj__trade_strategy/tumbler/template/freqcode_template/interface.py" "$PICKED/ipqhjjybj__trade_strategy__tumbler__template__freqcode_template__interface.py" 2>/dev/null || true
[ -d "itbaduc__ft_strategy" ] || git clone --depth 1 "https://github.com/itbaduc/ft_strategy.git" "itbaduc__ft_strategy" || echo "FAILED itbaduc/ft_strategy"
cp "itbaduc__ft_strategy/core/user_data/strategies/demo.py" "$PICKED/itbaduc__ft_strategy__core__user_data__strategies__demo.py" 2>/dev/null || true
cp "itbaduc__ft_strategy/core/user_data/strategies/DragonSlackStrategy.py" "$PICKED/itbaduc__ft_strategy__core__user_data__strategies__DragonSlackStrategy.py" 2>/dev/null || true
cp "itbaduc__ft_strategy/core/user_data/backtest_results/backtest-result-2025-04-25_08-43-23/backtest-result-2025-04-25_08-43-23_PeakTroughStrategy.py" "$PICKED/itbaduc__ft_strategy__core__user_data__backtest_results__backtest-result-2025-04-25_08-43-23__backtest-result-2025-04-25_08-43-23_PeakTroughStrategy.py" 2>/dev/null || true
[ -d "ivanproskuryakov__ta-search" ] || git clone --depth 1 "https://github.com/ivanproskuryakov/ta-search.git" "ivanproskuryakov__ta-search" || echo "FAILED ivanproskuryakov/ta-search"
cp "ivanproskuryakov__ta-search/user_data/strategies/TaSearchLevelG15m.py" "$PICKED/ivanproskuryakov__ta-search__user_data__strategies__TaSearchLevelG15m.py" 2>/dev/null || true
cp "ivanproskuryakov__ta-search/user_data/strategies/TaSearchLevelH15m.py" "$PICKED/ivanproskuryakov__ta-search__user_data__strategies__TaSearchLevelH15m.py" 2>/dev/null || true
cp "ivanproskuryakov__ta-search/user_data/strategies/TaSearchLevelJ15m.py" "$PICKED/ivanproskuryakov__ta-search__user_data__strategies__TaSearchLevelJ15m.py" 2>/dev/null || true
[ -d "jackma-00__ftuser" ] || git clone --depth 1 "https://github.com/jackma-00/ftuser.git" "jackma-00__ftuser" || echo "FAILED jackma-00/ftuser"
cp "jackma-00__ftuser/user_data/strategies/SecondStrategy/SecondStrategy.py" "$PICKED/jackma-00__ftuser__user_data__strategies__SecondStrategy__SecondStrategy.py" 2>/dev/null || true
cp "jackma-00__ftuser/user_data/strategies/FirstStrategy/FirstStrategy.py" "$PICKED/jackma-00__ftuser__user_data__strategies__FirstStrategy__FirstStrategy.py" 2>/dev/null || true
cp "jackma-00__ftuser/user_data/strategies/ThirdStrategy/ThirdStrategy.py" "$PICKED/jackma-00__ftuser__user_data__strategies__ThirdStrategy__ThirdStrategy.py" 2>/dev/null || true
[ -d "jadhad__helm-charts" ] || git clone --depth 1 "https://github.com/jadhad/helm-charts.git" "jadhad__helm-charts" || echo "FAILED jadhad/helm-charts"
cp "jadhad__helm-charts/charts/Binance-Bot/strategies/GodStraNewFTX5000.py" "$PICKED/jadhad__helm-charts__charts__Binance-Bot__strategies__GodStraNewFTX5000.py" 2>/dev/null || true
cp "jadhad__helm-charts/charts/Binance-Bot/strategies/GodStraNewOpt500016.py" "$PICKED/jadhad__helm-charts__charts__Binance-Bot__strategies__GodStraNewOpt500016.py" 2>/dev/null || true
[ -d "jadirc__Freqtrade-NFI-Updater" ] || git clone --depth 1 "https://github.com/jadirc/Freqtrade-NFI-Updater.git" "jadirc__Freqtrade-NFI-Updater" || echo "FAILED jadirc/Freqtrade-NFI-Updater"
cp "jadirc__Freqtrade-NFI-Updater/user_data/strategies/NostalgiaForInfinityX.py" "$PICKED/jadirc__Freqtrade-NFI-Updater__user_data__strategies__NostalgiaForInfinityX.py" 2>/dev/null || true
[ -d "jaredrsommer__VGM-Risk-Engine" ] || git clone --depth 1 "https://github.com/jaredrsommer/VGM-Risk-Engine.git" "jaredrsommer__VGM-Risk-Engine" || echo "FAILED jaredrsommer/VGM-Risk-Engine"
cp "jaredrsommer__VGM-Risk-Engine/freqtrade/vgm_strategy.py" "$PICKED/jaredrsommer__VGM-Risk-Engine__freqtrade__vgm_strategy.py" 2>/dev/null || true
[ -d "jaredrsommer__freqtradestrategies" ] || git clone --depth 1 "https://github.com/jaredrsommer/freqtradestrategies.git" "jaredrsommer__freqtradestrategies" || echo "FAILED jaredrsommer/freqtradestrategies"
cp "jaredrsommer__freqtradestrategies/AlexBattleTankKillerV3.py" "$PICKED/jaredrsommer__freqtradestrategies__AlexBattleTankKillerV3.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/AlexBTK_CT.py" "$PICKED/jaredrsommer__freqtradestrategies__AlexBTK_CT.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/LorentzianClassification (2).py" "$PICKED/jaredrsommer__freqtradestrategies__LorentzianClassification (2).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TankAiRevival.py" "$PICKED/jaredrsommer__freqtradestrategies__TankAiRevival.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_CT.py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_CT.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_C.py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_C.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/ElliotWave.py" "$PICKED/jaredrsommer__freqtradestrategies__ElliotWave.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/NoTankAi_17.py" "$PICKED/jaredrsommer__freqtradestrategies__NoTankAi_17.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TankAi.py" "$PICKED/jaredrsommer__freqtradestrategies__TankAi.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/WTAI.py" "$PICKED/jaredrsommer__freqtradestrategies__WTAI.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/WTRSIAI.py" "$PICKED/jaredrsommer__freqtradestrategies__WTRSIAI.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/IchiVwapAdx (3).py" "$PICKED/jaredrsommer__freqtradestrategies__IchiVwapAdx (3).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/KitchenSink (2).py" "$PICKED/jaredrsommer__freqtradestrategies__KitchenSink (2).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GPR.py" "$PICKED/jaredrsommer__freqtradestrategies__GPR.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/ForexRobootSuperScalper (2).py" "$PICKED/jaredrsommer__freqtradestrategies__ForexRobootSuperScalper (2).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/eltoro1_4.py" "$PICKED/jaredrsommer__freqtradestrategies__eltoro1_4.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/ultratank (copy).py" "$PICKED/jaredrsommer__freqtradestrategies__ultratank (copy).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/dualwave.py" "$PICKED/jaredrsommer__freqtradestrategies__dualwave.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/eltoro1_4_simple.py" "$PICKED/jaredrsommer__freqtradestrategies__eltoro1_4_simple.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/kalthetank (2).py" "$PICKED/jaredrsommer__freqtradestrategies__kalthetank (2).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TRIWAVE.py" "$PICKED/jaredrsommer__freqtradestrategies__TRIWAVE.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/HEW.py" "$PICKED/jaredrsommer__freqtradestrategies__HEW.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_FisherTransformMTF.py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_FisherTransformMTF.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/BB_RPB_TSL.py" "$PICKED/jaredrsommer__freqtradestrategies__BB_RPB_TSL.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/flawless_lambo.py" "$PICKED/jaredrsommer__freqtradestrategies__flawless_lambo.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/lambo_testing.py" "$PICKED/jaredrsommer__freqtradestrategies__lambo_testing.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/twinturboV8.py" "$PICKED/jaredrsommer__freqtradestrategies__twinturboV8.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/cryptotankV2.py" "$PICKED/jaredrsommer__freqtradestrategies__cryptotankV2.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/thetank4TV.py" "$PICKED/jaredrsommer__freqtradestrategies__thetank4TV.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/thetank2.py" "$PICKED/jaredrsommer__freqtradestrategies__thetank2.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/WTHO.py" "$PICKED/jaredrsommer__freqtradestrategies__WTHO.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/wavetrend_rsi.py" "$PICKED/jaredrsommer__freqtradestrategies__wavetrend_rsi.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/pcb20.py" "$PICKED/jaredrsommer__freqtradestrategies__pcb20.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_FisherTransform.py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_FisherTransform.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/wavetrend.py" "$PICKED/jaredrsommer__freqtradestrategies__wavetrend.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/AlexBattleTankKillerV4H.py" "$PICKED/jaredrsommer__freqtradestrategies__AlexBattleTankKillerV4H.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/MKR (3).py" "$PICKED/jaredrsommer__freqtradestrategies__MKR (3).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/AstroQAV4.py" "$PICKED/jaredrsommer__freqtradestrategies__AstroQAV4.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TSPredict.py" "$PICKED/jaredrsommer__freqtradestrategies__TSPredict.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/CTIBS.py" "$PICKED/jaredrsommer__freqtradestrategies__CTIBS.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/Ichimoku_v12 (copy).py" "$PICKED/jaredrsommer__freqtradestrategies__Ichimoku_v12 (copy).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/HurstCycleV5RSI.py" "$PICKED/jaredrsommer__freqtradestrategies__HurstCycleV5RSI.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/ImpulseV1.py" "$PICKED/jaredrsommer__freqtradestrategies__ImpulseV1.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/turbov8.py" "$PICKED/jaredrsommer__freqtradestrategies__turbov8.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/tsp0chickenV2.py" "$PICKED/jaredrsommer__freqtradestrategies__tsp0chickenV2.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/BB_RPB_TSL_SMA_Tranz_1.py" "$PICKED/jaredrsommer__freqtradestrategies__BB_RPB_TSL_SMA_Tranz_1.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TGMA.py" "$PICKED/jaredrsommer__freqtradestrategies__TGMA.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/grad (copy).py" "$PICKED/jaredrsommer__freqtradestrategies__grad (copy).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/slope_is_dopeCT.py" "$PICKED/jaredrsommer__freqtradestrategies__slope_is_dopeCT.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_BaselineAllMAs (1).py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_BaselineAllMAs (1).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_Baseline.py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_Baseline.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/PnF (copy).py" "$PICKED/jaredrsommer__freqtradestrategies__PnF (copy).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/MSO.py" "$PICKED/jaredrsommer__freqtradestrategies__MSO.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/2Candle (3).py" "$PICKED/jaredrsommer__freqtradestrategies__2Candle (3).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/tacos1.py" "$PICKED/jaredrsommer__freqtradestrategies__tacos1.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TD.py" "$PICKED/jaredrsommer__freqtradestrategies__TD.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/Astro.py" "$PICKED/jaredrsommer__freqtradestrategies__Astro.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/haGradient (copy).py" "$PICKED/jaredrsommer__freqtradestrategies__haGradient (copy).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TwoCandleTheory.py" "$PICKED/jaredrsommer__freqtradestrategies__TwoCandleTheory.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/qrsi.py" "$PICKED/jaredrsommer__freqtradestrategies__qrsi.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/HurstCycle7 (2).py" "$PICKED/jaredrsommer__freqtradestrategies__HurstCycle7 (2).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/FVGChannel.py" "$PICKED/jaredrsommer__freqtradestrategies__FVGChannel.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/apollo.py" "$PICKED/jaredrsommer__freqtradestrategies__apollo.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GPTREV.py" "$PICKED/jaredrsommer__freqtradestrategies__GPTREV.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/NeuroV1.py" "$PICKED/jaredrsommer__freqtradestrategies__NeuroV1.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/KMM.py" "$PICKED/jaredrsommer__freqtradestrategies__KMM.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/OmaGann.py" "$PICKED/jaredrsommer__freqtradestrategies__OmaGann.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TrendFollowingStrategy_4 (copy).py" "$PICKED/jaredrsommer__freqtradestrategies__TrendFollowingStrategy_4 (copy).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_PFE.py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_PFE.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/GKD_HurstExponent.py" "$PICKED/jaredrsommer__freqtradestrategies__GKD_HurstExponent.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/AwesomeMacd.py" "$PICKED/jaredrsommer__freqtradestrategies__AwesomeMacd.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/HilbertSineWave.py" "$PICKED/jaredrsommer__freqtradestrategies__HilbertSineWave.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/TwoCandle.py" "$PICKED/jaredrsommer__freqtradestrategies__TwoCandle.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/HSI (2).py" "$PICKED/jaredrsommer__freqtradestrategies__HSI (2).py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/A9AV.py" "$PICKED/jaredrsommer__freqtradestrategies__A9AV.py" 2>/dev/null || true
cp "jaredrsommer__freqtradestrategies/moonhouse.py" "$PICKED/jaredrsommer__freqtradestrategies__moonhouse.py" 2>/dev/null || true
[ -d "jdprada1760__user_data_crypto_bot" ] || git clone --depth 1 "https://github.com/jdprada1760/user_data_crypto_bot.git" "jdprada1760__user_data_crypto_bot" || echo "FAILED jdprada1760/user_data_crypto_bot"
cp "jdprada1760__user_data_crypto_bot/strategies/Strategy004.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__Strategy004.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/Cluc4werk.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__Cluc4werk.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/TheForce.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__TheForce.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/Babico_SMA5xBBmid.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__Babico_SMA5xBBmid.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/keltnerchannel.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__keltnerchannel.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/SwingHigh.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__SwingHigh.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/MACDCCI.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__MACDCCI.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/BBRSIOptimStrategy.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__BBRSIOptimStrategy.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/EMA520015_V17.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__EMA520015_V17.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/TemaPureTwo.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__TemaPureTwo.py" 2>/dev/null || true
cp "jdprada1760__user_data_crypto_bot/strategies/Slowbro.py" "$PICKED/jdprada1760__user_data_crypto_bot__strategies__Slowbro.py" 2>/dev/null || true
[ -d "jerome-benoit__freqai-strategies" ] || git clone --depth 1 "https://github.com/jerome-benoit/freqai-strategies.git" "jerome-benoit__freqai-strategies" || echo "FAILED jerome-benoit/freqai-strategies"
cp "jerome-benoit__freqai-strategies/quickadapter/user_data/strategies/QuickAdapterV3.py" "$PICKED/jerome-benoit__freqai-strategies__quickadapter__user_data__strategies__QuickAdapterV3.py" 2>/dev/null || true
cp "jerome-benoit__freqai-strategies/ReforceXY/user_data/strategies/RLAgentStrategy.py" "$PICKED/jerome-benoit__freqai-strategies__ReforceXY__user_data__strategies__RLAgentStrategy.py" 2>/dev/null || true
[ -d "jhancock1975__ripfreq" ] || git clone --depth 1 "https://github.com/jhancock1975/ripfreq.git" "jhancock1975__ripfreq" || echo "FAILED jhancock1975/ripfreq"
cp "jhancock1975__ripfreq/ripfreq/strategy/interface.py" "$PICKED/jhancock1975__ripfreq__ripfreq__strategy__interface.py" 2>/dev/null || true
[ -d "jilv220__BB_RPB_TSL" ] || git clone --depth 1 "https://github.com/jilv220/BB_RPB_TSL.git" "jilv220__BB_RPB_TSL" || echo "FAILED jilv220/BB_RPB_TSL"
cp "jilv220__BB_RPB_TSL/BB_RPB_TSL.py" "$PICKED/jilv220__BB_RPB_TSL__BB_RPB_TSL.py" 2>/dev/null || true
cp "jilv220__BB_RPB_TSL/BB_RPB_TSL_BI.py" "$PICKED/jilv220__BB_RPB_TSL__BB_RPB_TSL_BI.py" 2>/dev/null || true
cp "jilv220__BB_RPB_TSL/NFIX_BB_RPB.py" "$PICKED/jilv220__BB_RPB_TSL__NFIX_BB_RPB.py" 2>/dev/null || true
[ -d "jilv220__freqtrade-stuff" ] || git clone --depth 1 "https://github.com/jilv220/freqtrade-stuff.git" "jilv220__freqtrade-stuff" || echo "FAILED jilv220/freqtrade-stuff"
cp "jilv220__freqtrade-stuff/NostalgiaForInfinityV7_SMA.py" "$PICKED/jilv220__freqtrade-stuff__NostalgiaForInfinityV7_SMA.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/BB_RTR_dca.py" "$PICKED/jilv220__freqtrade-stuff__BB_RTR_dca.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/true_lambo/true_lambo.py" "$PICKED/jilv220__freqtrade-stuff__true_lambo__true_lambo.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/BB_RPB_TSL_RNG.py" "$PICKED/jilv220__freqtrade-stuff__BB_RPB_TSL_RNG.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/ClucHAnix_hhll.py" "$PICKED/jilv220__freqtrade-stuff__ClucHAnix_hhll.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/pmaxTest.py" "$PICKED/jilv220__freqtrade-stuff__pmaxTest.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/StarRise.py" "$PICKED/jilv220__freqtrade-stuff__StarRise.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/ClucHAnix_5m.py" "$PICKED/jilv220__freqtrade-stuff__ClucHAnix_5m.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/SafeCluc.py" "$PICKED/jilv220__freqtrade-stuff__SafeCluc.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/SqueezeMomentum.py" "$PICKED/jilv220__freqtrade-stuff__SqueezeMomentum.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/BBRSITV.py" "$PICKED/jilv220__freqtrade-stuff__BBRSITV.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/NASOSv5.py" "$PICKED/jilv220__freqtrade-stuff__NASOSv5.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/ElliotV8_original_ichiv3.py" "$PICKED/jilv220__freqtrade-stuff__ElliotV8_original_ichiv3.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/ClucHAnix_BB_RPB.py" "$PICKED/jilv220__freqtrade-stuff__ClucHAnix_BB_RPB.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/ClucHAnix_BB_RPB_HO2.py" "$PICKED/jilv220__freqtrade-stuff__ClucHAnix_BB_RPB_HO2.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/BB_RPB_3c.py" "$PICKED/jilv220__freqtrade-stuff__BB_RPB_3c.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/MacheteV8bRallimod2.py" "$PICKED/jilv220__freqtrade-stuff__MacheteV8bRallimod2.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/LuxOSC.py" "$PICKED/jilv220__freqtrade-stuff__LuxOSC.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/RSIDivergence.py" "$PICKED/jilv220__freqtrade-stuff__RSIDivergence.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/gumbo1.py" "$PICKED/jilv220__freqtrade-stuff__gumbo1.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/Uptrend.py" "$PICKED/jilv220__freqtrade-stuff__Uptrend.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/ClucHAnix.py" "$PICKED/jilv220__freqtrade-stuff__ClucHAnix.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/GodStraNew_SMAonly.py" "$PICKED/jilv220__freqtrade-stuff__GodStraNew_SMAonly.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/KC_BB.py" "$PICKED/jilv220__freqtrade-stuff__KC_BB.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/VWAP.py" "$PICKED/jilv220__freqtrade-stuff__VWAP.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/adaptive.py" "$PICKED/jilv220__freqtrade-stuff__adaptive.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/WaveTrendStra.py" "$PICKED/jilv220__freqtrade-stuff__WaveTrendStra.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/SuperTrendPure.py" "$PICKED/jilv220__freqtrade-stuff__SuperTrendPure.py" 2>/dev/null || true
cp "jilv220__freqtrade-stuff/UziChan2.py" "$PICKED/jilv220__freqtrade-stuff__UziChan2.py" 2>/dev/null || true
[ -d "jinyan20240606__trade-stgs" ] || git clone --depth 1 "https://github.com/jinyan20240606/trade-stgs.git" "jinyan20240606__trade-stgs" || echo "FAILED jinyan20240606/trade-stgs"
cp "jinyan20240606__trade-stgs/user_data/strategies/futures/VolatilitySystemV13_Opt1.py" "$PICKED/jinyan20240606__trade-stgs__user_data__strategies__futures__VolatilitySystemV13_Opt1.py" 2>/dev/null || true
cp "jinyan20240606__trade-stgs/user_data/strategies/futures/VolatilitySystemV5.py" "$PICKED/jinyan20240606__trade-stgs__user_data__strategies__futures__VolatilitySystemV5.py" 2>/dev/null || true
cp "jinyan20240606__trade-stgs/user_data/strategies/futures/VolatilitySystemV5_Opt2.py" "$PICKED/jinyan20240606__trade-stgs__user_data__strategies__futures__VolatilitySystemV5_Opt2.py" 2>/dev/null || true
cp "jinyan20240606__trade-stgs/user_data/strategies/futures/VolatilitySystemV7_E.py" "$PICKED/jinyan20240606__trade-stgs__user_data__strategies__futures__VolatilitySystemV7_E.py" 2>/dev/null || true
[ -d "jinzheng8115__freqtrade-crypto-system" ] || git clone --depth 1 "https://github.com/jinzheng8115/freqtrade-crypto-system.git" "jinzheng8115__freqtrade-crypto-system" || echo "FAILED jinzheng8115/freqtrade-crypto-system"
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/SupertrendStrategy_Advanced.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__SupertrendStrategy_Advanced.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/strategies/SupertrendStrategy_Smart.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__strategies__SupertrendStrategy_Smart.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/strategies/SupertrendFuturesStrategyV4.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__strategies__SupertrendFuturesStrategyV4.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/AdaptiveStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__AdaptiveStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/CombinedStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__CombinedStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/SupertrendStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__SupertrendStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/SupertrendStrategy_Optimized.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__SupertrendStrategy_Optimized.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/MultiPairFuturesStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__MultiPairFuturesStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/SupertrendStrategyV3C.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__SupertrendStrategyV3C.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/MyFirstStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__MyFirstStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/HighFrequencyStrategyV1.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__HighFrequencyStrategyV1.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/InverseGridStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__InverseGridStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/GridFuturesStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__GridFuturesStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/GridStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__GridStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/MomentumStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__MomentumStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/MultiTFStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__MultiTFStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/RSIReversalStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__RSIReversalStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/MACDTrendStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__MACDTrendStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/BreakoutStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__BreakoutStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/SimpleInverseGridStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__SimpleInverseGridStrategy.py" 2>/dev/null || true
cp "jinzheng8115__freqtrade-crypto-system/user_data/strategies/BollingerBandsStrategy.py" "$PICKED/jinzheng8115__freqtrade-crypto-system__user_data__strategies__BollingerBandsStrategy.py" 2>/dev/null || true
[ -d "jojo232386__global-quant" ] || git clone --depth 1 "https://github.com/jojo232386/global-quant.git" "jojo232386__global-quant" || echo "FAILED jojo232386/global-quant"
cp "jojo232386__global-quant/user_data/strategies/LiveExecutionCanaryStrategy.py" "$PICKED/jojo232386__global-quant__user_data__strategies__LiveExecutionCanaryStrategy.py" 2>/dev/null || true
[ -d "jorgerance__freqtrade_strategies" ] || git clone --depth 1 "https://github.com/jorgerance/freqtrade_strategies.git" "jorgerance__freqtrade_strategies" || echo "FAILED jorgerance/freqtrade_strategies"
cp "jorgerance__freqtrade_strategies/NFI46Z.py" "$PICKED/jorgerance__freqtrade_strategies__NFI46Z.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NFI46Offset.py" "$PICKED/jorgerance__freqtrade_strategies__NFI46Offset.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NFI46OffsetHOA1.py" "$PICKED/jorgerance__freqtrade_strategies__NFI46OffsetHOA1.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NFI46.py" "$PICKED/jorgerance__freqtrade_strategies__NFI46.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NostalgiaForInfinityNext.py" "$PICKED/jorgerance__freqtrade_strategies__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NostalgiaForInfinityV5MultiOffsetAndHO2.py" "$PICKED/jorgerance__freqtrade_strategies__NostalgiaForInfinityV5MultiOffsetAndHO2.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NostalgiaForInfinityV4HO.py" "$PICKED/jorgerance__freqtrade_strategies__NostalgiaForInfinityV4HO.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/CryptoFrogNFIHO1A.py" "$PICKED/jorgerance__freqtrade_strategies__CryptoFrogNFIHO1A.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/CryptoFrogNFI.py" "$PICKED/jorgerance__freqtrade_strategies__CryptoFrogNFI.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/CryptoFrogOffset.py" "$PICKED/jorgerance__freqtrade_strategies__CryptoFrogOffset.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NFI46Frog.py" "$PICKED/jorgerance__freqtrade_strategies__NFI46Frog.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NFI46FrogZ.py" "$PICKED/jorgerance__freqtrade_strategies__NFI46FrogZ.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NFI4Frog.py" "$PICKED/jorgerance__freqtrade_strategies__NFI4Frog.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/CryptoFrogHO2.py" "$PICKED/jorgerance__freqtrade_strategies__CryptoFrogHO2.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/CryptoFrogHO2A.py" "$PICKED/jorgerance__freqtrade_strategies__CryptoFrogHO2A.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/CryptoFrogHO3A1.py" "$PICKED/jorgerance__freqtrade_strategies__CryptoFrogHO3A1.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/SMAOffsetProtectOptV1HO1.py" "$PICKED/jorgerance__freqtrade_strategies__SMAOffsetProtectOptV1HO1.py" 2>/dev/null || true
cp "jorgerance__freqtrade_strategies/NormalizerStrategyHO2.py" "$PICKED/jorgerance__freqtrade_strategies__NormalizerStrategyHO2.py" 2>/dev/null || true
[ -d "just-nilux__freqtrade_questdb" ] || git clone --depth 1 "https://github.com/just-nilux/freqtrade_questdb.git" "just-nilux__freqtrade_questdb" || echo "FAILED just-nilux/freqtrade_questdb"
cp "just-nilux__freqtrade_questdb/Consumer.py" "$PICKED/just-nilux__freqtrade_questdb__Consumer.py" 2>/dev/null || true
[ -d "justinbomber__freq_stgy" ] || git clone --depth 1 "https://github.com/justinbomber/freq_stgy.git" "justinbomber__freq_stgy" || echo "FAILED justinbomber/freq_stgy"
cp "justinbomber__freq_stgy/user_data/strategies/hyper_stgy.py" "$PICKED/justinbomber__freq_stgy__user_data__strategies__hyper_stgy.py" 2>/dev/null || true
cp "justinbomber__freq_stgy/user_data/strategies/justin_stgy.py" "$PICKED/justinbomber__freq_stgy__user_data__strategies__justin_stgy.py" 2>/dev/null || true
cp "justinbomber__freq_stgy/user_data/strategies/NostalgiaForInfinityX.py" "$PICKED/justinbomber__freq_stgy__user_data__strategies__NostalgiaForInfinityX.py" 2>/dev/null || true
[ -d "keithorange__FreqTradeCustomOrders" ] || git clone --depth 1 "https://github.com/keithorange/FreqTradeCustomOrders.git" "keithorange__FreqTradeCustomOrders" || echo "FAILED keithorange/FreqTradeCustomOrders"
cp "keithorange__FreqTradeCustomOrders/file_loading_strategy.py" "$PICKED/keithorange__FreqTradeCustomOrders__file_loading_strategy.py" 2>/dev/null || true
[ -d "keithorange__FreqTradeFileInterface" ] || git clone --depth 1 "https://github.com/keithorange/FreqTradeFileInterface.git" "keithorange__FreqTradeFileInterface" || echo "FAILED keithorange/FreqTradeFileInterface"
cp "keithorange__FreqTradeFileInterface/FreqtradeStrategy.py" "$PICKED/keithorange__FreqTradeFileInterface__FreqtradeStrategy.py" 2>/dev/null || true
[ -d "keithorange__HUGE_FreqTrade_Strategy_Collection" ] || git clone --depth 1 "https://github.com/keithorange/HUGE_FreqTrade_Strategy_Collection.git" "keithorange__HUGE_FreqTrade_Strategy_Collection" || echo "FAILED keithorange/HUGE_FreqTrade_Strategy_Collection"
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ReinforcedSmoothScalp.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ReinforcedSmoothScalp.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFI7MOHO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFI7MOHO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityV7_SMAv2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityV7_SMAv2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Combined_NFIv7_SMA_bAdBoY_20211204.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Combined_NFIv7_SMA_bAdBoY_20211204.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Combined_NFIv7_SMA_Rallipanos_20210707.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Combined_NFIv7_SMA_Rallipanos_20210707.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityV6HO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityV6HO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFINextMOHO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFINextMOHO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFI47V2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFI47V2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFI46.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFI46.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BigZ0307HO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BigZ0307HO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BigZ0407HO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BigZ0407HO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BigZ07Next.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BigZ07Next.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBMod1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBMod1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CoreStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CoreStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BinClucMadSMADevelop.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BinClucMadSMADevelop.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/true_lambo.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__true_lambo.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BcmbigzDevelop.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BcmbigzDevelop.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BinClucMadDevelop.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BinClucMadDevelop.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_BI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_BI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BinClucMadV1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BinClucMadV1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSLmeneguzzo.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSLmeneguzzo.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BigPete.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BigPete.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_RNG_VWAP.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_RNG_VWAP.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_RNG.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_RNG.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_RNG_TBS.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_RNG_TBS.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_RNG_TBS_GOLD.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_RNG_TBS_GOLD.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_c7c477d_20211030.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_c7c477d_20211030.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NASOSRv6_private_Reinuvader_20211121.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NASOSRv6_private_Reinuvader_20211121.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CombinedBinHAndClucV8XHO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CombinedBinHAndClucV8XHO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MultiMA_TSL3_Mod.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MultiMA_TSL3_Mod.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SMA_BBRSI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SMA_BBRSI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EI3v2_tag_cofi_green.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EI3v2_tag_cofi_green.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Seb.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Seb.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/DCBBBounce.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__DCBBBounce.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/PRICEFOLLOWINGX.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__PRICEFOLLOWINGX.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFI5MOHO_WIP_1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFI5MOHO_WIP_1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFI5MOHO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFI5MOHO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MarketChyperHyperStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MarketChyperHyperStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ElliotV7.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ElliotV7.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/PRICEFOLLOWING2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__PRICEFOLLOWING2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BigZ03.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BigZ03.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BigZ03HO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BigZ03HO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BcmbigzV1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BcmbigzV1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BigZ04HO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BigZ04HO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TrixV23Strategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TrixV23Strategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CBPete9.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CBPete9.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TrixV21Strategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TrixV21Strategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/custom.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__custom.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EMA50.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EMA50.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Bandtastic.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Bandtastic.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NotAnotherSMAOffsetStrategyX1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NotAnotherSMAOffsetStrategyX1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/fahmibah.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__fahmibah.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NASOSv5_mod1_DanMod.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NASOSv5_mod1_DanMod.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucHAnix_5m.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucHAnix_5m.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NotAnotherSMAOffsetStrategyModHO_LamineDz_20210901.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NotAnotherSMAOffsetStrategyModHO_LamineDz_20210901.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucHAnix.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucHAnix.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/UltimateMomentumIndicator.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__UltimateMomentumIndicator.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Supertrend.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Supertrend.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SwingHighToSky.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SwingHighToSky.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NASOSv5_mod1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NASOSv5_mod1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TrixV15Strategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TrixV15Strategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MADisplaceV3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MADisplaceV3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RalliV1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RalliV1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RalliV1_disable56.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RalliV1_disable56.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NotAnotherSMAOffsetStrategyHO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NotAnotherSMAOffsetStrategyHO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ElliotV8HO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ElliotV8HO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ElliotV8_original.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ElliotV8_original.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EMABreakout.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EMABreakout.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Momentumv2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Momentumv2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFI731_BUSD.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFI731_BUSD.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityNext.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFINextMultiOffsetAndHO2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFINextMultiOffsetAndHO2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Nostalgia.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Nostalgia.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_SMA_Tranz.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_SMA_Tranz.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityNext_ChangeToTower_V5_3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityNext_ChangeToTower_V5_3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_SMA_Tranz_TB_MOD.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_SMA_Tranz_TB_MOD.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_SMA_Tranz_TB_1_1_1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_SMA_Tranz_TB_1_1_1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RPB_TSL_Tranz.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RPB_TSL_Tranz.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucHAnix_BB_RPB_MOD_CTT.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucHAnix_BB_RPB_MOD_CTT.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucHAnix_BB_RPB_MOD_E0V1E_ROI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucHAnix_BB_RPB_MOD_E0V1E_ROI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucHAnix5m.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucHAnix5m.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityXw.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityXw.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ichiV1_Marius.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ichiV1_Marius.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Dyna_opti.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Dyna_opti.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NowoIchimoku1hV2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NowoIchimoku1hV2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NowoIchimoku5mV2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NowoIchimoku5mV2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FRAYSTRAT.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FRAYSTRAT.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBands.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBands.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/flawless_lambo.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__flawless_lambo.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TEMA.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TEMA.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CofiBitStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CofiBitStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MultiMA_TSL.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MultiMA_TSL.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FastSupertrendOpt.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FastSupertrendOpt.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FastSupertrend.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FastSupertrend.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/GodCard.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__GodCard.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SMAOffsetProtectOpt.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SMAOffsetProtectOpt.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SMAOffsetProtectOptV1Mod2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SMAOffsetProtectOptV1Mod2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SmoothOperator.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SmoothOperator.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/bestV2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__bestV2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ElliotV5HOMod3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ElliotV5HOMod3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SMAOffsetProtectOptV1_kkeue_20210619.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SMAOffsetProtectOptV1_kkeue_20210619.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SmoothScalp.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SmoothScalp.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/bbrsi1_strategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__bbrsi1_strategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/LuxOSC.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__LuxOSC.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ReinforcedQuickie.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ReinforcedQuickie.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CCIStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CCIStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucMay72018.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucMay72018.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Quickie.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Quickie.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Dracula.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Dracula.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBRSI4cust.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBRSI4cust.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Diamond.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Diamond.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MultiMa.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MultiMa.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BinHV27.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BinHV27.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Scalp.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Scalp.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/GodStraNew_SMAonly.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__GodStraNew_SMAonly.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/HarmonicDivergence.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__HarmonicDivergence.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/conny.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__conny.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Divergences.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Divergences.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SMAIP3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SMAIP3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/StrategyScalpingFast.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__StrategyScalpingFast.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EXPERIMENTAL_STRATEGY.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EXPERIMENTAL_STRATEGY.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/stoploss.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__stoploss.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Leveraged.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Leveraged.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Roth03.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Roth03.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SAR.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SAR.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RaposaDivergenceV1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RaposaDivergenceV1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/mark_strat_opt.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__mark_strat_opt.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityX2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityX2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MiniLambo.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MiniLambo.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Martin.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Martin.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/adxbbrsi2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__adxbbrsi2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MACDStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MACDStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/GodStraNew40.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__GodStraNew40.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/e6v34.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__e6v34.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TrixStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TrixStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SupertrendStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SupertrendStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MAC.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MAC.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Persia.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Persia.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/HyperStra_SMAOnly.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__HyperStra_SMAOnly.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/HyperStra_GSN_SMAOnly.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__HyperStra_GSN_SMAOnly.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/epretrace.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__epretrace.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Ichess.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Ichess.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/HourBasedStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__HourBasedStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Saturn5.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Saturn5.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/quantumfirst.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__quantumfirst.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/mark_strat.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__mark_strat.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Apollo11.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Apollo11.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/KC_BB.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__KC_BB.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BuyOnly.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BuyOnly.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ReinforcedAverageStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ReinforcedAverageStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Simple.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Simple.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/hlhb.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__hlhb.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/AverageStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__AverageStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CombinedBinHAndClucV5Hyperoptable.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CombinedBinHAndClucV5Hyperoptable.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/AlligatorStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__AlligatorStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/stratfib.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__stratfib.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CrossEMAStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CrossEMAStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBandsRSI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBandsRSI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BinHV45HO.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BinHV45HO.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Strategy001_custom_exit.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Strategy001_custom_exit.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CMCWinner.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CMCWinner.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CombinedBinHAndCluc.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CombinedBinHAndCluc.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EMASkipPump.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EMASkipPump.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/LookaheadStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__LookaheadStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Low_BB.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Low_BB.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FrostAuraRandomStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FrostAuraRandomStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ObeliskIM_v1_1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ObeliskIM_v1_1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/KAMACCIRSI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__KAMACCIRSI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Obelisk_Ichimoku_Slow_v1_3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Obelisk_Ichimoku_Slow_v1_3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Cluc5werk.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Cluc5werk.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Obelisk_TradePro_Ichi_v2_1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Obelisk_TradePro_Ichi_v2_1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CombinedBinHClucAndMADV3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CombinedBinHClucAndMADV3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/PrawnstarOBV.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__PrawnstarOBV.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Obelisk_3EMA_StochRSI_ATR.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Obelisk_3EMA_StochRSI_ATR.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Cluc4.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Cluc4.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/StochRSITEMA.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__StochRSITEMA.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBRSIS.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBRSIS.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/adaptive.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__adaptive.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FrostAuraM315mStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FrostAuraM315mStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FrostAuraM31hStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FrostAuraM31hStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CombinedBinHAndCluc2021Bull.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CombinedBinHAndCluc2021Bull.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ichiV1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ichiV1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EMABBRSI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EMABBRSI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Fakebuy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Fakebuy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/STRATEGY_RSI_BB_BOUNDS_CROSS.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__STRATEGY_RSI_BB_BOUNDS_CROSS.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucHAwerk.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucHAwerk.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityV7_7_2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityV7_7_2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NFIX_BB_RPB_c7c477d_20211030.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NFIX_BB_RPB_c7c477d_20211030.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityNext_maximizer.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityNext_maximizer.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityNextGen_TSL.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityNextGen_TSL.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/NostalgiaForInfinityNextGen.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__NostalgiaForInfinityNextGen.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RobotradingBody.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RobotradingBody.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/PowerTower.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__PowerTower.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBRSI3366.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBRSI3366.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RSIDirectionalWithTrendSlow.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RSIDirectionalWithTrendSlow.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Combined_Indicators.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Combined_Indicators.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucFiatSlow.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucFiatSlow.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TemaMaster3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TemaMaster3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/DD.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__DD.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_RSI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_RSI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/STRATEGY_RSI_BB_CROSS.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__STRATEGY_RSI_BB_CROSS.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FrostAuraM21hStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FrostAuraM21hStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MACD_TRIPLE_MA.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MACD_TRIPLE_MA.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/bbrsi4Freq.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__bbrsi4Freq.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FrostAuraM11hStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FrostAuraM11hStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RSI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RSI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Cci.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Cci.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TemaPure.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TemaPure.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Cluc7werk.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Cluc7werk.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ClucFiatROI.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ClucFiatROI.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RSIBB02.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RSIBB02.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Kamaflage.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Kamaflage.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Ichimoku_SenkouSpanCross.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Ichimoku_SenkouSpanCross.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BB_Strategy04.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BB_Strategy04.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TemaPureNeat.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TemaPureNeat.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/AlligatorStrat.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__AlligatorStrat.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/bbema.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__bbema.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/bb_rsi_opt_new.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__bb_rsi_opt_new.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBRSIOptim2020Strategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBRSIOptim2020Strategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBRSIStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBRSIStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Guacamole.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Guacamole.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/RSIDirectionalWithTrend.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__RSIDirectionalWithTrend.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MACDCrossoverWithTrend.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MACDCrossoverWithTrend.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FrostAuraM115mStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FrostAuraM115mStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBRSIOptimizedStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBRSIOptimizedStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBlower.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBlower.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/BBRSINaiveStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__BBRSINaiveStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MontrealStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MontrealStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ONUR.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ONUR.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Strategy001.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Strategy001.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ASDTSRockwellTrading.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ASDTSRockwellTrading.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/multi_tf.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__multi_tf.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SuperHV27.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SuperHV27.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/FixedRiskRewardLoss.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__FixedRiskRewardLoss.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/GodStra.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__GodStra.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/AlwaysBuy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__AlwaysBuy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TDSequentialStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TDSequentialStrategy.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/XtraThicc.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__XtraThicc.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EMAPriceCrossoverWithThreshold.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EMAPriceCrossoverWithThreshold.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Renko.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Renko.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/hansencandlepatternV1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__hansencandlepatternV1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/DIV_v1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__DIV_v1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Macd.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Macd.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Maro4hMacdSd.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Maro4hMacdSd.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/DoubleEMACrossoverWithTrend.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__DoubleEMACrossoverWithTrend.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/strato.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__strato.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ADX_15M_USDT2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ADX_15M_USDT2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/botbaby.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__botbaby.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ForexSignal.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ForexSignal.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EMAVolume.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EMAVolume.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/XebTradeStrat.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__XebTradeStrat.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/heikin.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__heikin.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SRsi.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SRsi.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/adx_opt_strat.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__adx_opt_strat.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Stavix2.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Stavix2.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Chandem.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Chandem.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/UziChan.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__UziChan.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ActionZone.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ActionZone.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/JustROCR5.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__JustROCR5.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/HansenSmaOffsetV1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__HansenSmaOffsetV1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Chandemtwo.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Chandemtwo.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/EMA_CROSSOVER_STRATEGY.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__EMA_CROSSOVER_STRATEGY.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Ichimoku.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Ichimoku.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/cryptohassle.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__cryptohassle.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/ObeliskRSI_v6_1.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__ObeliskRSI_v6_1.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Schism2MM.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Schism2MM.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Stinkfist.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Stinkfist.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/CustomStoplossWithPSAR.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__CustomStoplossWithPSAR.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/PumpDetector.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__PumpDetector.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/SlowPotato.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__SlowPotato.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/TenderEnter.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__TenderEnter.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Hacklemore3.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Hacklemore3.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/Schism.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__Schism.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/INSIDEUP.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__INSIDEUP.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/custom_sell.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__custom_sell.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/redditMA.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__redditMA.py" 2>/dev/null || true
cp "keithorange__HUGE_FreqTrade_Strategy_Collection/MomStrategy.py" "$PICKED/keithorange__HUGE_FreqTrade_Strategy_Collection__MomStrategy.py" 2>/dev/null || true
[ -d "kevenbazile__booki" ] || git clone --depth 1 "https://github.com/kevenbazile/booki.git" "kevenbazile__booki" || echo "FAILED kevenbazile/booki"
cp "kevenbazile__booki/SimplePortfolio.py" "$PICKED/kevenbazile__booki__SimplePortfolio.py" 2>/dev/null || true
[ -d "kitcoun__nautilustrader-config" ] || git clone --depth 1 "https://github.com/kitcoun/nautilustrader-config.git" "kitcoun__nautilustrader-config" || echo "FAILED kitcoun/nautilustrader-config"
cp "kitcoun__nautilustrader-config/intermediary/strategies/IStrategy.py" "$PICKED/kitcoun__nautilustrader-config__intermediary__strategies__IStrategy.py" 2>/dev/null || true
cp "kitcoun__nautilustrader-config/strategies/PrimeGainStrategy.py" "$PICKED/kitcoun__nautilustrader-config__strategies__PrimeGainStrategy.py" 2>/dev/null || true
[ -d "kowhi__Freqai-Strategy" ] || git clone --depth 1 "https://github.com/kowhi/Freqai-Strategy.git" "kowhi__Freqai-Strategy" || echo "FAILED kowhi/Freqai-Strategy"
cp "kowhi__Freqai-Strategy/strategies/ExampleLSTMStrategy_v1.py" "$PICKED/kowhi__Freqai-Strategy__strategies__ExampleLSTMStrategy_v1.py" 2>/dev/null || true
cp "kowhi__Freqai-Strategy/strategies/FreqaiStrategy.py" "$PICKED/kowhi__Freqai-Strategy__strategies__FreqaiStrategy.py" 2>/dev/null || true
[ -d "kowhi__flessner_freqtrade" ] || git clone --depth 1 "https://github.com/kowhi/flessner_freqtrade.git" "kowhi__flessner_freqtrade" || echo "FAILED kowhi/flessner_freqtrade"
cp "kowhi__flessner_freqtrade/user_data/strategies/seb.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__seb.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/nfi5mo.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__nfi5mo.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/nfi3.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__nfi3.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/nowoi2.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__nowoi2.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/bz04ho2.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__bz04ho2.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/nasos7.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__nasos7.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/nasmao.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__nasmao.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/e8.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__e8.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/ichi.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__ichi.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/ichix.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__ichix.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/ichib.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__ichib.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/ichit.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__ichit.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/ichiy.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__ichiy.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/smao.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__smao.py" 2>/dev/null || true
cp "kowhi__flessner_freqtrade/user_data/strategies/pobv.py" "$PICKED/kowhi__flessner_freqtrade__user_data__strategies__pobv.py" 2>/dev/null || true
[ -d "kyrypto__kdog-freqai-strats" ] || git clone --depth 1 "https://github.com/kyrypto/kdog-freqai-strats.git" "kyrypto__kdog-freqai-strats" || echo "FAILED kyrypto/kdog-freqai-strats"
cp "kyrypto__kdog-freqai-strats/user_data/strategies/RL_kdog_futures.py" "$PICKED/kyrypto__kdog-freqai-strats__user_data__strategies__RL_kdog_futures.py" 2>/dev/null || true
cp "kyrypto__kdog-freqai-strats/user_data/strategies/RL_kdog_spot.py" "$PICKED/kyrypto__kdog-freqai-strats__user_data__strategies__RL_kdog_spot.py" 2>/dev/null || true
[ -d "lavaalone__freqtrade-backtest" ] || git clone --depth 1 "https://github.com/lavaalone/freqtrade-backtest.git" "lavaalone__freqtrade-backtest" || echo "FAILED lavaalone/freqtrade-backtest"
cp "lavaalone__freqtrade-backtest/strategies/MACDRSI200.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__MACDRSI200.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/MACD_EMA.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__MACD_EMA.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/MACD_TRI_EMA.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__MACD_TRI_EMA.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/AdxSmas.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__AdxSmas.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/BbandRsi.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__BbandRsi.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/JustROCR.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__JustROCR.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/ADX_15M_USDT.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__ADX_15M_USDT.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/MFI.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__MFI.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/Chispei.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__Chispei.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/TechnicalExampleStrategy.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__TechnicalExampleStrategy.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/BinHV45.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__BinHV45.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/AverageStrategy.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__AverageStrategy.py" 2>/dev/null || true
cp "lavaalone__freqtrade-backtest/strategies/ADXMomentum.py" "$PICKED/lavaalone__freqtrade-backtest__strategies__ADXMomentum.py" 2>/dev/null || true
[ -d "liquidmind313__freqtrade-algos" ] || git clone --depth 1 "https://github.com/liquidmind313/freqtrade-algos.git" "liquidmind313__freqtrade-algos" || echo "FAILED liquidmind313/freqtrade-algos"
cp "liquidmind313__freqtrade-algos/BB_RPB_TSL.py" "$PICKED/liquidmind313__freqtrade-algos__BB_RPB_TSL.py" 2>/dev/null || true
cp "liquidmind313__freqtrade-algos/NASOSv5_mod1sl.py" "$PICKED/liquidmind313__freqtrade-algos__NASOSv5_mod1sl.py" 2>/dev/null || true
cp "liquidmind313__freqtrade-algos/BB_RPB_TSL_SMA_Tranz_TB.py" "$PICKED/liquidmind313__freqtrade-algos__BB_RPB_TSL_SMA_Tranz_TB.py" 2>/dev/null || true
cp "liquidmind313__freqtrade-algos/BB_RPB_TSL_SMA_Tranz.py" "$PICKED/liquidmind313__freqtrade-algos__BB_RPB_TSL_SMA_Tranz.py" 2>/dev/null || true
cp "liquidmind313__freqtrade-algos/NFIXMod1.3_TraNz.py" "$PICKED/liquidmind313__freqtrade-algos__NFIXMod1.3_TraNz.py" 2>/dev/null || true
[ -d "liquidmind313__freqtrade_set" ] || git clone --depth 1 "https://github.com/liquidmind313/freqtrade_set.git" "liquidmind313__freqtrade_set" || echo "FAILED liquidmind313/freqtrade_set"
cp "liquidmind313__freqtrade_set/BB_RPB_TSL/BB_RPB_TSL.py" "$PICKED/liquidmind313__freqtrade_set__BB_RPB_TSL__BB_RPB_TSL.py" 2>/dev/null || true
cp "liquidmind313__freqtrade_set/antipump/NASOSv5_antipump.py" "$PICKED/liquidmind313__freqtrade_set__antipump__NASOSv5_antipump.py" 2>/dev/null || true
cp "liquidmind313__freqtrade_set/NFi-731-BUSD/NostalgiaForInfinityNext.py" "$PICKED/liquidmind313__freqtrade_set__NFi-731-BUSD__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "liquidmind313__freqtrade_set/BB_RPB_TSL/ClucHAnix_BB_RPB_MOD2.py" "$PICKED/liquidmind313__freqtrade_set__BB_RPB_TSL__ClucHAnix_BB_RPB_MOD2.py" 2>/dev/null || true
cp "liquidmind313__freqtrade_set/Clucha E01VE/ClucHAnix.py" "$PICKED/liquidmind313__freqtrade_set__Clucha E01VE__ClucHAnix.py" 2>/dev/null || true
cp "liquidmind313__freqtrade_set/BB_RPB_TSL/NFIX_BB_RPB.py" "$PICKED/liquidmind313__freqtrade_set__BB_RPB_TSL__NFIX_BB_RPB.py" 2>/dev/null || true
[ -d "loewensteinph__ft_grafana" ] || git clone --depth 1 "https://github.com/loewensteinph/ft_grafana.git" "loewensteinph__ft_grafana" || echo "FAILED loewensteinph/ft_grafana"
cp "loewensteinph__ft_grafana/user_data/strategies/Combined_NFIv7_SMA.py" "$PICKED/loewensteinph__ft_grafana__user_data__strategies__Combined_NFIv7_SMA.py" 2>/dev/null || true
cp "loewensteinph__ft_grafana/user_data/strategies/Combined_NFIv6_SMA.py" "$PICKED/loewensteinph__ft_grafana__user_data__strategies__Combined_NFIv6_SMA.py" 2>/dev/null || true
cp "loewensteinph__ft_grafana/user_data/strategies/NostalgiaForInfinityV6.py" "$PICKED/loewensteinph__ft_grafana__user_data__strategies__NostalgiaForInfinityV6.py" 2>/dev/null || true
cp "loewensteinph__ft_grafana/user_data/strategies/BigZ04.py" "$PICKED/loewensteinph__ft_grafana__user_data__strategies__BigZ04.py" 2>/dev/null || true
cp "loewensteinph__ft_grafana/user_data/strategies/CombinedBinHClucAndMADV9.py" "$PICKED/loewensteinph__ft_grafana__user_data__strategies__CombinedBinHClucAndMADV9.py" 2>/dev/null || true
[ -d "lovehedy24__TRADING" ] || git clone --depth 1 "https://github.com/lovehedy24/TRADING.git" "lovehedy24__TRADING" || echo "FAILED lovehedy24/TRADING"
cp "lovehedy24__TRADING/DD.py" "$PICKED/lovehedy24__TRADING__DD.py" 2>/dev/null || true
cp "lovehedy24__TRADING/Donchian.py" "$PICKED/lovehedy24__TRADING__Donchian.py" 2>/dev/null || true
[ -d "luisSsalazar__algoritmos-freqtrade" ] || git clone --depth 1 "https://github.com/luisSsalazar/algoritmos-freqtrade.git" "luisSsalazar__algoritmos-freqtrade" || echo "FAILED luisSsalazar/algoritmos-freqtrade"
cp "luisSsalazar__algoritmos-freqtrade/user_data/strategies/London_Asian_Breakout.py" "$PICKED/luisSsalazar__algoritmos-freqtrade__user_data__strategies__London_Asian_Breakout.py" 2>/dev/null || true
cp "luisSsalazar__algoritmos-freqtrade/user_data/strategies/ICT_NY_Killzone.py" "$PICKED/luisSsalazar__algoritmos-freqtrade__user_data__strategies__ICT_NY_Killzone.py" 2>/dev/null || true
[ -d "lythanh24__OSIRIS_TRADE" ] || git clone --depth 1 "https://github.com/lythanh24/OSIRIS_TRADE.git" "lythanh24__OSIRIS_TRADE" || echo "FAILED lythanh24/OSIRIS_TRADE"
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisUltimateStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisUltimateStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisGoldDT.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisGoldDT.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisGold.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisGold.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisResearchStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisResearchStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisPhantomStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisPhantomStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisDayTradeStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisDayTradeStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisDayTradeV2.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisDayTradeV2.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisHyperScalp.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisHyperScalp.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisNexusStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisNexusStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisSniper10.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisSniper10.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisFlowDT.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisFlowDT.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisElliottStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisElliottStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisNeelyStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisNeelyStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisPrometheusV3Strategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisPrometheusV3Strategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisXRSI.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisXRSI.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisSqueeze.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisSqueeze.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisGenesisStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisGenesisStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisDNA.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisDNA.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisFlow.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisFlow.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisScalper.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisScalper.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisSwing.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisSwing.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisMultiScalp.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisMultiScalp.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisFunnelV3.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisFunnelV3.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisFunnelV3Trail.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisFunnelV3Trail.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisPrimus.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisPrimus.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisFunnelStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisFunnelStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisPrometheusStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisPrometheusStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisPrometheusV2Strategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisPrometheusV2Strategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisXRSI_debug.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisXRSI_debug.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisSwing4H.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisSwing4H.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisShort.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisShort.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisOmegaStrategy.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisOmegaStrategy.py" 2>/dev/null || true
cp "lythanh24__OSIRIS_TRADE/user_data/strategies/OsirisDailyV1.py" "$PICKED/lythanh24__OSIRIS_TRADE__user_data__strategies__OsirisDailyV1.py" 2>/dev/null || true
[ -d "mancas21__BACKTEST" ] || git clone --depth 1 "https://github.com/mancas21/BACKTEST.git" "mancas21__BACKTEST" || echo "FAILED mancas21/BACKTEST"
cp "mancas21__BACKTEST/code/OrderFlowRealScalp.py" "$PICKED/mancas21__BACKTEST__code__OrderFlowRealScalp.py" 2>/dev/null || true
[ -d "marcellinamichie291__trading_bot_server1" ] || git clone --depth 1 "https://github.com/marcellinamichie291/trading_bot_server1.git" "marcellinamichie291__trading_bot_server1" || echo "FAILED marcellinamichie291/trading_bot_server1"
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/wtc.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__wtc.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/SmartTA.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__SmartTA.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/GodStraNew.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__GodStraNew.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/Zeus.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__Zeus.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/Strategy004.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__Strategy004.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/ReinforcedAverageStrategy.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__ReinforcedAverageStrategy.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/DevilStra.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__DevilStra.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/user_data/strategies/TechnicalExampleStrategy.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__user_data__strategies__TechnicalExampleStrategy.py" 2>/dev/null || true
cp "marcellinamichie291__trading_bot_server1/freqtrade/strategy/interface.py" "$PICKED/marcellinamichie291__trading_bot_server1__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "marcosrioj__cryptosignal" ] || git clone --depth 1 "https://github.com/marcosrioj/cryptosignal.git" "marcosrioj__cryptosignal" || echo "FAILED marcosrioj/cryptosignal"
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-stuff/test.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-stuff__test.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/Oversold5m.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__Oversold5m.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/Oversold1h.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__Oversold1h.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-stuff/ElliotV8_original_ichiv3.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-stuff__ElliotV8_original_ichiv3.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-stuff/MultiMA_TSL.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-stuff__MultiMA_TSL.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-stuff/SMAOffsetProtectOptV1.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-stuff__SMAOffsetProtectOptV1.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/Strategy004.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__Strategy004.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/Scalp.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__Scalp.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-strategies/berlinguyinca/BinHV45 copy.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-strategies__berlinguyinca__BinHV45 copy.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-strategies/HourBasedStrategy.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-strategies__HourBasedStrategy.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/NFIX_BB_RPB.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__NFIX_BB_RPB.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/NostalgiaForInfinityNext.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/NostalgiaForInfinityNextGen.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__NostalgiaForInfinityNextGen.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-strategies-that-work/RSIDirectionalWithTrendSlow.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-strategies-that-work__RSIDirectionalWithTrendSlow.py" 2>/dev/null || true
cp "marcosrioj__cryptosignal/user_data/strategies/freqtrade-stuff/BBRSI.py" "$PICKED/marcosrioj__cryptosignal__user_data__strategies__freqtrade-stuff__BBRSI.py" 2>/dev/null || true
[ -d "marcosrioj__cryptotrader" ] || git clone --depth 1 "https://github.com/marcosrioj/cryptotrader.git" "marcosrioj__cryptotrader" || echo "FAILED marcosrioj/cryptotrader"
cp "marcosrioj__cryptotrader/user_data/strategies/BollingerSqueezeScalpStrategy.py" "$PICKED/marcosrioj__cryptotrader__user_data__strategies__BollingerSqueezeScalpStrategy.py" 2>/dev/null || true
cp "marcosrioj__cryptotrader/user_data/strategies/EMAScalpingStrategy.py" "$PICKED/marcosrioj__cryptotrader__user_data__strategies__EMAScalpingStrategy.py" 2>/dev/null || true
[ -d "metinbarut__lstm" ] || git clone --depth 1 "https://github.com/metinbarut/lstm.git" "metinbarut__lstm" || echo "FAILED metinbarut/lstm"
cp "metinbarut__lstm/tankai_rev_lstm/user_data/strategies/TankAiRevivalFuturesNew.py" "$PICKED/metinbarut__lstm__tankai_rev_lstm__user_data__strategies__TankAiRevivalFuturesNew.py" 2>/dev/null || true
[ -d "mfaupel95__OmniMAKS" ] || git clone --depth 1 "https://github.com/mfaupel95/OmniMAKS.git" "mfaupel95__OmniMAKS" || echo "FAILED mfaupel95/OmniMAKS"
cp "mfaupel95__OmniMAKS/Agenten/Handel/freqtrade/user_data/strategies/BtcRegimeKurz.py" "$PICKED/mfaupel95__OmniMAKS__Agenten__Handel__freqtrade__user_data__strategies__BtcRegimeKurz.py" 2>/dev/null || true
cp "mfaupel95__OmniMAKS/Agenten/Handel/freqtrade/user_data/strategies/ema_cross.py" "$PICKED/mfaupel95__OmniMAKS__Agenten__Handel__freqtrade__user_data__strategies__ema_cross.py" 2>/dev/null || true
cp "mfaupel95__OmniMAKS/Agenten/Handel/freqtrade/user_data/strategies/MoonDevTradingAgent.py" "$PICKED/mfaupel95__OmniMAKS__Agenten__Handel__freqtrade__user_data__strategies__MoonDevTradingAgent.py" 2>/dev/null || true
cp "mfaupel95__OmniMAKS/Agenten/Handel/freqtrade/user_data/strategies/MoonDevTopMovers.py" "$PICKED/mfaupel95__OmniMAKS__Agenten__Handel__freqtrade__user_data__strategies__MoonDevTopMovers.py" 2>/dev/null || true
cp "mfaupel95__OmniMAKS/Agenten/Handel/freqtrade/user_data/strategies/MoonDevMarketRegime.py" "$PICKED/mfaupel95__OmniMAKS__Agenten__Handel__freqtrade__user_data__strategies__MoonDevMarketRegime.py" 2>/dev/null || true
cp "mfaupel95__OmniMAKS/Agenten/Handel/freqtrade/user_data/strategies/HausSpur.py" "$PICKED/mfaupel95__OmniMAKS__Agenten__Handel__freqtrade__user_data__strategies__HausSpur.py" 2>/dev/null || true
[ -d "mfzhang__20250613_DUO-AI-TradingBot" ] || git clone --depth 1 "https://github.com/mfzhang/20250613_DUO-AI-TradingBot.git" "mfzhang__20250613_DUO-AI-TradingBot" || echo "FAILED mfzhang/20250613_DUO-AI-TradingBot"
cp "mfzhang__20250613_DUO-AI-TradingBot/strategies/DUOAI_Strategy.py" "$PICKED/mfzhang__20250613_DUO-AI-TradingBot__strategies__DUOAI_Strategy.py" 2>/dev/null || true
[ -d "mfzhang__20251011-btc-trading-system" ] || git clone --depth 1 "https://github.com/mfzhang/20251011-btc-trading-system.git" "mfzhang__20251011-btc-trading-system" || echo "FAILED mfzhang/20251011-btc-trading-system"
cp "mfzhang__20251011-btc-trading-system/services/freqtrade-integration/strategy.py" "$PICKED/mfzhang__20251011-btc-trading-system__services__freqtrade-integration__strategy.py" 2>/dev/null || true
[ -d "mfzhang__20251202-Crypto-Orchestrator" ] || git clone --depth 1 "https://github.com/mfzhang/20251202-Crypto-Orchestrator.git" "mfzhang__20251202-Crypto-Orchestrator" || echo "FAILED mfzhang/20251202-Crypto-Orchestrator"
cp "mfzhang__20251202-Crypto-Orchestrator/server/integrations/user_data/strategies/SimpleStrategy.py" "$PICKED/mfzhang__20251202-Crypto-Orchestrator__server__integrations__user_data__strategies__SimpleStrategy.py" 2>/dev/null || true
[ -d "michael-fourie__freqtrade_bot" ] || git clone --depth 1 "https://github.com/michael-fourie/freqtrade_bot.git" "michael-fourie__freqtrade_bot" || echo "FAILED michael-fourie/freqtrade_bot"
cp "michael-fourie__freqtrade_bot/BbAndRsi_USDT/BbandRsiRolling.py" "$PICKED/michael-fourie__freqtrade_bot__BbAndRsi_USDT__BbandRsiRolling.py" 2>/dev/null || true
cp "michael-fourie__freqtrade_bot/CombinedBinHAndCluc_BTC/CombinedBinHAndCluc.py" "$PICKED/michael-fourie__freqtrade_bot__CombinedBinHAndCluc_BTC__CombinedBinHAndCluc.py" 2>/dev/null || true
cp "michael-fourie__freqtrade_bot/BbAndRsi_USDT/BBandRsiHyperopt.py" "$PICKED/michael-fourie__freqtrade_bot__BbAndRsi_USDT__BBandRsiHyperopt.py" 2>/dev/null || true
cp "michael-fourie__freqtrade_bot/CombinedBinHAndCluc_BTC/CombinedBinHAndClucOpt.py" "$PICKED/michael-fourie__freqtrade_bot__CombinedBinHAndCluc_BTC__CombinedBinHAndClucOpt.py" 2>/dev/null || true
[ -d "michealt17__run-freqtrade-docker" ] || git clone --depth 1 "https://github.com/michealt17/run-freqtrade-docker.git" "michealt17__run-freqtrade-docker" || echo "FAILED michealt17/run-freqtrade-docker"
cp "michealt17__run-freqtrade-docker/strategies/bbrsi.py" "$PICKED/michealt17__run-freqtrade-docker__strategies__bbrsi.py" 2>/dev/null || true
[ -d "mikdelac__freqtrade-strategies" ] || git clone --depth 1 "https://github.com/mikdelac/freqtrade-strategies.git" "mikdelac__freqtrade-strategies" || echo "FAILED mikdelac/freqtrade-strategies"
cp "mikdelac__freqtrade-strategies/strategies/power_tower.py" "$PICKED/mikdelac__freqtrade-strategies__strategies__power_tower.py" 2>/dev/null || true
[ -d "mkajnar__FreqAI_DAILY" ] || git clone --depth 1 "https://github.com/mkajnar/FreqAI_DAILY.git" "mkajnar__FreqAI_DAILY" || echo "FAILED mkajnar/FreqAI_DAILY"
cp "mkajnar__FreqAI_DAILY/DailyBuyStrategy3_5_JPA_TEMPLATE.py" "$PICKED/mkajnar__FreqAI_DAILY__DailyBuyStrategy3_5_JPA_TEMPLATE.py" 2>/dev/null || true
[ -d "mkajnar__WolfStrategy" ] || git clone --depth 1 "https://github.com/mkajnar/WolfStrategy.git" "mkajnar__WolfStrategy" || echo "FAILED mkajnar/WolfStrategy"
cp "mkajnar__WolfStrategy/user_data/strategies/WolfStrategyV1_simple.py" "$PICKED/mkajnar__WolfStrategy__user_data__strategies__WolfStrategyV1_simple.py" 2>/dev/null || true
cp "mkajnar__WolfStrategy/user_data/strategies/WolfStrategyV1_v2.py" "$PICKED/mkajnar__WolfStrategy__user_data__strategies__WolfStrategyV1_v2.py" 2>/dev/null || true
cp "mkajnar__WolfStrategy/WolfStrategyV1.py" "$PICKED/mkajnar__WolfStrategy__WolfStrategyV1.py" 2>/dev/null || true
[ -d "mlsys-io__PortfolioBench" ] || git clone --depth 1 "https://github.com/mlsys-io/PortfolioBench.git" "mlsys-io__PortfolioBench" || echo "FAILED mlsys-io/PortfolioBench"
cp "mlsys-io__PortfolioBench/strategy/CciMeanReversionStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__CciMeanReversionStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/KeltnerChannelStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__KeltnerChannelStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/MoneyFlowStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__MoneyFlowStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/WilliamsRStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__WilliamsRStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/AroonTrendStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__AroonTrendStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/TrixSignalStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__TrixSignalStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/MacdZeroCrossStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__MacdZeroCrossStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/BopTrendStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__BopTrendStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/PpoMomentumStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__PpoMomentumStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/BollingerBounceStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__BollingerBounceStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/ChaikinMoneyFlowStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__ChaikinMoneyFlowStrategy.py" 2>/dev/null || true
cp "mlsys-io__PortfolioBench/strategy/GoldenCrossStrategy.py" "$PICKED/mlsys-io__PortfolioBench__strategy__GoldenCrossStrategy.py" 2>/dev/null || true
[ -d "mmartel86__freqtrade-setup" ] || git clone --depth 1 "https://github.com/mmartel86/freqtrade-setup.git" "mmartel86__freqtrade-setup" || echo "FAILED mmartel86/freqtrade-setup"
cp "mmartel86__freqtrade-setup/strategies/FreqaiStrategy_v2.py" "$PICKED/mmartel86__freqtrade-setup__strategies__FreqaiStrategy_v2.py" 2>/dev/null || true
[ -d "modidhaval112__freqtrade-bot-dry-run" ] || git clone --depth 1 "https://github.com/modidhaval112/freqtrade-bot-dry-run.git" "modidhaval112__freqtrade-bot-dry-run" || echo "FAILED modidhaval112/freqtrade-bot-dry-run"
cp "modidhaval112__freqtrade-bot-dry-run/ft_userdata/user_data/strategies/NostalgiaForInfinityNext.py" "$PICKED/modidhaval112__freqtrade-bot-dry-run__ft_userdata__user_data__strategies__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "modidhaval112__freqtrade-bot-dry-run/ft_userdata/user_data/strategies/NostalgiaForInfinityX.py" "$PICKED/modidhaval112__freqtrade-bot-dry-run__ft_userdata__user_data__strategies__NostalgiaForInfinityX.py" 2>/dev/null || true
[ -d "modster__freqtrade-macd" ] || git clone --depth 1 "https://github.com/modster/freqtrade-macd.git" "modster__freqtrade-macd" || echo "FAILED modster/freqtrade-macd"
cp "modster__freqtrade-macd/user_data/strategies/big-mac-d.py" "$PICKED/modster__freqtrade-macd__user_data__strategies__big-mac-d.py" 2>/dev/null || true
[ -d "morningtrading__tradeDNA" ] || git clone --depth 1 "https://github.com/morningtrading/tradeDNA.git" "morningtrading__tradeDNA" || echo "FAILED morningtrading/tradeDNA"
cp "morningtrading__tradeDNA/strategies/TradeDNA.py" "$PICKED/morningtrading__tradeDNA__strategies__TradeDNA.py" 2>/dev/null || true
[ -d "mygirl8893__freqtrade" ] || git clone --depth 1 "https://github.com/mygirl8893/freqtrade.git" "mygirl8893__freqtrade" || echo "FAILED mygirl8893/freqtrade"
cp "mygirl8893__freqtrade/freqtrade/strategy/interface.py" "$PICKED/mygirl8893__freqtrade__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "n5trhmstc7-collab__freqtrade-vpa80" ] || git clone --depth 1 "https://github.com/n5trhmstc7-collab/freqtrade-vpa80.git" "n5trhmstc7-collab__freqtrade-vpa80" || echo "FAILED n5trhmstc7-collab/freqtrade-vpa80"
cp "n5trhmstc7-collab__freqtrade-vpa80/strategies/VPA80.py" "$PICKED/n5trhmstc7-collab__freqtrade-vpa80__strategies__VPA80.py" 2>/dev/null || true
cp "n5trhmstc7-collab__freqtrade-vpa80/strategies/VPA70_NFI_PRO.py" "$PICKED/n5trhmstc7-collab__freqtrade-vpa80__strategies__VPA70_NFI_PRO.py" 2>/dev/null || true
[ -d "nishu88__freqtrade" ] || git clone --depth 1 "https://github.com/nishu88/freqtrade.git" "nishu88__freqtrade" || echo "FAILED nishu88/freqtrade"
cp "nishu88__freqtrade/freqtrade/strategy/interface.py" "$PICKED/nishu88__freqtrade__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "nmenescardi__some_freqtrade_stuff" ] || git clone --depth 1 "https://github.com/nmenescardi/some_freqtrade_stuff.git" "nmenescardi__some_freqtrade_stuff" || echo "FAILED nmenescardi/some_freqtrade_stuff"
cp "nmenescardi__some_freqtrade_stuff/strategies/04_CombinedBinHAndClucV8.py" "$PICKED/nmenescardi__some_freqtrade_stuff__strategies__04_CombinedBinHAndClucV8.py" 2>/dev/null || true
cp "nmenescardi__some_freqtrade_stuff/strategies/01_CombinedBinHAndClucV7_OPT.py" "$PICKED/nmenescardi__some_freqtrade_stuff__strategies__01_CombinedBinHAndClucV7_OPT.py" 2>/dev/null || true
cp "nmenescardi__some_freqtrade_stuff/strategies/08_NostalgiaForInfinityV2_OPT.py" "$PICKED/nmenescardi__some_freqtrade_stuff__strategies__08_NostalgiaForInfinityV2_OPT.py" 2>/dev/null || true
cp "nmenescardi__some_freqtrade_stuff/strategies/06_CombinedBinHAndClucV9.py" "$PICKED/nmenescardi__some_freqtrade_stuff__strategies__06_CombinedBinHAndClucV9.py" 2>/dev/null || true
cp "nmenescardi__some_freqtrade_stuff/strategies/05_CombinedBinHAndClucV6H.py" "$PICKED/nmenescardi__some_freqtrade_stuff__strategies__05_CombinedBinHAndClucV6H.py" 2>/dev/null || true
cp "nmenescardi__some_freqtrade_stuff/strategies/05_CombinedBinHAndClucV6H_OPT.py" "$PICKED/nmenescardi__some_freqtrade_stuff__strategies__05_CombinedBinHAndClucV6H_OPT.py" 2>/dev/null || true
cp "nmenescardi__some_freqtrade_stuff/strategies/09_SMAOffsetProtectOptV0.py" "$PICKED/nmenescardi__some_freqtrade_stuff__strategies__09_SMAOffsetProtectOptV0.py" 2>/dev/null || true
[ -d "notoriousBLP__freqtrade_and_freqtrade_accessories" ] || git clone --depth 1 "https://github.com/notoriousBLP/freqtrade_and_freqtrade_accessories.git" "notoriousBLP__freqtrade_and_freqtrade_accessories" || echo "FAILED notoriousBLP/freqtrade_and_freqtrade_accessories"
cp "notoriousBLP__freqtrade_and_freqtrade_accessories/strategies/flawless_lambo.py" "$PICKED/notoriousBLP__freqtrade_and_freqtrade_accessories__strategies__flawless_lambo.py" 2>/dev/null || true
[ -d "ntsd__freqtrade-configs" ] || git clone --depth 1 "https://github.com/ntsd/freqtrade-configs.git" "ntsd__freqtrade-configs" || echo "FAILED ntsd/freqtrade-configs"
cp "ntsd__freqtrade-configs/strategies/BelieveInCoin.py" "$PICKED/ntsd__freqtrade-configs__strategies__BelieveInCoin.py" 2>/dev/null || true
cp "ntsd__freqtrade-configs/legacy/btc/GodStraNew7/GodStraNew7.py" "$PICKED/ntsd__freqtrade-configs__legacy__btc__GodStraNew7__GodStraNew7.py" 2>/dev/null || true
cp "ntsd__freqtrade-configs/legacy/btc/pre_train_all_indicator.py" "$PICKED/ntsd__freqtrade-configs__legacy__btc__pre_train_all_indicator.py" 2>/dev/null || true
cp "ntsd__freqtrade-configs/legacy/usdt/MyStrategyNew/MyStrategyNew.py" "$PICKED/ntsd__freqtrade-configs__legacy__usdt__MyStrategyNew__MyStrategyNew.py" 2>/dev/null || true
cp "ntsd__freqtrade-configs/legacy/btc/DevilStra2/DevilStra2.py" "$PICKED/ntsd__freqtrade-configs__legacy__btc__DevilStra2__DevilStra2.py" 2>/dev/null || true
[ -d "nvmh0103__trading-bot" ] || git clone --depth 1 "https://github.com/nvmh0103/trading-bot.git" "nvmh0103__trading-bot" || echo "FAILED nvmh0103/trading-bot"
cp "nvmh0103__trading-bot/user_data/strategies/cavendish.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__cavendish.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/multiMA.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__multiMA.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/machete_v8.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__machete_v8.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/ichi_v1-hyperopt.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__ichi_v1-hyperopt.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/obelisk_ichimoku.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__obelisk_ichimoku.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/clucMay.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__clucMay.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/ichi_v1-new-2.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__ichi_v1-new-2.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/macd_strategy.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__macd_strategy.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/awesome_macd.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__awesome_macd.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/ichi_v1.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__ichi_v1.py" 2>/dev/null || true
cp "nvmh0103__trading-bot/user_data/strategies/ichi_v2.py" "$PICKED/nvmh0103__trading-bot__user_data__strategies__ichi_v2.py" 2>/dev/null || true
[ -d "obseries__freqtrade-cqs" ] || git clone --depth 1 "https://github.com/obseries/freqtrade-cqs.git" "obseries__freqtrade-cqs" || echo "FAILED obseries/freqtrade-cqs"
cp "obseries__freqtrade-cqs/CQSStrategy.py" "$PICKED/obseries__freqtrade-cqs__CQSStrategy.py" 2>/dev/null || true
[ -d "obseries__freqtrade-savannah" ] || git clone --depth 1 "https://github.com/obseries/freqtrade-savannah.git" "obseries__freqtrade-savannah" || echo "FAILED obseries/freqtrade-savannah"
cp "obseries__freqtrade-savannah/Savannah.py" "$PICKED/obseries__freqtrade-savannah__Savannah.py" 2>/dev/null || true
[ -d "obseries__freqtrade-strategy-ichiv1" ] || git clone --depth 1 "https://github.com/obseries/freqtrade-strategy-ichiv1.git" "obseries__freqtrade-strategy-ichiv1" || echo "FAILED obseries/freqtrade-strategy-ichiv1"
cp "obseries__freqtrade-strategy-ichiv1/user_data/strategies/ichiV1.py" "$PICKED/obseries__freqtrade-strategy-ichiv1__user_data__strategies__ichiV1.py" 2>/dev/null || true
cp "obseries__freqtrade-strategy-ichiv1/user_data/strategies/proton.py" "$PICKED/obseries__freqtrade-strategy-ichiv1__user_data__strategies__proton.py" 2>/dev/null || true
[ -d "obseries__freqtrade-strategy-leveraged" ] || git clone --depth 1 "https://github.com/obseries/freqtrade-strategy-leveraged.git" "obseries__freqtrade-strategy-leveraged" || echo "FAILED obseries/freqtrade-strategy-leveraged"
cp "obseries__freqtrade-strategy-leveraged/experimental/NostalgiaForInfinityX2.py" "$PICKED/obseries__freqtrade-strategy-leveraged__experimental__NostalgiaForInfinityX2.py" 2>/dev/null || true
cp "obseries__freqtrade-strategy-leveraged/Leveraged.py" "$PICKED/obseries__freqtrade-strategy-leveraged__Leveraged.py" 2>/dev/null || true
[ -d "obseries__freqtrade-strategy-reinforcedquickie" ] || git clone --depth 1 "https://github.com/obseries/freqtrade-strategy-reinforcedquickie.git" "obseries__freqtrade-strategy-reinforcedquickie" || echo "FAILED obseries/freqtrade-strategy-reinforcedquickie"
cp "obseries__freqtrade-strategy-reinforcedquickie/NostalgiaForInfinityX.py" "$PICKED/obseries__freqtrade-strategy-reinforcedquickie__NostalgiaForInfinityX.py" 2>/dev/null || true
[ -d "olcayozz__crypto_trading_bot" ] || git clone --depth 1 "https://github.com/olcayozz/crypto_trading_bot.git" "olcayozz__crypto_trading_bot" || echo "FAILED olcayozz/crypto_trading_bot"
cp "olcayozz__crypto_trading_bot/services/freqtrade/user_data/strategies/AgentStrategy.py" "$PICKED/olcayozz__crypto_trading_bot__services__freqtrade__user_data__strategies__AgentStrategy.py" 2>/dev/null || true
[ -d "omarsy__dracula" ] || git clone --depth 1 "https://github.com/omarsy/dracula.git" "omarsy__dracula" || echo "FAILED omarsy/dracula"
cp "omarsy__dracula/Dracula.py" "$PICKED/omarsy__dracula__Dracula.py" 2>/dev/null || true
[ -d "otreewen2020__freqtrade-stragies-nw" ] || git clone --depth 1 "https://github.com/otreewen2020/freqtrade-stragies-nw.git" "otreewen2020__freqtrade-stragies-nw" || echo "FAILED otreewen2020/freqtrade-stragies-nw"
cp "otreewen2020__freqtrade-stragies-nw/EMASkipPump.py" "$PICKED/otreewen2020__freqtrade-stragies-nw__EMASkipPump.py" 2>/dev/null || true
cp "otreewen2020__freqtrade-stragies-nw/EnsembleStrategyV1.py" "$PICKED/otreewen2020__freqtrade-stragies-nw__EnsembleStrategyV1.py" 2>/dev/null || true
cp "otreewen2020__freqtrade-stragies-nw/TrainCatBoostStrategy.py" "$PICKED/otreewen2020__freqtrade-stragies-nw__TrainCatBoostStrategy.py" 2>/dev/null || true
[ -d "paskaa__freqtrade_freqai" ] || git clone --depth 1 "https://github.com/paskaa/freqtrade_freqai.git" "paskaa__freqtrade_freqai" || echo "FAILED paskaa/freqtrade_freqai"
cp "paskaa__freqtrade_freqai/user_data/strategies/Alvinchen_15m131_FreqAI.py" "$PICKED/paskaa__freqtrade_freqai__user_data__strategies__Alvinchen_15m131_FreqAI.py" 2>/dev/null || true
cp "paskaa__freqtrade_freqai/user_data/strategies/Alvinchen_v34_20.py" "$PICKED/paskaa__freqtrade_freqai__user_data__strategies__Alvinchen_v34_20.py" 2>/dev/null || true
[ -d "phuchust__freqtrade_strategy" ] || git clone --depth 1 "https://github.com/phuchust/freqtrade_strategy.git" "phuchust__freqtrade_strategy" || echo "FAILED phuchust/freqtrade_strategy"
cp "phuchust__freqtrade_strategy/Combined_NFIv7_SMA.py" "$PICKED/phuchust__freqtrade_strategy__Combined_NFIv7_SMA.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/BigZ04_TSL4.py" "$PICKED/phuchust__freqtrade_strategy__BigZ04_TSL4.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/BB_RPB_TSL_RNG.py" "$PICKED/phuchust__freqtrade_strategy__BB_RPB_TSL_RNG.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/CombinedBinHAndClucV8XH.py" "$PICKED/phuchust__freqtrade_strategy__CombinedBinHAndClucV8XH.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/NFI5MOHO_WIP.py" "$PICKED/phuchust__freqtrade_strategy__NFI5MOHO_WIP.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/ClucHAnix_5mTB1.py" "$PICKED/phuchust__freqtrade_strategy__ClucHAnix_5mTB1.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/BBRSITV.py" "$PICKED/phuchust__freqtrade_strategy__BBRSITV.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/ClucHAnix.py" "$PICKED/phuchust__freqtrade_strategy__ClucHAnix.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/NostalgiaForInfinityNext_ChangeToTower_V5_2.py" "$PICKED/phuchust__freqtrade_strategy__NostalgiaForInfinityNext_ChangeToTower_V5_2.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/ClucHAnix_BB_RPB_5M_MOD2_DYNAMIC_TB.py" "$PICKED/phuchust__freqtrade_strategy__ClucHAnix_BB_RPB_5M_MOD2_DYNAMIC_TB.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/ClucHAnix_BB_RPB_MOD.py" "$PICKED/phuchust__freqtrade_strategy__ClucHAnix_BB_RPB_MOD.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/ClucHAnix_BB_RPB_MOD_CTT.py" "$PICKED/phuchust__freqtrade_strategy__ClucHAnix_BB_RPB_MOD_CTT.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/ClucHAnix_5M_E0V1E_DYNAMIC_TB.py" "$PICKED/phuchust__freqtrade_strategy__ClucHAnix_5M_E0V1E_DYNAMIC_TB.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/NostalgiaForInfinityNext_772SLMod.py" "$PICKED/phuchust__freqtrade_strategy__NostalgiaForInfinityNext_772SLMod.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/bbandrsi.py" "$PICKED/phuchust__freqtrade_strategy__bbandrsi.py" 2>/dev/null || true
cp "phuchust__freqtrade_strategy/UziChan2.py" "$PICKED/phuchust__freqtrade_strategy__UziChan2.py" 2>/dev/null || true
[ -d "picasso999__HighProfitStrategy" ] || git clone --depth 1 "https://github.com/picasso999/HighProfitStrategy.git" "picasso999__HighProfitStrategy" || echo "FAILED picasso999/HighProfitStrategy"
cp "picasso999__HighProfitStrategy/user_data/strategies/HPStrategy.py" "$PICKED/picasso999__HighProfitStrategy__user_data__strategies__HPStrategy.py" 2>/dev/null || true
[ -d "pixelvision-lab-code__GeneTrader" ] || git clone --depth 1 "https://github.com/pixelvision-lab-code/GeneTrader.git" "pixelvision-lab-code__GeneTrader" || echo "FAILED pixelvision-lab-code/GeneTrader"
cp "pixelvision-lab-code__GeneTrader/strategies/GeneStrategy.py" "$PICKED/pixelvision-lab-code__GeneTrader__strategies__GeneStrategy.py" 2>/dev/null || true
[ -d "prmts23__colorverse" ] || git clone --depth 1 "https://github.com/prmts23/colorverse.git" "prmts23__colorverse" || echo "FAILED prmts23/colorverse"
cp "prmts23__colorverse/VolumeSupertrendHybrid.py" "$PICKED/prmts23__colorverse__VolumeSupertrendHybrid.py" 2>/dev/null || true
[ -d "prmts23__deep-reinforcement-learning" ] || git clone --depth 1 "https://github.com/prmts23/deep-reinforcement-learning.git" "prmts23__deep-reinforcement-learning" || echo "FAILED prmts23/deep-reinforcement-learning"
cp "prmts23__deep-reinforcement-learning/user_data/strategies/FreqGym_normalized.py" "$PICKED/prmts23__deep-reinforcement-learning__user_data__strategies__FreqGym_normalized.py" 2>/dev/null || true
[ -d "prmts23__deneme" ] || git clone --depth 1 "https://github.com/prmts23/deneme.git" "prmts23__deneme" || echo "FAILED prmts23/deneme"
cp "prmts23__deneme/harmonic_patterns_strategy.py" "$PICKED/prmts23__deneme__harmonic_patterns_strategy.py" 2>/dev/null || true
cp "prmts23__deneme/harmonic_10kx_strategy_fixed.py" "$PICKED/prmts23__deneme__harmonic_10kx_strategy_fixed.py" 2>/dev/null || true
[ -d "prynix__freqbot" ] || git clone --depth 1 "https://github.com/prynix/freqbot.git" "prynix__freqbot" || echo "FAILED prynix/freqbot"
cp "prynix__freqbot/user_data/strategies/STRATEGY_BB_PLAY.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_BB_PLAY.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_DEFAULT.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_DEFAULT.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_FBPORT_GITHUB.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_FBPORT_GITHUB.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_003_RSI_MFI_FISHERRSI.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_003_RSI_MFI_FISHERRSI.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_004_ADX_STOCH.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_004_ADX_STOCH.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_005_FASTSTOCH_RSI.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_005_FASTSTOCH_RSI.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_002_STOCHASTIC_CDLHAMMER.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_002_STOCHASTIC_CDLHAMMER.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_001_HEIKENASHI.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_001_HEIKENASHI.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_CORAL_AND_WAVETREND.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_CORAL_AND_WAVETREND.py" 2>/dev/null || true
cp "prynix__freqbot/user_data/strategies/STRATEGY_SMOOTHED.py" "$PICKED/prynix__freqbot__user_data__strategies__STRATEGY_SMOOTHED.py" 2>/dev/null || true
cp "prynix__freqbot/freqtrade/strategy/interface.py" "$PICKED/prynix__freqbot__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "raphant__cnn_gaf" ] || git clone --depth 1 "https://github.com/raphant/cnn_gaf.git" "raphant__cnn_gaf" || echo "FAILED raphant/cnn_gaf"
cp "raphant__cnn_gaf/user_data/strategies/BATS_contest.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__BATS_contest.py" 2>/dev/null || true
cp "raphant__cnn_gaf/user_data/strategies/FreqGym_normalized.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__FreqGym_normalized.py" 2>/dev/null || true
cp "raphant__cnn_gaf/user_data/strategies/FreqGym.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__FreqGym.py" 2>/dev/null || true
cp "raphant__cnn_gaf/user_data/strategies/FreqGym_rscaler.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__FreqGym_rscaler.py" 2>/dev/null || true
cp "raphant__cnn_gaf/user_data/strategies/my_gym.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__my_gym.py" 2>/dev/null || true
cp "raphant__cnn_gaf/user_data/strategies/my_gym2.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__my_gym2.py" 2>/dev/null || true
cp "raphant__cnn_gaf/user_data/strategies/my_gym_cnn.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__my_gym_cnn.py" 2>/dev/null || true
cp "raphant__cnn_gaf/user_data/strategies/hodl.py" "$PICKED/raphant__cnn_gaf__user_data__strategies__hodl.py" 2>/dev/null || true
[ -d "raphant__freqtrade-strategies" ] || git clone --depth 1 "https://github.com/raphant/freqtrade-strategies.git" "raphant__freqtrade-strategies" || echo "FAILED raphant/freqtrade-strategies"
cp "raphant__freqtrade-strategies/user_data/strategies/conductor/conductor.py" "$PICKED/raphant__freqtrade-strategies__user_data__strategies__conductor__conductor.py" 2>/dev/null || true
cp "raphant__freqtrade-strategies/user_data/strategies/im_test.py" "$PICKED/raphant__freqtrade-strategies__user_data__strategies__im_test.py" 2>/dev/null || true
cp "raphant__freqtrade-strategies/user_data/strategies/indicator_mix.py" "$PICKED/raphant__freqtrade-strategies__user_data__strategies__indicator_mix.py" 2>/dev/null || true
[ -d "redace85__freq_trader_research" ] || git clone --depth 1 "https://github.com/redace85/freq_trader_research.git" "redace85__freq_trader_research" || echo "FAILED redace85/freq_trader_research"
cp "redace85__freq_trader_research/user_data/strategies/ema_strategy.py" "$PICKED/redace85__freq_trader_research__user_data__strategies__ema_strategy.py" 2>/dev/null || true
cp "redace85__freq_trader_research/user_data/strategies/kama_weekly_strategy.py" "$PICKED/redace85__freq_trader_research__user_data__strategies__kama_weekly_strategy.py" 2>/dev/null || true
[ -d "reuniware__FreqTrade_Work" ] || git clone --depth 1 "https://github.com/reuniware/FreqTrade_Work.git" "reuniware__FreqTrade_Work" || echo "FAILED reuniware/FreqTrade_Work"
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/ETUDE001/strat-tenkan-bollinger-02.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__ETUDE001__strat-tenkan-bollinger-02.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/ETUDE001/strat002.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__ETUDE001__strat002.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/GITHUB_reuniware_strat-ema20-ema100.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__GITHUB_reuniware_strat-ema20-ema100.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/ETUDE001/strat001b.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__ETUDE001__strat001b.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/ETUDE001/strat-ichimoku-002.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__ETUDE001__strat-ichimoku-002.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/GITHUB_tjventurini_BTCEMAStrategy.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__GITHUB_tjventurini_BTCEMAStrategy.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/GITHUB_tjventurini_BTCEMAStrategyOptimized.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__GITHUB_tjventurini_BTCEMAStrategyOptimized.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/ETUDE001/holding-strategy.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__ETUDE001__holding-strategy.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/202210-freqtrade-work/GITHUB_devsmitra_Candlestick.py" "$PICKED/reuniware__FreqTrade_Work__202210-freqtrade-work__GITHUB_devsmitra_Candlestick.py" 2>/dev/null || true
cp "reuniware__FreqTrade_Work/strategies/Example_Strat_With_FileLogging.py" "$PICKED/reuniware__FreqTrade_Work__strategies__Example_Strat_With_FileLogging.py" 2>/dev/null || true
[ -d "richardjozsa__ft_strategies" ] || git clone --depth 1 "https://github.com/richardjozsa/ft_strategies.git" "richardjozsa__ft_strategies" || echo "FAILED richardjozsa/ft_strategies"
cp "richardjozsa__ft_strategies/strategies/multmatsl.py" "$PICKED/richardjozsa__ft_strategies__strategies__multmatsl.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/cipher.py" "$PICKED/richardjozsa__ft_strategies__strategies__cipher.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/cipher5mwgold.py" "$PICKED/richardjozsa__ft_strategies__strategies__cipher5mwgold.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/cipher1h.py" "$PICKED/richardjozsa__ft_strategies__strategies__cipher1h.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/cipher5m.py" "$PICKED/richardjozsa__ft_strategies__strategies__cipher5m.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/sniper_v1.py" "$PICKED/richardjozsa__ft_strategies__strategies__sniper_v1.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/sniper_s.py" "$PICKED/richardjozsa__ft_strategies__strategies__sniper_s.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/nasos.py" "$PICKED/richardjozsa__ft_strategies__strategies__nasos.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/tkcross.py" "$PICKED/richardjozsa__ft_strategies__strategies__tkcross.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/sniper.py" "$PICKED/richardjozsa__ft_strategies__strategies__sniper.py" 2>/dev/null || true
cp "richardjozsa__ft_strategies/strategies/nost1207.py" "$PICKED/richardjozsa__ft_strategies__strategies__nost1207.py" 2>/dev/null || true
[ -d "riddo9906__Niblit" ] || git clone --depth 1 "https://github.com/riddo9906/Niblit.git" "riddo9906__Niblit" || echo "FAILED riddo9906/Niblit"
cp "riddo9906__Niblit/niblit-lean-algos/algorithms/21_niblit_freqtrade/NiblitSignalStrategy.py" "$PICKED/riddo9906__Niblit__niblit-lean-algos__algorithms__21_niblit_freqtrade__NiblitSignalStrategy.py" 2>/dev/null || true
cp "riddo9906__Niblit/deploy/freqtrade-lab/NiblitMicroDemo.py" "$PICKED/riddo9906__Niblit__deploy__freqtrade-lab__NiblitMicroDemo.py" 2>/dev/null || true
cp "riddo9906__Niblit/deploy/freqtrade-lab/NiblitLabManager.py" "$PICKED/riddo9906__Niblit__deploy__freqtrade-lab__NiblitLabManager.py" 2>/dev/null || true
[ -d "riddo9906__niblit-lean-algos" ] || git clone --depth 1 "https://github.com/riddo9906/niblit-lean-algos.git" "riddo9906__niblit-lean-algos" || echo "FAILED riddo9906/niblit-lean-algos"
cp "riddo9906__niblit-lean-algos/freqtrade_strategies/NiblitAiMaster.py" "$PICKED/riddo9906__niblit-lean-algos__freqtrade_strategies__NiblitAiMaster.py" 2>/dev/null || true
cp "riddo9906__niblit-lean-algos/freqtrade_strategies/MacdMomentum.py" "$PICKED/riddo9906__niblit-lean-algos__freqtrade_strategies__MacdMomentum.py" 2>/dev/null || true
cp "riddo9906__niblit-lean-algos/freqtrade_strategies/RsiMeanReversion.py" "$PICKED/riddo9906__niblit-lean-algos__freqtrade_strategies__RsiMeanReversion.py" 2>/dev/null || true
cp "riddo9906__niblit-lean-algos/freqtrade_strategies/EmaTripleCross.py" "$PICKED/riddo9906__niblit-lean-algos__freqtrade_strategies__EmaTripleCross.py" 2>/dev/null || true
cp "riddo9906__niblit-lean-algos/freqtrade_strategies/BollingerSqueeze.py" "$PICKED/riddo9906__niblit-lean-algos__freqtrade_strategies__BollingerSqueeze.py" 2>/dev/null || true
cp "riddo9906__niblit-lean-algos/freqtrade_strategies/SupertrendAtr.py" "$PICKED/riddo9906__niblit-lean-algos__freqtrade_strategies__SupertrendAtr.py" 2>/dev/null || true
[ -d "ritehgaire__Freqtrade--Strategies" ] || git clone --depth 1 "https://github.com/ritehgaire/Freqtrade--Strategies.git" "ritehgaire__Freqtrade--Strategies" || echo "FAILED ritehgaire/Freqtrade--Strategies"
cp "ritehgaire__Freqtrade--Strategies/SolidStrategy.py" "$PICKED/ritehgaire__Freqtrade--Strategies__SolidStrategy.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/MultiMA_TSL3.py" "$PICKED/ritehgaire__Freqtrade--Strategies__MultiMA_TSL3.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/MarketChyperHyperStrategy.py" "$PICKED/ritehgaire__Freqtrade--Strategies__MarketChyperHyperStrategy.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/FSupertrendStrategy.py" "$PICKED/ritehgaire__Freqtrade--Strategies__FSupertrendStrategy.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/UniversalMACD.py" "$PICKED/ritehgaire__Freqtrade--Strategies__UniversalMACD.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/PatternRecognition.py" "$PICKED/ritehgaire__Freqtrade--Strategies__PatternRecognition.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/GymStrategy.py" "$PICKED/ritehgaire__Freqtrade--Strategies__GymStrategy.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/YOLO.py" "$PICKED/ritehgaire__Freqtrade--Strategies__YOLO.py" 2>/dev/null || true
cp "ritehgaire__Freqtrade--Strategies/TrendFollowingStrategy.py" "$PICKED/ritehgaire__Freqtrade--Strategies__TrendFollowingStrategy.py" 2>/dev/null || true
[ -d "robert-bogan__freqtrade-bot" ] || git clone --depth 1 "https://github.com/robert-bogan/freqtrade-bot.git" "robert-bogan__freqtrade-bot" || echo "FAILED robert-bogan/freqtrade-bot"
cp "robert-bogan__freqtrade-bot/strategies/InitialStrategy.py" "$PICKED/robert-bogan__freqtrade-bot__strategies__InitialStrategy.py" 2>/dev/null || true
[ -d "ryjiangx__public" ] || git clone --depth 1 "https://github.com/ryjiangx/public.git" "ryjiangx__public" || echo "FAILED ryjiangx/public"
cp "ryjiangx__public/SignalTestStrategy.py" "$PICKED/ryjiangx__public__SignalTestStrategy.py" 2>/dev/null || true
[ -d "samgermain__thothmind-flask-server" ] || git clone --depth 1 "https://github.com/samgermain/thothmind-flask-server.git" "samgermain__thothmind-flask-server" || echo "FAILED samgermain/thothmind-flask-server"
cp "samgermain__thothmind-flask-server/SMAOffset_Hippocritical_dca.py" "$PICKED/samgermain__thothmind-flask-server__SMAOffset_Hippocritical_dca.py" 2>/dev/null || true
cp "samgermain__thothmind-flask-server/Smaoffset_hov_roi_chgx_ftr.py" "$PICKED/samgermain__thothmind-flask-server__Smaoffset_hov_roi_chgx_ftr.py" 2>/dev/null || true
cp "samgermain__thothmind-flask-server/Ichi.py" "$PICKED/samgermain__thothmind-flask-server__Ichi.py" 2>/dev/null || true
cp "samgermain__thothmind-flask-server/Scalping.py" "$PICKED/samgermain__thothmind-flask-server__Scalping.py" 2>/dev/null || true
cp "samgermain__thothmind-flask-server/Gopro.py" "$PICKED/samgermain__thothmind-flask-server__Gopro.py" 2>/dev/null || true
[ -d "sara1993201195__strategy" ] || git clone --depth 1 "https://github.com/sara1993201195/strategy.git" "sara1993201195__strategy" || echo "FAILED sara1993201195/strategy"
cp "sara1993201195__strategy/interface.py" "$PICKED/sara1993201195__strategy__interface.py" 2>/dev/null || true
[ -d "sc0Vu__freqlint" ] || git clone --depth 1 "https://github.com/sc0Vu/freqlint.git" "sc0Vu__freqlint" || echo "FAILED sc0Vu/freqlint"
cp "sc0Vu__freqlint/skills/freqlint/assets/strategy_template.py" "$PICKED/sc0Vu__freqlint__skills__freqlint__assets__strategy_template.py" 2>/dev/null || true
[ -d "selskas__Freqtrade-configs" ] || git clone --depth 1 "https://github.com/selskas/Freqtrade-configs.git" "selskas__Freqtrade-configs" || echo "FAILED selskas/Freqtrade-configs"
cp "selskas__Freqtrade-configs/user_data/strategies/MoniGoManiHyperStrategy.py" "$PICKED/selskas__Freqtrade-configs__user_data__strategies__MoniGoManiHyperStrategy.py" 2>/dev/null || true
cp "selskas__Freqtrade-configs/user_data/strategies/SMAOffset.py" "$PICKED/selskas__Freqtrade-configs__user_data__strategies__SMAOffset.py" 2>/dev/null || true
cp "selskas__Freqtrade-configs/user_data/strategies/CombinedBinHAndClucV4.py" "$PICKED/selskas__Freqtrade-configs__user_data__strategies__CombinedBinHAndClucV4.py" 2>/dev/null || true
cp "selskas__Freqtrade-configs/user_data/strategies/fiveMinCrossAbove.py" "$PICKED/selskas__Freqtrade-configs__user_data__strategies__fiveMinCrossAbove.py" 2>/dev/null || true
cp "selskas__Freqtrade-configs/user_data/strategies/Strategy001.py" "$PICKED/selskas__Freqtrade-configs__user_data__strategies__Strategy001.py" 2>/dev/null || true
cp "selskas__Freqtrade-configs/user_data/strategies/Strategy003.py" "$PICKED/selskas__Freqtrade-configs__user_data__strategies__Strategy003.py" 2>/dev/null || true
[ -d "selskas__mm6k" ] || git clone --depth 1 "https://github.com/selskas/mm6k.git" "selskas__mm6k" || echo "FAILED selskas/mm6k"
cp "selskas__mm6k/user_data/strategies/mm6k_strategy.py" "$PICKED/selskas__mm6k__user_data__strategies__mm6k_strategy.py" 2>/dev/null || true
[ -d "serhankilicarslan__freqtrade-bot" ] || git clone --depth 1 "https://github.com/serhankilicarslan/freqtrade-bot.git" "serhankilicarslan__freqtrade-bot" || echo "FAILED serhankilicarslan/freqtrade-bot"
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/wtc.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__wtc.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/Swing-High-To-Sky.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__Swing-High-To-Sky.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/CofiBitStrategy.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__CofiBitStrategy.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/GodStraNew.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__GodStraNew.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/mabStra.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__mabStra.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/SmoothOperator.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__SmoothOperator.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/ReinforcedQuickie.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__ReinforcedQuickie.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/Heracles.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__Heracles.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/CCIStrategy.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__CCIStrategy.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/ClucMay72018.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__ClucMay72018.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/Quickie.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__Quickie.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/Diamond.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__Diamond.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/MultiMa.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__MultiMa.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/BinHV27.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__BinHV27.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/MACDStrategy.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__MACDStrategy.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/HourBasedStrategy.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__HourBasedStrategy.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/ReinforcedAverageStrategy.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__ReinforcedAverageStrategy.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/Simple.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__Simple.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/DevilStra.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__DevilStra.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/AverageStrategy.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__AverageStrategy.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/Strategy001_custom_sell.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__Strategy001_custom_sell.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/CMCWinner.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__CMCWinner.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/EMASkipPump.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__EMASkipPump.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/Low_BB.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__Low_BB.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/MACDStrategy_crossed.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__MACDStrategy_crossed.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/MultiRSI.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__MultiRSI.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/Strategy001.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__Strategy001.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/ADXMomentum.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__ADXMomentum.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/ASDTSRockwellTrading.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__ASDTSRockwellTrading.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/berlinguyinca/Freqtrade_backtest_validation_freqtrade1.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__berlinguyinca__Freqtrade_backtest_validation_freqtrade1.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/fixed_riskreward_loss.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__fixed_riskreward_loss.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/BreakEven.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__BreakEven.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/GodStra.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__GodStra.py" 2>/dev/null || true
cp "serhankilicarslan__freqtrade-bot/user_data/strategies/custom_stoploss_with_psar.py" "$PICKED/serhankilicarslan__freqtrade-bot__user_data__strategies__custom_stoploss_with_psar.py" 2>/dev/null || true
[ -d "shahidfoy__freqtrade-bot-demo" ] || git clone --depth 1 "https://github.com/shahidfoy/freqtrade-bot-demo.git" "shahidfoy__freqtrade-bot-demo" || echo "FAILED shahidfoy/freqtrade-bot-demo"
cp "shahidfoy__freqtrade-bot-demo/ft_userdata/user_data/strategies/BBStrategy.py" "$PICKED/shahidfoy__freqtrade-bot-demo__ft_userdata__user_data__strategies__BBStrategy.py" 2>/dev/null || true
[ -d "shimuldn__IDK" ] || git clone --depth 1 "https://github.com/shimuldn/IDK.git" "shimuldn__IDK" || echo "FAILED shimuldn/IDK"
cp "shimuldn__IDK/PS.py" "$PICKED/shimuldn__IDK__PS.py" 2>/dev/null || true
[ -d "shocker1185__user_data" ] || git clone --depth 1 "https://github.com/shocker1185/user_data.git" "shocker1185__user_data" || echo "FAILED shocker1185/user_data"
cp "shocker1185__user_data/strategies/Solipsis_v5.py" "$PICKED/shocker1185__user_data__strategies__Solipsis_v5.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/ReinforcedSmoothScalp.py" "$PICKED/shocker1185__user_data__strategies__ReinforcedSmoothScalp.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/MultiMa.py" "$PICKED/shocker1185__user_data__strategies__MultiMa.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/GodStraNew.py" "$PICKED/shocker1185__user_data__strategies__GodStraNew.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/mabStra.py" "$PICKED/shocker1185__user_data__strategies__mabStra.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/Zeus.py" "$PICKED/shocker1185__user_data__strategies__Zeus.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/Scalp.py" "$PICKED/shocker1185__user_data__strategies__Scalp.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/Heracles.py" "$PICKED/shocker1185__user_data__strategies__Heracles.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/CofiBitStrategy.py" "$PICKED/shocker1185__user_data__strategies__CofiBitStrategy.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/DevilStra.py" "$PICKED/shocker1185__user_data__strategies__DevilStra.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/Swing-High-To-Sky.py" "$PICKED/shocker1185__user_data__strategies__Swing-High-To-Sky.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/MACDStrategy.py" "$PICKED/shocker1185__user_data__strategies__MACDStrategy.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/Strategy001.py" "$PICKED/shocker1185__user_data__strategies__Strategy001.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/fixed_riskreward_loss.py" "$PICKED/shocker1185__user_data__strategies__fixed_riskreward_loss.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/GodStra.py" "$PICKED/shocker1185__user_data__strategies__GodStra.py" 2>/dev/null || true
cp "shocker1185__user_data/strategies/custom_stoploss_with_psar.py" "$PICKED/shocker1185__user_data__strategies__custom_stoploss_with_psar.py" 2>/dev/null || true
cp "shocker1185__user_data/hyperopts/MACDStrategy_hyperopt.py" "$PICKED/shocker1185__user_data__hyperopts__MACDStrategy_hyperopt.py" 2>/dev/null || true
cp "shocker1185__user_data/hyperopts/AverageHyperopt.py" "$PICKED/shocker1185__user_data__hyperopts__AverageHyperopt.py" 2>/dev/null || true
[ -d "sittipol123__freqtrade_act_zone" ] || git clone --depth 1 "https://github.com/sittipol123/freqtrade_act_zone.git" "sittipol123__freqtrade_act_zone" || echo "FAILED sittipol123/freqtrade_act_zone"
cp "sittipol123__freqtrade_act_zone/strategies/yoyo_action_strategy.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__yoyo_action_strategy.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/strategies/yoyo_action_zone_strategy.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__yoyo_action_zone_strategy.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/strategies/BBRSIoriginal.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__BBRSIoriginal.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/strategies/bbrsi_naive_strategy.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__bbrsi_naive_strategy.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/strategies/QuickBuyStrategy.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__QuickBuyStrategy.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/strategies/bbrsi.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__bbrsi.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/strategies/BBRSIOptimizedStrategy.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__BBRSIOptimizedStrategy.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/strategies/BbandRsiRolling.py" "$PICKED/sittipol123__freqtrade_act_zone__strategies__BbandRsiRolling.py" 2>/dev/null || true
cp "sittipol123__freqtrade_act_zone/hyperopts/bbrsi_opt.py" "$PICKED/sittipol123__freqtrade_act_zone__hyperopts__bbrsi_opt.py" 2>/dev/null || true
[ -d "skeep83__CryptoScript" ] || git clone --depth 1 "https://github.com/skeep83/CryptoScript.git" "skeep83__CryptoScript" || echo "FAILED skeep83/CryptoScript"
cp "skeep83__CryptoScript/strategies/E0V1E.py" "$PICKED/skeep83__CryptoScript__strategies__E0V1E.py" 2>/dev/null || true
cp "skeep83__CryptoScript/strategies/ElliotV5.py" "$PICKED/skeep83__CryptoScript__strategies__ElliotV5.py" 2>/dev/null || true
cp "skeep83__CryptoScript/strategies/ElliotV8_original_ichiv2.py" "$PICKED/skeep83__CryptoScript__strategies__ElliotV8_original_ichiv2.py" 2>/dev/null || true
cp "skeep83__CryptoScript/strategies/YorganStrategy.py" "$PICKED/skeep83__CryptoScript__strategies__YorganStrategy.py" 2>/dev/null || true
[ -d "skeep83__autonomous-trading-system" ] || git clone --depth 1 "https://github.com/skeep83/autonomous-trading-system.git" "skeep83__autonomous-trading-system" || echo "FAILED skeep83/autonomous-trading-system"
cp "skeep83__autonomous-trading-system/src/core/multimodal_strategy.py" "$PICKED/skeep83__autonomous-trading-system__src__core__multimodal_strategy.py" 2>/dev/null || true
[ -d "skks11__freqtrade-scoring" ] || git clone --depth 1 "https://github.com/skks11/freqtrade-scoring.git" "skks11__freqtrade-scoring" || echo "FAILED skks11/freqtrade-scoring"
cp "skks11__freqtrade-scoring/strategies/CsvSignalStrategy.py" "$PICKED/skks11__freqtrade-scoring__strategies__CsvSignalStrategy.py" 2>/dev/null || true
[ -d "slcsolutions__freqailstm" ] || git clone --depth 1 "https://github.com/slcsolutions/freqailstm.git" "slcsolutions__freqailstm" || echo "FAILED slcsolutions/freqailstm"
cp "slcsolutions__freqailstm/V6/AlexStrategyFinalV6.py" "$PICKED/slcsolutions__freqailstm__V6__AlexStrategyFinalV6.py" 2>/dev/null || true
cp "slcsolutions__freqailstm/V10/AlexStrategyFinalV10.py" "$PICKED/slcsolutions__freqailstm__V10__AlexStrategyFinalV10.py" 2>/dev/null || true
cp "slcsolutions__freqailstm/V8/1HOUR/AlexStrategyFinalV8Hyper.py" "$PICKED/slcsolutions__freqailstm__V8__1HOUR__AlexStrategyFinalV8Hyper.py" 2>/dev/null || true
cp "slcsolutions__freqailstm/V9/AlexStrategyFinalV90Hyper.py" "$PICKED/slcsolutions__freqailstm__V9__AlexStrategyFinalV90Hyper.py" 2>/dev/null || true
cp "slcsolutions__freqailstm/V12/QuickAdapterV3.py" "$PICKED/slcsolutions__freqailstm__V12__QuickAdapterV3.py" 2>/dev/null || true
[ -d "sofasurvivor__Freqtradestrategies" ] || git clone --depth 1 "https://github.com/sofasurvivor/Freqtradestrategies.git" "sofasurvivor__Freqtradestrategies" || echo "FAILED sofasurvivor/Freqtradestrategies"
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/TrendRiderStrategy.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__TrendRiderStrategy.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/Bandtastic.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__Bandtastic.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/futures/FReinforcedStrategy.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__futures__FReinforcedStrategy.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/futures/FSupertrendStrategy.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__futures__FSupertrendStrategy.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/futures/FAdxSmaStrategy.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__futures__FAdxSmaStrategy.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/Supertrend.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__Supertrend.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/lookahead_bias/DevilStra.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__lookahead_bias__DevilStra.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/berlinguyinca/Low_BB.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__berlinguyinca__Low_BB.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/futures/FOttStrategy.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__futures__FOttStrategy.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/futures/VolatilitySystem.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__futures__VolatilitySystem.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/FixedRiskRewardLoss.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__FixedRiskRewardLoss.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/berlinguyinca/DoesNothingStrategy.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__berlinguyinca__DoesNothingStrategy.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/berlinguyinca/TDSequentialStrategy.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__berlinguyinca__TDSequentialStrategy.py" 2>/dev/null || true
cp "sofasurvivor__Freqtradestrategies/user_data/strategies/CustomStoplossWithPSAR.py" "$PICKED/sofasurvivor__Freqtradestrategies__user_data__strategies__CustomStoplossWithPSAR.py" 2>/dev/null || true
[ -d "sonhung__auto-trade" ] || git clone --depth 1 "https://github.com/sonhung/auto-trade.git" "sonhung__auto-trade" || echo "FAILED sonhung/auto-trade"
cp "sonhung__auto-trade/user_data/strategies/sample_strategy.py" "$PICKED/sonhung__auto-trade__user_data__strategies__sample_strategy.py" 2>/dev/null || true
[ -d "sparkitup88__FQ_NFI" ] || git clone --depth 1 "https://github.com/sparkitup88/FQ_NFI.git" "sparkitup88__FQ_NFI" || echo "FAILED sparkitup88/FQ_NFI"
cp "sparkitup88__FQ_NFI/NostalgiaForInfinityV56.py" "$PICKED/sparkitup88__FQ_NFI__NostalgiaForInfinityV56.py" 2>/dev/null || true
[ -d "stash86__MultiMA_TSL" ] || git clone --depth 1 "https://github.com/stash86/MultiMA_TSL.git" "stash86__MultiMA_TSL" || echo "FAILED stash86/MultiMA_TSL"
cp "stash86__MultiMA_TSL/user_data/strategies/Cenderawasih/Cenderawasih_30m_1d.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__Cenderawasih__Cenderawasih_30m_1d.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/Cenderawasih/Cenderawasih_30m.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__Cenderawasih__Cenderawasih_30m.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/Matoa/Matoa.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__Matoa__Matoa.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/Cenderawasih_kucoin/Cenderawasih_3_kucoin.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__Cenderawasih_kucoin__Cenderawasih_3_kucoin.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/MultiMA_TSL.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__MultiMA_TSL.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/MultiMA_TSL/MultiMA_TSL4b.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__MultiMA_TSL__MultiMA_TSL4b.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/template.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__template.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/Cenderawasih_kucoin/Cenderawasih_2_kucoin.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__Cenderawasih_kucoin__Cenderawasih_2_kucoin.py" 2>/dev/null || true
cp "stash86__MultiMA_TSL/user_data/strategies/Cenderawasih/Cenderawasih_2.py" "$PICKED/stash86__MultiMA_TSL__user_data__strategies__Cenderawasih__Cenderawasih_2.py" 2>/dev/null || true
[ -d "stefanoviana__deepalpha" ] || git clone --depth 1 "https://github.com/stefanoviana/deepalpha.git" "stefanoviana__deepalpha" || echo "FAILED stefanoviana/deepalpha"
cp "stefanoviana__deepalpha/freqai-plugin/example_strategy.py" "$PICKED/stefanoviana__deepalpha__freqai-plugin__example_strategy.py" 2>/dev/null || true
[ -d "stophobia__crypto-quant-lab" ] || git clone --depth 1 "https://github.com/stophobia/crypto-quant-lab.git" "stophobia__crypto-quant-lab" || echo "FAILED stophobia/crypto-quant-lab"
cp "stophobia__crypto-quant-lab/user_data/strategies/ScalpingFreqaiStrategy.py" "$PICKED/stophobia__crypto-quant-lab__user_data__strategies__ScalpingFreqaiStrategy.py" 2>/dev/null || true
cp "stophobia__crypto-quant-lab/user_data/strategies/BtcRankFreqaiStrategy.py" "$PICKED/stophobia__crypto-quant-lab__user_data__strategies__BtcRankFreqaiStrategy.py" 2>/dev/null || true
[ -d "sunereyt__Vires-in-Numeris" ] || git clone --depth 1 "https://github.com/sunereyt/Vires-in-Numeris.git" "sunereyt__Vires-in-Numeris" || echo "FAILED sunereyt/Vires-in-Numeris"
cp "sunereyt__Vires-in-Numeris/vin.py" "$PICKED/sunereyt__Vires-in-Numeris__vin.py" 2>/dev/null || true
[ -d "superduong__ALIN" ] || git clone --depth 1 "https://github.com/superduong/ALIN.git" "superduong__ALIN" || echo "FAILED superduong/ALIN"
cp "superduong__ALIN/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/superduong__ALIN__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "superduong__ALIN/freqtrade/strategy/interface.py" "$PICKED/superduong__ALIN__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "superduong__duongbot003" ] || git clone --depth 1 "https://github.com/superduong/duongbot003.git" "superduong__duongbot003" || echo "FAILED superduong/duongbot003"
cp "superduong__duongbot003/freqtrade/strategy/interface.py" "$PICKED/superduong__duongbot003__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "t734070824__m3_freqtrade_deepseek_crypto_top" ] || git clone --depth 1 "https://github.com/t734070824/m3_freqtrade_deepseek_crypto_top.git" "t734070824__m3_freqtrade_deepseek_crypto_top" || echo "FAILED t734070824/m3_freqtrade_deepseek_crypto_top"
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3GainersTrend.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3GainersTrend.py" 2>/dev/null || true
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3FundingShort.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3FundingShort.py" 2>/dev/null || true
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3CarryDip.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3CarryDip.py" 2>/dev/null || true
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3CarryDipTurbo.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3CarryDipTurbo.py" 2>/dev/null || true
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3CarryLong.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3CarryLong.py" 2>/dev/null || true
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3DipRevert.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3DipRevert.py" 2>/dev/null || true
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3DipTrend.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3DipTrend.py" 2>/dev/null || true
cp "t734070824__m3_freqtrade_deepseek_crypto_top/freqtrade/user_data/strategies/M3VolBreakout.py" "$PICKED/t734070824__m3_freqtrade_deepseek_crypto_top__freqtrade__user_data__strategies__M3VolBreakout.py" 2>/dev/null || true
[ -d "taina0407__simple_binance_futures" ] || git clone --depth 1 "https://github.com/taina0407/simple_binance_futures.git" "taina0407__simple_binance_futures" || echo "FAILED taina0407/simple_binance_futures"
cp "taina0407__simple_binance_futures/user_data/strategies/SimpleBinanceFutures.py" "$PICKED/taina0407__simple_binance_futures__user_data__strategies__SimpleBinanceFutures.py" 2>/dev/null || true
[ -d "teguh11__botbot2" ] || git clone --depth 1 "https://github.com/teguh11/botbot2.git" "teguh11__botbot2" || echo "FAILED teguh11/botbot2"
cp "teguh11__botbot2/user_data/strategies/SupertrendSD.py" "$PICKED/teguh11__botbot2__user_data__strategies__SupertrendSD.py" 2>/dev/null || true
cp "teguh11__botbot2/user_data/strategies/QuantTrend.py" "$PICKED/teguh11__botbot2__user_data__strategies__QuantTrend.py" 2>/dev/null || true
cp "teguh11__botbot2/user_data/strategies/NostalgiaForInfinityX7.py" "$PICKED/teguh11__botbot2__user_data__strategies__NostalgiaForInfinityX7.py" 2>/dev/null || true
[ -d "terra-rebirth__freqtrade" ] || git clone --depth 1 "https://github.com/terra-rebirth/freqtrade.git" "terra-rebirth__freqtrade" || echo "FAILED terra-rebirth/freqtrade"
cp "terra-rebirth__freqtrade/freqtrade/templates/FreqaiExampleHybridStrategy.py" "$PICKED/terra-rebirth__freqtrade__freqtrade__templates__FreqaiExampleHybridStrategy.py" 2>/dev/null || true
cp "terra-rebirth__freqtrade/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/terra-rebirth__freqtrade__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "terra-rebirth__freqtrade/freqtrade/strategy/interface.py" "$PICKED/terra-rebirth__freqtrade__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "terrencstaciralphlindgr__trading_bot_dev" ] || git clone --depth 1 "https://github.com/terrencstaciralphlindgr/trading_bot_dev.git" "terrencstaciralphlindgr__trading_bot_dev" || echo "FAILED terrencstaciralphlindgr/trading_bot_dev"
cp "terrencstaciralphlindgr__trading_bot_dev/freqtrade/user_data/strategies/SmartTA.py" "$PICKED/terrencstaciralphlindgr__trading_bot_dev__freqtrade__user_data__strategies__SmartTA.py" 2>/dev/null || true
[ -d "the-smooth-operator__freqtrade-strategies" ] || git clone --depth 1 "https://github.com/the-smooth-operator/freqtrade-strategies.git" "the-smooth-operator__freqtrade-strategies" || echo "FAILED the-smooth-operator/freqtrade-strategies"
cp "the-smooth-operator__freqtrade-strategies/Bb.py" "$PICKED/the-smooth-operator__freqtrade-strategies__Bb.py" 2>/dev/null || true
cp "the-smooth-operator__freqtrade-strategies/BbRoi.py" "$PICKED/the-smooth-operator__freqtrade-strategies__BbRoi.py" 2>/dev/null || true
cp "the-smooth-operator__freqtrade-strategies/BbStage.py" "$PICKED/the-smooth-operator__freqtrade-strategies__BbStage.py" 2>/dev/null || true
cp "the-smooth-operator__freqtrade-strategies/Macd.py" "$PICKED/the-smooth-operator__freqtrade-strategies__Macd.py" 2>/dev/null || true
[ -d "thino-dev__Freqtrade_Strategies" ] || git clone --depth 1 "https://github.com/thino-dev/Freqtrade_Strategies.git" "thino-dev__Freqtrade_Strategies" || echo "FAILED thino-dev/Freqtrade_Strategies"
cp "thino-dev__Freqtrade_Strategies/ElliotV5_SMA/ElliotV5_SMA.py" "$PICKED/thino-dev__Freqtrade_Strategies__ElliotV5_SMA__ElliotV5_SMA.py" 2>/dev/null || true
cp "thino-dev__Freqtrade_Strategies/ElliotV5_SMA/ElliotV5_SMA_mod1.py" "$PICKED/thino-dev__Freqtrade_Strategies__ElliotV5_SMA__ElliotV5_SMA_mod1.py" 2>/dev/null || true
cp "thino-dev__Freqtrade_Strategies/NASOSv5/NASOSv5_mod3.py" "$PICKED/thino-dev__Freqtrade_Strategies__NASOSv5__NASOSv5_mod3.py" 2>/dev/null || true
cp "thino-dev__Freqtrade_Strategies/MACDVStrategy.py" "$PICKED/thino-dev__Freqtrade_Strategies__MACDVStrategy.py" 2>/dev/null || true
cp "thino-dev__Freqtrade_Strategies/VWAPStrategy/VWAPStrategy_14.py" "$PICKED/thino-dev__Freqtrade_Strategies__VWAPStrategy__VWAPStrategy_14.py" 2>/dev/null || true
[ -d "timuko__FlowerPowerX" ] || git clone --depth 1 "https://github.com/timuko/FlowerPowerX.git" "timuko__FlowerPowerX" || echo "FAILED timuko/FlowerPowerX"
cp "timuko__FlowerPowerX/user_data/strategies/FlowerPowerX.py" "$PICKED/timuko__FlowerPowerX__user_data__strategies__FlowerPowerX.py" 2>/dev/null || true
[ -d "tjgeirk__freqport" ] || git clone --depth 1 "https://github.com/tjgeirk/freqport.git" "tjgeirk__freqport" || echo "FAILED tjgeirk/freqport"
cp "tjgeirk__freqport/bot1/strategies/ha_strat.py" "$PICKED/tjgeirk__freqport__bot1__strategies__ha_strat.py" 2>/dev/null || true
[ -d "tl-nguyen__freqtrade-pi" ] || git clone --depth 1 "https://github.com/tl-nguyen/freqtrade-pi.git" "tl-nguyen__freqtrade-pi" || echo "FAILED tl-nguyen/freqtrade-pi"
cp "tl-nguyen__freqtrade-pi/freqtrade/strategies/default_strategy.py" "$PICKED/tl-nguyen__freqtrade-pi__freqtrade__strategies__default_strategy.py" 2>/dev/null || true
[ -d "tolgakaratas__freqtrade-devcontainer" ] || git clone --depth 1 "https://github.com/tolgakaratas/freqtrade-devcontainer.git" "tolgakaratas__freqtrade-devcontainer" || echo "FAILED tolgakaratas/freqtrade-devcontainer"
cp "tolgakaratas__freqtrade-devcontainer/user_data/strategies/BigTrader.py" "$PICKED/tolgakaratas__freqtrade-devcontainer__user_data__strategies__BigTrader.py" 2>/dev/null || true
[ -d "toolazytoname__Sentinel" ] || git clone --depth 1 "https://github.com/toolazytoname/Sentinel.git" "toolazytoname__Sentinel" || echo "FAILED toolazytoname/Sentinel"
cp "toolazytoname__Sentinel/deploy/user_data/strategies/S1TrendFollow.py" "$PICKED/toolazytoname__Sentinel__deploy__user_data__strategies__S1TrendFollow.py" 2>/dev/null || true
cp "toolazytoname__Sentinel/deploy/user_data/strategies/S2MomentumRotation.py" "$PICKED/toolazytoname__Sentinel__deploy__user_data__strategies__S2MomentumRotation.py" 2>/dev/null || true
cp "toolazytoname__Sentinel/strategies/base.py" "$PICKED/toolazytoname__Sentinel__strategies__base.py" 2>/dev/null || true
[ -d "tradingstrategy-ai__gmx-ccxt-freqtrade" ] || git clone --depth 1 "https://github.com/tradingstrategy-ai/gmx-ccxt-freqtrade.git" "tradingstrategy-ai__gmx-ccxt-freqtrade" || echo "FAILED tradingstrategy-ai/gmx-ccxt-freqtrade"
cp "tradingstrategy-ai__gmx-ccxt-freqtrade/user_data/strategies/ADXMomentum.py" "$PICKED/tradingstrategy-ai__gmx-ccxt-freqtrade__user_data__strategies__ADXMomentum.py" 2>/dev/null || true
cp "tradingstrategy-ai__gmx-ccxt-freqtrade/user_data/strategies/Simple.py" "$PICKED/tradingstrategy-ai__gmx-ccxt-freqtrade__user_data__strategies__Simple.py" 2>/dev/null || true
cp "tradingstrategy-ai__gmx-ccxt-freqtrade/user_data/strategies/pingpong.py" "$PICKED/tradingstrategy-ai__gmx-ccxt-freqtrade__user_data__strategies__pingpong.py" 2>/dev/null || true
[ -d "trapatsas__freqtrade_stuff" ] || git clone --depth 1 "https://github.com/trapatsas/freqtrade_stuff.git" "trapatsas__freqtrade_stuff" || echo "FAILED trapatsas/freqtrade_stuff"
cp "trapatsas__freqtrade_stuff/user_data/strategies/Comb_ho4_7_H9.py" "$PICKED/trapatsas__freqtrade_stuff__user_data__strategies__Comb_ho4_7_H9.py" 2>/dev/null || true
[ -d "tutecode__freq-strategies" ] || git clone --depth 1 "https://github.com/tutecode/freq-strategies.git" "tutecode__freq-strategies" || echo "FAILED tutecode/freq-strategies"
cp "tutecode__freq-strategies/Ichimoku_v31_Heikin.py" "$PICKED/tutecode__freq-strategies__Ichimoku_v31_Heikin.py" 2>/dev/null || true
[ -d "twdobson__trader" ] || git clone --depth 1 "https://github.com/twdobson/trader.git" "twdobson__trader" || echo "FAILED twdobson/trader"
cp "twdobson__trader/LightGBMStrategy.py" "$PICKED/twdobson__trader__LightGBMStrategy.py" 2>/dev/null || true
[ -d "twinslabnet__stra" ] || git clone --depth 1 "https://github.com/twinslabnet/stra.git" "twinslabnet__stra" || echo "FAILED twinslabnet/stra"
cp "twinslabnet__stra/NostalgiaForInfinityV7.py" "$PICKED/twinslabnet__stra__NostalgiaForInfinityV7.py" 2>/dev/null || true
cp "twinslabnet__stra/NASOSv4.py" "$PICKED/twinslabnet__stra__NASOSv4.py" 2>/dev/null || true
cp "twinslabnet__stra/SMAOffsetProtectOptV1.py" "$PICKED/twinslabnet__stra__SMAOffsetProtectOptV1.py" 2>/dev/null || true
cp "twinslabnet__stra/ElliotV3.py" "$PICKED/twinslabnet__stra__ElliotV3.py" 2>/dev/null || true
cp "twinslabnet__stra/Obelisk_Ichimoku_ZEMA_v1.py" "$PICKED/twinslabnet__stra__Obelisk_Ichimoku_ZEMA_v1.py" 2>/dev/null || true
cp "twinslabnet__stra/clucdca.py" "$PICKED/twinslabnet__stra__clucdca.py" 2>/dev/null || true
cp "twinslabnet__stra/Apollo11.py" "$PICKED/twinslabnet__stra__Apollo11.py" 2>/dev/null || true
cp "twinslabnet__stra/CombinedBinHClucAndMADV6.py" "$PICKED/twinslabnet__stra__CombinedBinHClucAndMADV6.py" 2>/dev/null || true
cp "twinslabnet__stra/yoyo_action_strategy.py" "$PICKED/twinslabnet__stra__yoyo_action_strategy.py" 2>/dev/null || true
cp "twinslabnet__stra/NostalgiaForInfinityNext.py" "$PICKED/twinslabnet__stra__NostalgiaForInfinityNext.py" 2>/dev/null || true
cp "twinslabnet__stra/NostalgiaForInfinityX.py" "$PICKED/twinslabnet__stra__NostalgiaForInfinityX.py" 2>/dev/null || true
cp "twinslabnet__stra/NostalgiaForInfinityNextGen.py" "$PICKED/twinslabnet__stra__NostalgiaForInfinityNextGen.py" 2>/dev/null || true
cp "twinslabnet__stra/flawless_victory_v1.py" "$PICKED/twinslabnet__stra__flawless_victory_v1.py" 2>/dev/null || true
cp "twinslabnet__stra/bbrsi.py" "$PICKED/twinslabnet__stra__bbrsi.py" 2>/dev/null || true
[ -d "tylerthebuildor__freqtrade-now" ] || git clone --depth 1 "https://github.com/tylerthebuildor/freqtrade-now.git" "tylerthebuildor__freqtrade-now" || echo "FAILED tylerthebuildor/freqtrade-now"
cp "tylerthebuildor__freqtrade-now/config/BackTestStrategy.py" "$PICKED/tylerthebuildor__freqtrade-now__config__BackTestStrategy.py" 2>/dev/null || true
cp "tylerthebuildor__freqtrade-now/config/DryRunStrategy.py" "$PICKED/tylerthebuildor__freqtrade-now__config__DryRunStrategy.py" 2>/dev/null || true
cp "tylerthebuildor__freqtrade-now/config/RunStrategy.py" "$PICKED/tylerthebuildor__freqtrade-now__config__RunStrategy.py" 2>/dev/null || true
[ -d "vaskosmihaylov__freqai-foundry-strategies" ] || git clone --depth 1 "https://github.com/vaskosmihaylov/freqai-foundry-strategies.git" "vaskosmihaylov__freqai-foundry-strategies" || echo "FAILED vaskosmihaylov/freqai-foundry-strategies"
cp "vaskosmihaylov__freqai-foundry-strategies/quickadapter/user_data/strategies/QuickAdapterV3.py" "$PICKED/vaskosmihaylov__freqai-foundry-strategies__quickadapter__user_data__strategies__QuickAdapterV3.py" 2>/dev/null || true
cp "vaskosmihaylov__freqai-foundry-strategies/ReforceXY/user_data/strategies/RLAgentStrategy.py" "$PICKED/vaskosmihaylov__freqai-foundry-strategies__ReforceXY__user_data__strategies__RLAgentStrategy.py" 2>/dev/null || true
[ -d "vaskosmihaylov__freqtrade-strategy-lab" ] || git clone --depth 1 "https://github.com/vaskosmihaylov/freqtrade-strategy-lab.git" "vaskosmihaylov__freqtrade-strategy-lab" || echo "FAILED vaskosmihaylov/freqtrade-strategy-lab"
cp "vaskosmihaylov__freqtrade-strategy-lab/FreqAIHybridStrategy.py/FreqAIHybridStrategy.py" "$PICKED/vaskosmihaylov__freqtrade-strategy-lab__FreqAIHybridStrategy.py__FreqAIHybridStrategy.py" 2>/dev/null || true
cp "vaskosmihaylov__freqtrade-strategy-lab/TM3MultiClass/TM3MultiClass.py" "$PICKED/vaskosmihaylov__freqtrade-strategy-lab__TM3MultiClass__TM3MultiClass.py" 2>/dev/null || true
cp "vaskosmihaylov__freqtrade-strategy-lab/BitcoinMLStrategy/BitcoinMLStrategy.py" "$PICKED/vaskosmihaylov__freqtrade-strategy-lab__BitcoinMLStrategy__BitcoinMLStrategy.py" 2>/dev/null || true
[ -d "vaskosmihaylov__nfi-custom-strategies" ] || git clone --depth 1 "https://github.com/vaskosmihaylov/nfi-custom-strategies.git" "vaskosmihaylov__nfi-custom-strategies" || echo "FAILED vaskosmihaylov/nfi-custom-strategies"
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/e0v1e/binance.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__e0v1e__binance.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/Bounce/KeltnerBounce_Shorts.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__Bounce__KeltnerBounce_Shorts.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/Bounce/BollingerBounce_Shorts.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__Bounce__BollingerBounce_Shorts.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/Bounce/KeltnerBounce.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__Bounce__KeltnerBounce.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/Bounce/BollingerBounce.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__Bounce__BollingerBounce.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/e0v1e/E0V1EAI.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__e0v1e__E0V1EAI.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/fastsupertrend/FastSupertrend_optim3_rsi_70.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__fastsupertrend__FastSupertrend_optim3_rsi_70.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/e0v1e/E0V1E_3.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__e0v1e__E0V1E_3.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/fastsupertrend/FastSupertrend_optim_quick3.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__fastsupertrend__FastSupertrend_optim_quick3.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/Fenix/FenixTopProfit.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__Fenix__FenixTopProfit.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/Fibbo/FibonacciEMATrendStrategy.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__Fibbo__FibonacciEMATrendStrategy.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/KamaFama/KamaFama_2_20250115.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__KamaFama__KamaFama_2_20250115.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/SimpleRSI/SimpleRSI_Shorts.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__SimpleRSI__SimpleRSI_Shorts.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/ichiv1_plus/IchimokuCloudBreakoutStrategy.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__ichiv1_plus__IchimokuCloudBreakoutStrategy.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/remiotore/GnF_V2.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__remiotore__GnF_V2.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/remiotore/ZaratustraV31.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__remiotore__ZaratustraV31.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/NewsHeliusBitqueryML/NewsHeliusBitqueryML.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__NewsHeliusBitqueryML__NewsHeliusBitqueryML.py" 2>/dev/null || true
cp "vaskosmihaylov__nfi-custom-strategies/user_data/strategies/Ai/BitcoinMLStrategy.py" "$PICKED/vaskosmihaylov__nfi-custom-strategies__user_data__strategies__Ai__BitcoinMLStrategy.py" 2>/dev/null || true
[ -d "versedpro__freqtrade-bot" ] || git clone --depth 1 "https://github.com/versedpro/freqtrade-bot.git" "versedpro__freqtrade-bot" || echo "FAILED versedpro/freqtrade-bot"
cp "versedpro__freqtrade-bot/freqtrade/templates/FreqaiExampleHybridStrategy.py" "$PICKED/versedpro__freqtrade-bot__freqtrade__templates__FreqaiExampleHybridStrategy.py" 2>/dev/null || true
cp "versedpro__freqtrade-bot/freqtrade/templates/FreqaiExampleStrategy.py" "$PICKED/versedpro__freqtrade-bot__freqtrade__templates__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "versedpro__freqtrade-bot/freqtrade/strategy/interface.py" "$PICKED/versedpro__freqtrade-bot__freqtrade__strategy__interface.py" 2>/dev/null || true
[ -d "vhphan__freqtrade_user_data" ] || git clone --depth 1 "https://github.com/vhphan/freqtrade_user_data.git" "vhphan__freqtrade_user_data" || echo "FAILED vhphan/freqtrade_user_data"
cp "vhphan__freqtrade_user_data/strategies/MeanReversionATR.py" "$PICKED/vhphan__freqtrade_user_data__strategies__MeanReversionATR.py" 2>/dev/null || true
cp "vhphan__freqtrade_user_data/strategies/MyIchimoku2.py" "$PICKED/vhphan__freqtrade_user_data__strategies__MyIchimoku2.py" 2>/dev/null || true
[ -d "vishalkumar2106__trading-system-vishal" ] || git clone --depth 1 "https://github.com/vishalkumar2106/trading-system-vishal.git" "vishalkumar2106__trading-system-vishal" || echo "FAILED vishalkumar2106/trading-system-vishal"
cp "vishalkumar2106__trading-system-vishal/strategies/my_crypto_strategy.py" "$PICKED/vishalkumar2106__trading-system-vishal__strategies__my_crypto_strategy.py" 2>/dev/null || true
[ -d "vrhom90__FTstrategy" ] || git clone --depth 1 "https://github.com/vrhom90/FTstrategy.git" "vrhom90__FTstrategy" || echo "FAILED vrhom90/FTstrategy"
cp "vrhom90__FTstrategy/smoothscalp.py" "$PICKED/vrhom90__FTstrategy__smoothscalp.py" 2>/dev/null || true
[ -d "wangc-joker__frq_ai" ] || git clone --depth 1 "https://github.com/wangc-joker/frq_ai.git" "wangc-joker__frq_ai" || echo "FAILED wangc-joker/frq_ai"
cp "wangc-joker__frq_ai/user_data/strategies/FreqaiExampleStrategy.py" "$PICKED/wangc-joker__frq_ai__user_data__strategies__FreqaiExampleStrategy.py" 2>/dev/null || true
cp "wangc-joker__frq_ai/user_data/strategies/NFIAIWrapperStrategy.py" "$PICKED/wangc-joker__frq_ai__user_data__strategies__NFIAIWrapperStrategy.py" 2>/dev/null || true
cp "wangc-joker__frq_ai/user_data/strategies/NostalgiaForInfinityX7.py" "$PICKED/wangc-joker__frq_ai__user_data__strategies__NostalgiaForInfinityX7.py" 2>/dev/null || true
[ -d "wangc-joker__ft_userdata" ] || git clone --depth 1 "https://github.com/wangc-joker/ft_userdata.git" "wangc-joker__ft_userdata" || echo "FAILED wangc-joker/ft_userdata"
cp "wangc-joker__ft_userdata/user_data/strategies/DualTrendCompressionRestartShortV1Strategy.py" "$PICKED/wangc-joker__ft_userdata__user_data__strategies__DualTrendCompressionRestartShortV1Strategy.py" 2>/dev/null || true
[ -d "wangc-joker__nfi-alpha-strategy" ] || git clone --depth 1 "https://github.com/wangc-joker/nfi-alpha-strategy.git" "wangc-joker__nfi-alpha-strategy" || echo "FAILED wangc-joker/nfi-alpha-strategy"
cp "wangc-joker__nfi-alpha-strategy/generated/parity_tmp/backtest-result-2026-04-25_09-45-21/backtest-result-2026-04-25_09-45-21_NostalgiaForInfinityX7.py" "$PICKED/wangc-joker__nfi-alpha-strategy__generated__parity_tmp__backtest-result-2026-04-25_09-45-21__backtest-result-2026-04-25_09-45-21_NostalgiaForInfinityX7.py" 2>/dev/null || true
cp "wangc-joker__nfi-alpha-strategy/strategies/AlphaRegimeStrategy.py" "$PICKED/wangc-joker__nfi-alpha-strategy__strategies__AlphaRegimeStrategy.py" 2>/dev/null || true
cp "wangc-joker__nfi-alpha-strategy/strategies/NFIRefactorStrategy.py" "$PICKED/wangc-joker__nfi-alpha-strategy__strategies__NFIRefactorStrategy.py" 2>/dev/null || true
[ -d "weaver-viii__freqtrade-1" ] || git clone --depth 1 "https://github.com/weaver-viii/freqtrade-1.git" "weaver-viii__freqtrade-1" || echo "FAILED weaver-viii/freqtrade-1"
cp "weaver-viii__freqtrade-1/user_data/strategies/bbl3h2rsistd.py" "$PICKED/weaver-viii__freqtrade-1__user_data__strategies__bbl3h2rsistd.py" 2>/dev/null || true
cp "weaver-viii__freqtrade-1/user_data/strategies/bbl3h3rsisharpe.py" "$PICKED/weaver-viii__freqtrade-1__user_data__strategies__bbl3h3rsisharpe.py" 2>/dev/null || true
cp "weaver-viii__freqtrade-1/user_data/strategies/bbrsi_for_hyperopts.py" "$PICKED/weaver-viii__freqtrade-1__user_data__strategies__bbrsi_for_hyperopts.py" 2>/dev/null || true
cp "weaver-viii__freqtrade-1/user_data/strategies/bbl3h1rsi.py" "$PICKED/weaver-viii__freqtrade-1__user_data__strategies__bbl3h1rsi.py" 2>/dev/null || true
cp "weaver-viii__freqtrade-1/user_data/strategies/bbl3rsih2.py" "$PICKED/weaver-viii__freqtrade-1__user_data__strategies__bbl3rsih2.py" 2>/dev/null || true
cp "weaver-viii__freqtrade-1/user_data/strategies/bbrsi.py" "$PICKED/weaver-viii__freqtrade-1__user_data__strategies__bbrsi.py" 2>/dev/null || true
cp "weaver-viii__freqtrade-1/user_data/strategies/bbl3h1.py" "$PICKED/weaver-viii__freqtrade-1__user_data__strategies__bbl3h1.py" 2>/dev/null || true
[ -d "wisarmy__exbot" ] || git clone --depth 1 "https://github.com/wisarmy/exbot.git" "wisarmy__exbot" || echo "FAILED wisarmy/exbot"
cp "wisarmy__exbot/exbot-py/strategies/ichiv1.py" "$PICKED/wisarmy__exbot__exbot-py__strategies__ichiv1.py" 2>/dev/null || true
cp "wisarmy__exbot/exbot-py/strategies/macd.py" "$PICKED/wisarmy__exbot__exbot-py__strategies__macd.py" 2>/dev/null || true
cp "wisarmy__exbot/exbot-py/strategies/istrategy.py" "$PICKED/wisarmy__exbot__exbot-py__strategies__istrategy.py" 2>/dev/null || true
[ -d "wtriantis__freqtrade_user_data" ] || git clone --depth 1 "https://github.com/wtriantis/freqtrade_user_data.git" "wtriantis__freqtrade_user_data" || echo "FAILED wtriantis/freqtrade_user_data"
cp "wtriantis__freqtrade_user_data/strategies/glassnodePolyStrat.py" "$PICKED/wtriantis__freqtrade_user_data__strategies__glassnodePolyStrat.py" 2>/dev/null || true
cp "wtriantis__freqtrade_user_data/strategies/glassnodeStrat.py" "$PICKED/wtriantis__freqtrade_user_data__strategies__glassnodeStrat.py" 2>/dev/null || true
cp "wtriantis__freqtrade_user_data/strategies/glasssnodeWeightedStrat.py" "$PICKED/wtriantis__freqtrade_user_data__strategies__glasssnodeWeightedStrat.py" 2>/dev/null || true
cp "wtriantis__freqtrade_user_data/strategies/LongSpotStrat.py" "$PICKED/wtriantis__freqtrade_user_data__strategies__LongSpotStrat.py" 2>/dev/null || true
cp "wtriantis__freqtrade_user_data/strategies/mvrvStrat.py" "$PICKED/wtriantis__freqtrade_user_data__strategies__mvrvStrat.py" 2>/dev/null || true
cp "wtriantis__freqtrade_user_data/strategies/SharpeShort.py" "$PICKED/wtriantis__freqtrade_user_data__strategies__SharpeShort.py" 2>/dev/null || true
cp "wtriantis__freqtrade_user_data/strategies/SharpeShortLong.py" "$PICKED/wtriantis__freqtrade_user_data__strategies__SharpeShortLong.py" 2>/dev/null || true
[ -d "xlciela__lain" ] || git clone --depth 1 "https://github.com/xlciela/lain.git" "xlciela__lain" || echo "FAILED xlciela/lain"
cp "xlciela__lain/lainvh.py" "$PICKED/xlciela__lain__lainvh.py" 2>/dev/null || true
cp "xlciela__lain/lain39.py" "$PICKED/xlciela__lain__lain39.py" 2>/dev/null || true
cp "xlciela__lain/lainlfw.py" "$PICKED/xlciela__lain__lainlfw.py" 2>/dev/null || true
cp "xlciela__lain/lainv11.py" "$PICKED/xlciela__lain__lainv11.py" 2>/dev/null || true
[ -d "xrunmasterx__freqtrade-cn" ] || git clone --depth 1 "https://github.com/xrunmasterx/freqtrade-cn.git" "xrunmasterx__freqtrade-cn" || echo "FAILED xrunmasterx/freqtrade-cn"
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/LSRICoreStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__LSRICoreStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/MultiTimeframeCapitalRegimeResearchStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__MultiTimeframeCapitalRegimeResearchStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/MultiTimeframeRegimeResearchStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__MultiTimeframeRegimeResearchStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/QQESupertrendStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__QQESupertrendStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/MeanReversionFullHistoryStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__MeanReversionFullHistoryStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/OkxOrderFlowAScoreStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__OkxOrderFlowAScoreStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/PineCostAwareFullHistoryStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__PineCostAwareFullHistoryStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/TradingViewSupertrendStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__TradingViewSupertrendStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/LowAdxVolumeFullHistoryStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__LowAdxVolumeFullHistoryStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/PineLongTrendTrackerStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__PineLongTrendTrackerStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/PriceFlowContinuationStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__PriceFlowContinuationStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/TimeframeBreakoutFullHistoryStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__TimeframeBreakoutFullHistoryStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/TrendFollowingFullHistoryStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__TrendFollowingFullHistoryStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/VolatilitySystem.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__VolatilitySystem.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/CounterMomentumFullHistoryStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__CounterMomentumFullHistoryStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/DonchianCounterMomentumRegimeStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__DonchianCounterMomentumRegimeStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/DonchianLogisticProspectiveStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__DonchianLogisticProspectiveStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/DonchianLowAdxParticipationStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__DonchianLowAdxParticipationStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/MultiTimeframeRegimeSwitchResearchStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__MultiTimeframeRegimeSwitchResearchStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/PriceFlowCrossVenueResearchStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__PriceFlowCrossVenueResearchStrategy.py" 2>/dev/null || true
cp "xrunmasterx__freqtrade-cn/ft_userdata/user_data/strategies/PriceFlowCapitalIntentResearchStrategy.py" "$PICKED/xrunmasterx__freqtrade-cn__ft_userdata__user_data__strategies__PriceFlowCapitalIntentResearchStrategy.py" 2>/dev/null || true
[ -d "xxxxxwater__bnb-btc_strastegy" ] || git clone --depth 1 "https://github.com/xxxxxwater/bnb-btc_strastegy.git" "xxxxxwater__bnb-btc_strastegy" || echo "FAILED xxxxxwater/bnb-btc_strastegy"
cp "xxxxxwater__bnb-btc_strastegy/bnb_btc_strategy/freqtrade_strategy.py" "$PICKED/xxxxxwater__bnb-btc_strastegy__bnb_btc_strategy__freqtrade_strategy.py" 2>/dev/null || true
[ -d "yanding__harmonic-divergence-strategy" ] || git clone --depth 1 "https://github.com/yanding/harmonic-divergence-strategy.git" "yanding__harmonic-divergence-strategy" || echo "FAILED yanding/harmonic-divergence-strategy"
cp "yanding__harmonic-divergence-strategy/user_data/strategies/NostalgiaForInfinityV8.py" "$PICKED/yanding__harmonic-divergence-strategy__user_data__strategies__NostalgiaForInfinityV8.py" 2>/dev/null || true
cp "yanding__harmonic-divergence-strategy/user_data/strategies/HarmonicDivergence.py" "$PICKED/yanding__harmonic-divergence-strategy__user_data__strategies__HarmonicDivergence.py" 2>/dev/null || true
[ -d "yili1992__stablecoin_arbi" ] || git clone --depth 1 "https://github.com/yili1992/stablecoin_arbi.git" "yili1992__stablecoin_arbi" || echo "FAILED yili1992/stablecoin_arbi"
cp "yili1992__stablecoin_arbi/reference/ArbiStrategy.py" "$PICKED/yili1992__stablecoin_arbi__reference__ArbiStrategy.py" 2>/dev/null || true
[ -d "ylxq008__strategies" ] || git clone --depth 1 "https://github.com/ylxq008/strategies.git" "ylxq008__strategies" || echo "FAILED ylxq008/strategies"
cp "ylxq008__strategies/user_data/strategies/futures/FAdxSmaStrategy.py" "$PICKED/ylxq008__strategies__user_data__strategies__futures__FAdxSmaStrategy.py" 2>/dev/null || true
cp "ylxq008__strategies/user_data/strategies/futures/TrendFollowingStrategy.py" "$PICKED/ylxq008__strategies__user_data__strategies__futures__TrendFollowingStrategy.py" 2>/dev/null || true
echo "picked files: $PICKED"
