# AstraTrade V2 Real-Time Edition
Original V1 and backtest strategy remain unchanged. V2 runs on every available TradingView realtime update. It does not supply an independent quote feed or unlock delayed data.

Install: open AstraTrade-V2-Realtime.pine (Raw), copy all, replace the current Pine Editor script, Add to chart, and Save As a separate V2 script. Remove the V1 chart instance to avoid duplicate overlays. Choose 1m or 5m and check the provider's actual data status.

Amber BUY?/SELL? = provisional intrabar transition (can disappear). Green BUY/red SELL = confirmed bar-close transition; confirmed rules match V1. Bull/bear alignment can persist without new transition labels. WAIT is valid. Historical bars do not recreate intrabar previews. Optional preview notifications are off by default, at most once per direction per bar using Any alert() function call; delivery depends on TradingView plan. Confirmed alerts also available separately.

Latest risk reference, SL and 1R/2R/3R lines replace historical stair-step clutter. Amber dashed levels are provisional and can change. Last confirmed reference levels remain until the next confirmed setup, not open orders. Dashboard candle countdown and last calculation update only when the feed causes the script to execute (not an independent timer). Last calculation time is not exchange quote timestamp. Feed delays/indicative data still apply. No guaranteed accuracy, actual trade execution or broker connection.

Runtime acceptance pending: compile in TradingView Pine v6; observe an open time-based candle with actual incoming updates, inspect countdown and preview appearance/disappearance, compare confirmed labels against V1, reload and verify confirmed historical labels, test alert deduplication and latest levels. V1 strategy tests confirmed rules only, not intrabar previews. No intrabar backtest performance claimed.
