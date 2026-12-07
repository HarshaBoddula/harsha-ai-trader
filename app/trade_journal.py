import os
import pandas as pd
from datetime import datetime

os.makedirs("reports", exist_ok=True)

journal_file = "reports/trade_journal.csv"

new_trade = {
    "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "Stock": "TCS.NS",
    "Action": "BUY",
    "Price": 2546.00,
    "Shares": 10
}

if os.path.exists(journal_file):
    journal = pd.read_csv(journal_file)
else:
    journal = pd.DataFrame(
        columns=[
            "Date",
            "Stock",
            "Action",
            "Price",
            "Shares"
        ]
    )

journal = pd.concat(
    [
        journal,
        pd.DataFrame([new_trade])
    ],
    ignore_index=True
)

journal.to_csv(
    journal_file,
    index=False
)

print("Trade recorded successfully.")