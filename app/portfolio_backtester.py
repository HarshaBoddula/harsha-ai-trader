import os
import yfinance as yf
import pandas as pd

from config import STOCKS

stocks = STOCKS

results = []

for stock in stocks:

    try:
        df = yf.download(
            stock,
            period="2y",
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        if df.empty:
            continue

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

        df["Signal"] = 0

        df.loc[
            df["EMA20"] > df["EMA50"],
            "Signal"
        ] = 1

        df["Market_Return"] = (
            df["Close"].pct_change()
        )

        df["Strategy_Return"] = (
            df["Signal"].shift(1)
            * df["Market_Return"]
        )

        df["Strategy_Growth"] = (
            1 + df["Strategy_Return"]
        ).cumprod()

        strategy_return = (
            (
                df["Strategy_Growth"].iloc[-1]
                - 1
            )
            * 100
        )

        rolling_max = (
            df["Strategy_Growth"]
            .cummax()
        )

        drawdown = (
            df["Strategy_Growth"]
            - rolling_max
        ) / rolling_max

        max_drawdown = (
            drawdown.min()
            * 100
        )

        results.append({
            "Stock": stock,
            "Return %": round(
                strategy_return, 2
            ),
            "Max DD %": round(
                max_drawdown, 2
            )
        })

    except Exception as e:
        print(
            f"Error with {stock}: {e}"
        )

result_df = pd.DataFrame(results)

result_df = result_df.sort_values(
    by="Return %",
    ascending=False
)

os.makedirs(
    "reports",
    exist_ok=True
)

result_df.to_csv(
    "reports/portfolio_backtest.csv",
    index=False
)

print(
    "\n===== PORTFOLIO BACKTEST =====\n"
)

print(
    result_df.to_string(index=False)
)

print(
    "\nReport saved to reports/portfolio_backtest.csv"
)