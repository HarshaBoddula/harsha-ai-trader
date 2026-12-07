import os
import yfinance as yf
import ta
import pandas as pd

from config import STOCKS

stocks = STOCKS

results = []

for stock in stocks:
    try:
        df = yf.download(
            stock,
            period="6mo",
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        if df.empty:
            continue

        # Remove MultiIndex columns if present
        if hasattr(df.columns, "levels"):
            df.columns = df.columns.get_level_values(0)

        close = df["Close"]

        # EMA Trend Indicators
        df["EMA20"] = close.ewm(span=20, adjust=False).mean()
        df["EMA50"] = close.ewm(span=50, adjust=False).mean()

        # RSI
        df["RSI"] = ta.momentum.RSIIndicator(close).rsi()

        # MACD
        macd = ta.trend.MACD(close)
        df["MACD"] = macd.macd()
        df["MACD_SIGNAL"] = macd.macd_signal()

        latest = df.iloc[-1]

        close_price = latest["Close"]
        rsi = latest["RSI"]
        ema20 = latest["EMA20"]
        ema50 = latest["EMA50"]
        macd_value = latest["MACD"]
        macd_signal = latest["MACD_SIGNAL"]

        # Trend Detection
        trend = "UPTREND" if ema20 > ema50 else "DOWNTREND"

        # Signal Generation
        if rsi < 30 and macd_value > macd_signal:
            signal = "STRONG BUY"

        elif rsi > 70 and macd_value < macd_signal:
            signal = "STRONG SELL"

        elif macd_value > macd_signal and rsi < 70:
            signal = "BUY"

        elif macd_value < macd_signal and rsi > 30:
            signal = "SELL"

        else:
            signal = "HOLD"

        # Trend Filter
        if trend == "DOWNTREND" and signal == "BUY":
            signal = "WEAK BUY"

        elif trend == "UPTREND" and signal == "SELL":
            signal = "WEAK SELL"

        # Scoring System
        score = 0

        if trend == "UPTREND":
            score += 1

        if macd_value > macd_signal:
            score += 1

        if 30 < rsi < 70:
            score += 1

        results.append({
            "Stock": stock,
            "Close": round(close_price, 2),
            "RSI": round(rsi, 2),
            "EMA20": round(ema20, 2),
            "EMA50": round(ema50, 2),
            "Trend": trend,
            "Score": score,
            "Signal": signal
        })

    except Exception as e:
        print(f"Error with {stock}: {e}")

# Create DataFrame
result_df = pd.DataFrame(results)

# Rank strongest stocks first
result_df = result_df.sort_values(
    by=["Score", "RSI"],
    ascending=[False, False]
)

# Create reports folder automatically
os.makedirs("reports", exist_ok=True)

# Save report
result_df.to_csv(
    "reports/signals.csv",
    index=False
)

print("\n===== AI TRADING SCANNER =====\n")
print(result_df.to_string(index=False))

print("\nReport saved: reports/signals.csv")