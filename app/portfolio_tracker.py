import pandas as pd

journal = pd.read_csv(
    "reports/trade_journal.csv"
)

print("\n===== TRADE JOURNAL =====\n")

print(journal)

summary = (
    journal
    .groupby("Stock")
    ["Shares"]
    .sum()
)

print("\n===== CURRENT HOLDINGS =====\n")

print(summary)