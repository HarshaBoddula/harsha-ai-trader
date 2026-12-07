import os
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# SETTINGS
# ==========================================

symbol = "RELIANCE.NS"

# ==========================================
# DOWNLOAD DATA
# ==========================================

df = yf.download(
    symbol,
    period="2y",
    interval="1d",
    auto_adjust=True,
    progress=False
)

# Flatten MultiIndex columns if present
if hasattr(df.columns, "levels"):
    df.columns = df.columns.get_level_values(0)

close = df["Close"]

# ==========================================
# INDICATORS
# ==========================================

df["EMA20"] = close.ewm(
    span=20,
    adjust=False
).mean()

df["EMA50"] = close.ewm(
    span=50,
    adjust=False
).mean()

# ==========================================
# STRATEGY SIGNALS
# ==========================================

df["Signal"] = 0

df.loc[
    df["EMA20"] > df["EMA50"],
    "Signal"
] = 1

# ==========================================
# RETURNS
# ==========================================

df["Market_Return"] = df["Close"].pct_change()

df["Strategy_Return"] = (
    df["Signal"].shift(1)
    * df["Market_Return"]
)

# ==========================================
# EQUITY CURVES
# ==========================================

df["Market_Growth"] = (
    1 + df["Market_Return"]
).cumprod()

df["Strategy_Growth"] = (
    1 + df["Strategy_Return"]
).cumprod()

# ==========================================
# PERFORMANCE METRICS
# ==========================================

market_return = (
    (df["Market_Growth"].iloc[-1] - 1)
    * 100
)

strategy_return = (
    (df["Strategy_Growth"].iloc[-1] - 1)
    * 100
)

# Buy/Sell Counts
df["Position_Change"] = df["Signal"].diff()

buy_signals = (
    df["Position_Change"] == 1
).sum()

sell_signals = (
    df["Position_Change"] == -1
).sum()

# Maximum Drawdown
rolling_max = (
    df["Strategy_Growth"]
    .cummax()
)

drawdown = (
    df["Strategy_Growth"]
    - rolling_max
) / rolling_max

max_drawdown = drawdown.min() * 100

# CAGR
years = 2

cagr = (
    (
        df["Strategy_Growth"].iloc[-1]
    ) ** (1 / years)
    - 1
) * 100

# ==========================================
# OUTPUT
# ==========================================

print("\n======================================")
print("EMA20 / EMA50 BACKTEST RESULTS")
print("======================================\n")

print(f"Stock: {symbol}")
print(f"Stock Return: {market_return:.2f}%")
print(f"Strategy Return: {strategy_return:.2f}%")
print(f"CAGR: {cagr:.2f}%")
print(f"Max Drawdown: {max_drawdown:.2f}%")
print(f"Buy Signals: {buy_signals}")
print(f"Sell Signals: {sell_signals}")

# ==========================================
# SAVE REPORT
# ==========================================

os.makedirs(
    "reports",
    exist_ok=True
)

df.to_csv(
    "reports/reliance_backtest.csv"
)

print(
    "\nReport saved to:"
)
print(
    "reports/reliance_backtest.csv"
)

# ==========================================
# CHART
# ==========================================

ax = df[
    ["Market_Growth",
     "Strategy_Growth"]
].plot(
    figsize=(12, 6)
)

ax.set_title(
    "EMA20/EMA50 Strategy vs Buy & Hold"
)

ax.set_ylabel(
    "Portfolio Growth"
)

ax.grid(True)

plt.tight_layout()
plt.show()