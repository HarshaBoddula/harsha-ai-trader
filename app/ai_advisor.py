from pathlib import Path
import pandas as pd

# ==========================================
# LOAD SIGNALS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

signals = pd.read_csv(
    BASE_DIR / "reports" / "signals.csv"
)

print("\n===== HARSHA AI TRADE ADVISOR =====\n")

# ==========================================
# ANALYZE EACH STOCK
# ==========================================

for _, row in signals.iterrows():

    stock = row["Stock"]
    rsi = row["RSI"]
    trend = row["Trend"]
    signal = row["Signal"]

    score = 0
    reasons = []

    # ==========================================
    # TREND ANALYSIS
    # ==========================================

    if trend == "UPTREND":
        score += 1
        reasons.append(
            "Trend is positive"
        )
    else:
        reasons.append(
            "Trend is negative"
        )

    # ==========================================
    # RSI ANALYSIS
    # ==========================================

    if 40 <= rsi <= 60:
        score += 1
        reasons.append(
            "RSI is healthy"
        )

    elif rsi < 30:
        reasons.append(
            "RSI indicates oversold conditions"
        )

    elif rsi > 70:
        reasons.append(
            "RSI indicates overbought conditions"
        )

    # ==========================================
    # SIGNAL ANALYSIS
    # ==========================================

    if signal in [
        "BUY",
        "STRONG BUY",
        "WEAK BUY"
    ]:
        score += 1
        reasons.append(
            "Bullish signal detected"
        )

    elif signal in [
        "SELL",
        "STRONG SELL",
        "WEAK SELL"
    ]:
        reasons.append(
            "Bearish signal detected"
        )

    else:
        reasons.append(
            "No strong directional signal"
        )

    # ==========================================
    # CONFIDENCE
    # ==========================================

    confidence = round(
        (score / 3) * 100
    )

    # ==========================================
    # RECOMMENDATION
    # ==========================================

    if score == 3:
        recommendation = (
            "HIGH CONVICTION BUY"
        )

    elif score == 2:
        recommendation = (
            "BUY"
        )

    elif score == 1:
        recommendation = (
            "HOLD"
        )

    else:
        recommendation = (
            "AVOID"
        )

    # ==========================================
    # OUTPUT
    # ==========================================

    print("\n" + "=" * 60)
    print(stock)
    print("=" * 60)

    print(
        f"Signal: {signal}"
    )

    print(
        f"Trend: {trend}"
    )

    print(
        f"RSI: {rsi:.2f}"
    )

    print(
        f"Score: {score}/3"
    )

    print(
        f"Confidence: {confidence}%"
    )

    print(
        f"Recommendation: {recommendation}"
    )

    print("\nReasoning:")

    for reason in reasons:
        print(
            f" • {reason}"
        )

print("\n" + "=" * 60)
print("Analysis Complete")
print("=" * 60)