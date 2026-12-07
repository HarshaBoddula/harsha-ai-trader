import yfinance as yf
import ta

symbol = "RELIANCE.NS"

df = yf.download(
    symbol,
    period="6mo",
    interval="1d",
    auto_adjust=True
)

# Remove MultiIndex columns
df.columns = df.columns.get_level_values(0)

close = df["Close"]

df["RSI"] = ta.momentum.RSIIndicator(close).rsi()

macd = ta.trend.MACD(close)
df["MACD"] = macd.macd()
df["MACD_SIGNAL"] = macd.macd_signal()

latest = df.iloc[-1]

print(f"\n{symbol}")
print(f"Close: {latest['Close']:.2f}")
print(f"RSI: {latest['RSI']:.2f}")
print(f"MACD: {latest['MACD']:.2f}")
print(f"MACD Signal: {latest['MACD_SIGNAL']:.2f}")

if latest["RSI"] < 30 and latest["MACD"] > latest["MACD_SIGNAL"]:
    signal = "STRONG BUY"

elif latest["RSI"] > 70 and latest["MACD"] < latest["MACD_SIGNAL"]:
    signal = "STRONG SELL"

elif latest["MACD"] > latest["MACD_SIGNAL"]:
    signal = "BUY"

elif latest["MACD"] < latest["MACD_SIGNAL"]:
    signal = "SELL"

else:
    signal = "HOLD"

print(f"Signal: {signal}")