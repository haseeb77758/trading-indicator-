# AstraTrade Terminal — Windows v0.2

Local Streamlit demo with premium dark UI, three chart skins, working timeframe selection, candles/line/OHLC, EMA20/50, RSI14, MACD, simulated market heatmap and CSV export. Rebuilt from the supplied prototype; no live data, broker, trained AI, real account, or orders. Not a trading recommendation tool.

## Windows installation
1. Install Python 3.12 from https://www.python.org/downloads/ and enable PATH.
2. Download this repository via Code > Download ZIP and extract it.
3. Run Install.bat (internet required to download Python dependencies).
4. Run Launch.bat. Open http://127.0.0.1:8501 if needed.
5. Close the command window to stop the server.

The app is bound to localhost. No keys needed. Do not commit passwords or API keys to this public repository.

## Limitations
Synthetic data is seeded and cached, not real market history; demo timeframes generate separate series, not aggregated market candles. Indicators are descriptive. News, broker execution, paper trading, persistent positions and native EXE are not implemented. Windows runtime and UI testing are pending. Dependencies are ranges rather than a tested lockfile.
