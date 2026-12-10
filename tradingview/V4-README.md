# AstraTrade V4 Pro Clean Edition
Separate Pine v6 indicator. V1/V2/V3, V3 strategy and desktop files are unchanged.

## Installation
Open AstraTrade-V4-Pro-Clean.pine (Raw), copy all, create a separate Pine Editor indicator, paste, save as V4, Add to chart. Remove older indicator instances from chart (not saved scripts). Settings > Inputs > Display > Chart display: Clean (default) or Advanced. For a line-free chart disable Latest active reference levels as well. The TradingView volume indicator and any paper-trading order/position lines are separate and not controlled by this script.

## Display
Clean hides EMA/Supertrend plots and swing zones but retains their calculations, small BOS/CHoCH labels (optional), signal labels, a compact 9-row panel and short latest active risk segments. Advanced restores optional trend plots, zones, longer levels and a 15-row panel. Already credited target lines disappear by default (Keep reached target lines restores them). Changing display options recalculates but does not intentionally change signal rules.

## Signals
V3 core confluence, optional structure/HTF filters and candle-close confirmed transitions preserved. Cooldown default 5 bars across both directions (0 disables); same-direction setups while an existing reference is active are suppressed by default (toggle). Blocked transitions are dropped, not queued or reissued when the cooldown expires. Opposite eligible signals replace existing references. Live preview may disappear and does not count as a confirmed setup; no guarantee of earlier or more accurate signals.

## Tracking
Reference close and ATR risk frozen on confirmed signal. Subsequent closed candle OHLC touches credit TP1/2/3 cumulatively (1R/2R/3R); signal candle excluded. If SL and a new target both touch in one bar, SL takes priority conservatively; earlier credits remain. TP3, SL or expiry (default 40 bars) ends reference and removes all chart levels; eligible new setup replaces it. Dashboard keeps latest reference outcome until next confirmed signal. Advanced totals are counts of reference events on loaded chart history, not profit, trades or a win rate. No actual orders or partial exits. Intrabar previews and candle countdown depend on feed updates. Indicative/delayed feed cannot be unlocked by Pine. V3 strategy is unchanged and does not model new V4 cooldown or tracking, so it is not a V4 backtest.

## Acceptance checklist (TradingView runtime pending)
- Compile V4 in Pine v6; verify Clean default and switch to Advanced/back.
- Disable all optional display elements and confirm signal calculations are unaffected.
- Compare cooldown 0 and duplicate suppression OFF against V3 signal labels with identical settings.
- Verify cooldown 5, same-direction suppression, opposite replacement, no queued signals.
- Test both directions, TP1/TP2 cumulative touches, TP3 removal, stop-first same-bar ambiguity, expiry, signal candle exclusion and reload consistency.
- Verify live preview and confirmed alerts, without placing orders. No live profitability claim.
