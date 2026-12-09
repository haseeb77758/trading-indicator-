# AstraTrade Smart Indicator V1 — TradingView

Two independent Pine Script v6 files, original implementation. No desktop files changed.

## Install
1. Open a standard candlestick chart on TradingView.
2. Open Pine Editor; create a blank indicator and replace its contents with `AstraTrade-Indicator.pine`. Save and Add to chart.
3. For backtesting create a separate blank strategy, paste `AstraTrade-Strategy.pine`, Save and Add to chart. Open Strategy Tester (or Strategy Report).
4. In indicator settings, adjust EMA/RSI/Supertrend/ATR. Use matching settings in the strategy.
5. Optional alerts: select the BUY or SELL condition and Once Per Bar Close; alternatively choose Any alert() function call for a message with risk levels. Avoid creating both alert types for the same event unless duplicate notifications are desired.

## Rules
BUY: fast EMA above slow EMA, close above fast EMA, Supertrend bullish (direction < 0), RSI >= 55. SELL uses the reverse and RSI <= 45. Labels and alerts fire only at a confirmed candle close when the relevant confluence becomes true after being false. Defaults: EMA20/50, RSI14, Supertrend factor 3 / ATR10, risk ATR14 x 1.5. Invalid EMA order or overlapping RSI thresholds suppress entries. Warm-up enforced. No future-bar references or higher-timeframe lookahead. Live EMA, RSI and Supertrend visuals may still fluctuate intrabar. Chart history changes/data revisions can affect signals.

Indicator plots latest confirmed setup reference (signal close), SL and 1R/2R/3R targets, rounded to minimum tick. These are reference levels and persist until another setup, even after price hits them. They are not tracked positions or guarantees.

Strategy uses same setup logic, flat-only entries, no pyramiding or reversals. It ignores setups while in a position. Orders normally fill at the next available tick (next bar open on historical bars), and brackets are placed using frozen signal-bar ATR distance in ticks relative to actual simulated fill. Default exit is a single 2R target, not partial TP1/2/3. Indicator reference and strategy fill can differ. Entry date filter uses bar opening timestamps; existing positions can close outside the entry window. End date does not force liquidation.

## Backtest assumptions
Initial capital 10,000 in chart/default account currency, 10% equity position allocation (not 10% risk), 100% margins, 0.1% commission per fill and 2 ticks slippage are example assumptions, not broker-specific costs. Adjust sizing, costs and slippage in Strategy Properties. Test on standard candles; inspect same-bar bracket assumptions and use Bar Magnifier where available. Avoid optimized-only conclusions: use separate out-of-sample periods. No actual broker connection or automated trading.

## Acceptance checklist (pending TradingView runtime)
- Both scripts compile in Pine Editor v6 with no errors.
- Confirm labels appear only after candle close in replay/realtime; compare matching strategy setup inputs.
- Test XAUUSD, BTCUSD, EURUSD on 15m, 1h, 4h, including periods with both trends.
- Inspect Long and Short fills, tick-rounded brackets, gaps, and trades where both exits could be touched.
- Inspect total trades, net return after costs, profit factor, max drawdown and out-of-sample results. No accuracy or returns claimed.
- Invalid settings produce no setups; confirm alerts do not duplicate per condition.
- Verify alerts using a test alert, not a live order.

Static review only; actual TradingView compile, market results and alert delivery not yet verified.
Official docs: https://www.tradingview.com/pine-script-docs/concepts/strategies/ and https://www.tradingview.com/pine-script-docs/concepts/bar-states/
