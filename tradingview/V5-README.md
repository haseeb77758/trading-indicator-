# AstraTrade V5 Precision Edition

V4 and older files unchanged. Default Clean display, same hidden trend calculations, reference tracking, 5-bar cooldown and same-direction suppression. V5 adds:
- Classic profile: V4 signal behavior; Balanced (default): ADX >= 20, directional DMI alignment, maximum 2 ATR distance from fast EMA, optional relative volume (off by default; may be tick volume). Strict retest: Balanced gates plus a confirmed swing break followed within 12 bars by a candle whose extreme is inside a 0.25 ATR band around that break and whose close reclaims it. No retest on breakout candle. Confirmed close beyond wrong-side tolerance or expiry invalidates the watch. One accepted strict signal consumes the watch. No claim of accuracy gains.
- Balanced transitions from false to true full gated alignment. Blocked transitions are dropped, not queued. More filtering may delay or miss moves. ADX is strength, not direction. Relative volume may be unavailable; enabling it then blocks non-Classic setups. Classic ignores the new quality gates.
- Dashboard shows profile, ADX, stretch, retest watch and explicit waiting states. Keep Clean by default.
- Separate strategy uses identical signal and reference state on confirmed bars; flat-only next-tick simulated fills, 2R bracket, 0.1% commission, 2 ticks slippage; default 10% allocation, not 10% risk. Reference TP touch counts are not strategy fills, P/L or win rate. Strategy ignores signals while open, and exits on its own bracket rather than reference expiry or replacement. No intrabar preview performance is claimed.

## Install
Create a new Pine script, paste AstraTrade-V5-Precision.pine, add to chart and save separately. Remove V4 from chart only. For Strategy Report, add AstraTrade-V5-Strategy.pine separately (remove indicator temporarily for clean chart). Use standard candles, matching inputs, realistic costs. Compare Classic/Balanced/Strict retest on the same sample and unseen periods.

## Acceptance checks (pending runtime)
Compile both in Pine v6, confirm display modes, V4 parity in Classic, no lookahead in closed HTF data, retest only after confirmed breakout, invalidation/expiry, ADX/stretch/volume gates, cooldown, TP lifecycle, compare historical confirmed labels. Inspect strategy costs, trades, drawdown, profit factor and out-of-sample performance; no profitability verified. Feed may be indicative/delayed; script cannot change that. No automated real trades.
