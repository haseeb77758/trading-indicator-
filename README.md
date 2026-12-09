# AstraTrade Terminal — Windows Desktop v0.3

Python desktop application with a dedicated maximized Windows WebView2 window. The Streamlit engine runs locally on a temporary loopback port, with no normal browser tab. Closing the window stops its engine. Premium dark UI, three chart skins, timeframe selection, candles/line/OHLC, EMA20/50, RSI14, MACD, simulated market heatmap and CSV export.

## Windows installation
1. Install Python 3.12 (https://www.python.org/downloads/) and Microsoft Edge WebView2 Runtime if missing (https://developer.microsoft.com/microsoft-edge/webview2/).
2. Download the repository ZIP and extract it.
3. Run Install.bat (internet required for dependencies).
4. Run Launch.bat to open the desktop window. For errors, inspect desktop.log.
5. Close the window to stop the local engine.

Existing users: pull the latest main branch, then rerun Install.bat to add the desktop dependency.

## Limitations
This is a desktop shell around the Python Streamlit interface, not a standalone native EXE or fully native widgets. Synthetic candles, quotes and volume only; no broker, orders, live data, actual AI, or account connection. Timeframes are separate synthetic series. No credentials needed. Never commit credentials to this public repo. Not a trading recommendation tool. Dependencies use ranges, not a lockfile.
