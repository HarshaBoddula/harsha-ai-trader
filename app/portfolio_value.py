from pathlib import Path
import pandas as pd
import yfinance as yf

BASE_DIR = Path(__file__).resolve().parent.parent

journal = pd.read_csv(
    BASE_DIR / "reports" / "trade_journal.csv"
)

holdings = {}

for _, row in journal.iterrows():

    stock = row["Stock"]
    action = str(row["Action"]).upper()
    shares = row["Shares"]

    if stock not in holdings:
        holdings[stock] = 0

    if action == "BUY":
        holdings[stock] += shares

    elif action == "SELL":
        holdings[stock] -= shares

portfolio_value = 0

print("\n===== LIVE PORTFOLIO =====\n")

for stock, shares in holdings.items():

    if shares <= 0:
        continue

    data = yf.download(
        stock,
        period="5d",
        progress=False,
        auto_adjust=True
    )

    if hasattr(data.columns, "levels"):
        data.columns = data.columns.get_level_values(0)

    latest_price = data["Close"].iloc[-1]

    value = shares * latest_price

    portfolio_value += value

    print(
        f"{stock:<15}"
        f"Shares: {shares:<5}"
        f"Price: ₹{latest_price:.2f}"
        f" Value: ₹{value:.2f}"
    )

print(
    f"\nTotal Portfolio Value: ₹{portfolio_value:,.2f}"
)