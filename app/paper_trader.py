import yfinance as yf
import pandas as pd
from config import STOCKS
from config import STARTING_CAPITAL

capital = STARTING_CAPITAL  # ₹100,000 starting capital

stocks = STOCKS

positions = []

print("\n===== PAPER TRADING SIMULATOR =====\n")

for stock in stocks:

    try:
        df = yf.download(
            stock,
            period="6mo",
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        if hasattr(df.columns, "levels"):
            df.columns = df.columns.get_level_values(0)

        close = df["Close"]

        df["EMA20"] = close.ewm(
            span=20,
            adjust=False
        ).mean()

        df["EMA50"] = close.ewm(
            span=50,
            adjust=False
        ).mean()

        latest = df.iloc[-1]

        price = latest["Close"]
        ema20 = latest["EMA20"]
        ema50 = latest["EMA50"]

        if ema20 > ema50:

            allocation = capital * 0.20

            shares = int(allocation / price)

            invested = shares * price

            positions.append({
                "Stock": stock,
                "Price": round(price, 2),
                "Shares": shares,
                "Invested": round(invested, 2)
            })

    except Exception as e:
        print(f"Error with {stock}: {e}")

portfolio = pd.DataFrame(positions)

if not portfolio.empty:

    total_invested = portfolio["Invested"].sum()
    cash_remaining = capital - total_invested

    print(portfolio.to_string(index=False))

    print("\n========== SUMMARY ==========\n")

    print(f"Starting Capital : ₹{capital:,.2f}")
    print(f"Invested         : ₹{total_invested:,.2f}")
    print(f"Cash Remaining   : ₹{cash_remaining:,.2f}")
    print(f"Positions Open   : {len(portfolio)}")

else:

    print("No stocks passed the strategy filters.")