# AstraTrade V3 Structure & Realtime
Separate Pine v6 indicator and strategy. V1/V2 and desktop unchanged.
Install the indicator in a new Pine Editor script, add to chart, save separately, and remove V2 from chart to avoid duplicates. The strategy is a separate script for Strategy Report.
## Features
- V2 intrabar previews and confirmed setups, countdown and last calculation preserved.
- Simplified SMC-style swing structure: confirmed pivots (default 5 right bars), BOS on closing break in the same/unknown direction, CHoCH on opposite break. No backdated signals; zones are current approximate ATR bands, not order blocks or liquidity detection. Initial break labeled BOS. Breaks require a close beyond the swing center, not zone edge.
- Higher-timeframe EMA trend from last closed HTF candle, defaults 5m and 15m on 1m chart. Invalid/equal/lower TF is N/A; enabling HTF filter with invalid TF blocks setups. Optional HTF and structure filters default OFF, preserving V2 base entries.
- Seven binary rule checks per direction; score is alignment count, not calibrated confidence or accuracy. Invalid HTFs contribute zero.
- Latest reference lines disappear after subsequent confirmed candle touches SL or TP3 (SL first if both), or after 40 bars by default. New confirmed setup supersedes previous. Not a position tracker; no partial fills or actual orders.
- Separate V3 strategy uses same confirmed entry conditions; flat-only, next available tick fills, 2R single target, 0.1% commission and 2 ticks slippage as illustrative defaults. Strategy does not model previews, indicator reference expiry, TP1/2/3 partial exits, or same-bar conservative reference touch convention. Compare settings and use out-of-sample data, standard candles and realistic costs.
## Test checklist
Compile both scripts in TradingView. Test XAUUSD 1m and 5m, adjust HTFs to be strictly higher than chart. Check open-bar previews and confirmed close, swing break markers without backdating, invalid HTF filter behavior, risk expiry/SL/TP3, reload consistency, strategy trades and fees. Review drawdown, number of trades, profit factor and net returns. No runtime or historical performance verified yet. This is analysis only; indicative/delayed feed still applies.
Docs: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/ and https://www.tradingview.com/pine-script-docs/concepts/strategies/
