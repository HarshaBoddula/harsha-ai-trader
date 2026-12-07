import streamlit as st
import pandas as pd

# ==========================================
# PAGE CONFIG (MUST BE FIRST STREAMLIT CALL)
# ==========================================

st.set_page_config(
    page_title="Harsha AI Trader",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Harsha AI Trader")

st.caption(
    "AI-Assisted Trading Research Platform"
)

if st.button(
    "🔄 Refresh Dashboard"
):
    st.rerun()

st.caption(
    "Version 1.0"
)



# ==========================================
# SIDEBAR
# ==========================================

page = st.sidebar.radio(
    "Navigation",
    [
        "Daily Briefing",
        "Scanner",
        "Portfolio",
        "Backtests",
        "AI Advisor",
        "Market Summary",
        "Risk Manager",
        "Watchlist",
        "Alerts"
    ]
)



# ==========================================
# DAILY BRIEFING
# ==========================================

if page == "Daily Briefing":

    # ==========================================
    # LOAD SIGNALS FOR OVERVIEW
    # ==========================================

    st.header("📈 Daily Market Briefing")

    try:

        signals = pd.read_csv(
            "reports/signals.csv"
        )

        backtest = pd.read_csv(
            "reports/portfolio_backtest.csv"
        )

        # Top Opportunity

        if "Score" in signals.columns:

            best = (
                signals
                .sort_values(
                    by="Score",
                    ascending=False
                )
                .iloc[0]
            )

            st.success(
                f"🔥 Top Opportunity: "
                f"{best['Stock']} "
                f"| Score: {best['Score']} "
                f"| Signal: {best['Signal']}"
            )

        # Summary Metrics

        buy_count = (
            signals["Signal"]
            .astype(str)
            .str.contains("BUY")
            .sum()
        )

        sell_count = (
            signals["Signal"]
            .astype(str)
            .str.contains("SELL")
            .sum()
        )

        highest_rsi = (
            signals
            .sort_values(
                "RSI",
                ascending=False
            )
            .iloc[0]
        )

        lowest_rsi = (
            signals
            .sort_values(
                "RSI"
            )
            .iloc[0]
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Stocks Scanned",
            len(signals)
        )

        c2.metric(
            "BUY Signals",
            buy_count
        )

        c3.metric(
            "SELL Signals",
            sell_count
        )

        c4.metric(
            "Top RSI",
            highest_rsi["Stock"]
        )

        alert_count = (
            signals["Signal"]
            .astype(str)
            .str.contains("BUY|SELL")
            .sum()
        )

        if alert_count > 0:

            st.warning(
                f"🔔 {alert_count} Active Trading Alerts"
            )

        top5 = (
            signals
            .sort_values(
                "Score",
                ascending=False
            )
            .head(5)
        )

        st.subheader(
            "🔥 Top 5 Opportunities"
        )

        st.dataframe(
            top5,
            use_container_width=True
        )

        st.subheader(
            "📊 Opportunity Scores"
        )

        st.bar_chart(
            top5.set_index(
                "Stock"
            )["Score"]
        )

        st.subheader(
            "Market Highlights"
        )

        st.write(
            f"📈 Highest RSI: "
            f"{highest_rsi['Stock']} "
            f"({highest_rsi['RSI']:.2f})"
        )

        st.write(
            f"📉 Lowest RSI: "
            f"{lowest_rsi['Stock']} "
            f"({lowest_rsi['RSI']:.2f})"
        )

        # Best Backtest

        if "Return %" in backtest.columns:

            winner = (
                backtest
                .sort_values(
                    "Return %",
                    ascending=False
                )
                .iloc[0]
            )

            st.success(
                f"🏆 Best Backtest Stock: "
                f"{winner['Stock']} "
                f"({winner['Return %']:.2f}%)"
            )
            st.subheader(
                "✅ Morning Checklist"
            )

            st.checkbox(
                "Run Scanner"
            )

            st.checkbox(
                "Review BUY Signals"
            )

            st.checkbox(
                "Review Risk Manager"
            )

            st.checkbox(
                "Review Portfolio"
            )

            st.checkbox(
                "Review Alerts"
            )

    except Exception as e:

        st.error(
            f"Unable to generate briefing\n{e}"
        )

# ==========================================
# SCANNER PAGE
# ==========================================

elif page == "Scanner":

    st.header("Latest Trading Signals")

    try:

        signals = pd.read_csv(
            "reports/signals.csv"
        )

        st.download_button(
            label="📥 Download Signals CSV",
            data=signals.to_csv(index=False),
            file_name="signals.csv",
            mime="text/csv"
        )

        col1, col2 = st.columns(2)

        search_stock = col1.text_input(
            "🔍 Search Stock"
        )

        signal_filter = col2.selectbox(
            "Signal Filter",
            [
                "All",
                "BUY",
                "SELL"
            ]
        )

        filtered_signals = signals.copy()

        if search_stock:

            filtered_signals = (
                filtered_signals[
                    filtered_signals["Stock"]
                    .str.contains(
                        search_stock,
                        case=False,
                        na=False
                    )
                ]
            )

        if signal_filter == "BUY":

            filtered_signals = (
                filtered_signals[
                    filtered_signals["Signal"]
                    .astype(str)
                    .str.contains(
                        "BUY"
                    )
                ]
            )

        elif signal_filter == "SELL":

            filtered_signals = (
                filtered_signals[
                    filtered_signals["Signal"]
                    .astype(str)
                    .str.contains(
                        "SELL"
                    )
                ]
            )

        top_buys = filtered_signals[
            filtered_signals["Signal"]
            .astype(str)
            .str.contains("BUY")
        ]

        if "Score" in top_buys.columns:

            top_buys = (
                top_buys
                .sort_values(
                    "Score",
                    ascending=False
                )
            )

        st.subheader(
            "Best Opportunities"
        )

        if not top_buys.empty:
            st.dataframe(
                top_buys,
                use_container_width=True
            )
        else:
            st.info(
                "No BUY signals currently available."
            )

        st.subheader(
            "All Signals"
        )

        st.dataframe(
            filtered_signals,
            use_container_width=True
        )

    except Exception as e:

        st.error(
            f"Unable to load signals.csv\n\n{e}"
        )

# ==========================================
# PORTFOLIO PAGE
# ==========================================

elif page == "Portfolio":

    st.header("💼 Portfolio Analytics")

    try:

        import yfinance as yf

        journal = pd.read_csv(
            "reports/trade_journal.csv"
        )

        st.subheader(
            "💰 Portfolio Value"
        )

        starting_capital = 100000

        portfolio_value = 0

        holdings = {}

        for _, row in journal.iterrows():

            stock = row["Stock"]
            action = str(
                row["Action"]
            ).upper()

            shares = row["Shares"]

            if stock not in holdings:
                holdings[stock] = 0

            if action == "BUY":
                holdings[stock] += shares

            elif action == "SELL":
                holdings[stock] -= shares

        portfolio_rows = []

        for stock, shares in holdings.items():

            if shares <= 0:
                continue

            data = yf.download(
                stock,
                period="5d",
                progress=False,
                auto_adjust=True
            )

            if hasattr(
                data.columns,
                "levels"
            ):
                data.columns = (
                    data.columns
                    .get_level_values(0)
                )

            current_price = (
                data["Close"]
                .iloc[-1]
            )

            value = (
                shares
                * current_price
            )

            portfolio_value += value

            portfolio_rows.append({
                "Stock": stock,
                "Shares": shares,
                "Price": round(
                    current_price,
                    2
                ),
                "Value": round(
                    value,
                    2
                )
            })

        profit = (
            portfolio_value
            - starting_capital
        )

        roi = (
            profit
            / starting_capital
        ) * 100

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Portfolio Value",
            f"₹{portfolio_value:,.0f}"
        )

        c2.metric(
            "Profit / Loss",
            f"₹{profit:,.0f}"
        )

        c3.metric(
            "ROI %",
            f"{roi:.2f}%"
        )

        if portfolio_rows:

            st.subheader(
                "Current Holdings"
            )

            holdings_df = pd.DataFrame(
                portfolio_rows
            )

            holdings_df["Allocation %"] = (
                holdings_df["Value"]
                / portfolio_value
                * 100
            ).round(2)

            st.dataframe(
                holdings_df,
                use_container_width=True
            )

            st.subheader(
                "📊 Portfolio Allocation"
            )

            st.bar_chart(
                holdings_df.set_index(
                    "Stock"
                )["Allocation %"]
            )

            max_alloc = (
                holdings_df["Allocation %"]
                .max()
            )

            num_holdings = len(holdings_df)

            diversification_score = 100

            # Penalty for concentration

            if max_alloc > 40:
                diversification_score -= 20

            if max_alloc > 60:
                diversification_score -= 20

            if max_alloc > 80:
                diversification_score -= 20

            # Penalty for too few holdings

            if num_holdings < 5:
                diversification_score -= 10

            if num_holdings < 3:
                diversification_score -= 10

            diversification_score = max(
                diversification_score,
                0
            )

            st.metric(
                "📦 Diversification Score",
                f"{diversification_score}/100"
            )

            if diversification_score >= 90:

                st.success(
                    "✅ Excellent Diversification"
                )

            elif diversification_score >= 70:

                st.info(
                    "👍 Good Diversification"
                )

            elif diversification_score >= 50:

                st.warning(
                    "⚠️ Moderate Diversification"
                )

            else:

                st.error(
                    "🚨 Poor Diversification"
                )

            largest_holding = (
                holdings_df.loc[
                    holdings_df["Allocation %"].idxmax(),
                    "Stock"
                ]
            )

            if max_alloc > 40:

                st.warning(
                    f"⚠️ Portfolio concentration risk detected.\n\n"
                    f"{largest_holding} represents "
                    f"{max_alloc:.2f}% of the portfolio."
                )

            else:

                st.success(
                    "✅ Portfolio diversification looks healthy."
                )

            health_score = 100

            if max_alloc > 40:
                health_score -= 20

            if max_alloc > 60:
                health_score -= 20

            if max_alloc > 80:
                health_score -= 20

            st.metric(
                "🏥 Portfolio Health Score",
                f"{health_score}/100"
            )

            st.subheader(
                "⚖️ Rebalancing Suggestions"
            )

            target_allocation = 25

            for _, row in holdings_df.iterrows():

                stock = row["Stock"]
                allocation = row["Allocation %"]

                if allocation > target_allocation + 10:

                    st.warning(
                        f"{stock}: Consider reducing position "
                        f"({allocation:.2f}%)"
                    )

                elif allocation < target_allocation - 10:

                    st.info(
                        f"{stock}: Consider increasing position "
                        f"({allocation:.2f}%)"
                    )

                else:

                    st.success(
                        f"{stock}: Allocation looks balanced "
                        f"({allocation:.2f}%)"
                    )

        st.subheader(
            "Trade Journal"
        )

        st.dataframe(
            journal,
            use_container_width=True
        )

        st.subheader(
            "📊 Trade Journal Analytics"
        )

        total_trades = len(journal)

        c1, c2 = st.columns(2)

        c1.metric(
            "Total Trades",
            total_trades
        )

        c2.metric(
            "Unique Stocks",
            journal["Stock"].nunique()
        )

        activity = (
            journal["Stock"]
            .value_counts()
        )

        

        most_traded = (
            journal["Stock"]
            .value_counts()
            .idxmax()
        )

        most_traded_count = (
            journal["Stock"]
            .value_counts()
            .max()
        )

        st.info(
            f"🔥 Most Traded Stock: "
            f"{most_traded} "
            f"({most_traded_count} trades)"
        )

        if total_trades >= 20:

            trader_score = 100

        elif total_trades >= 10:

            trader_score = 80

        elif total_trades >= 5:

            trader_score = 60

        else:

            trader_score = 40

        st.metric(
            "🎯 Trader Activity Score",
            f"{trader_score}/100"
        )

        st.subheader(
            "📈 Trading Activity"
            )
        
        st.bar_chart(
            activity
        )

    except Exception as e:

        st.warning(
            f"Unable to load journal\n{e}"
        )
# ==========================================
# BACKTEST PAGE
# ==========================================

elif page == "Backtests":

    st.header(
        "Portfolio Backtest Results"
    )

    try:

        backtest = pd.read_csv(
            "reports/portfolio_backtest.csv"
        )

        st.dataframe(
            backtest,
            use_container_width=True
        )

        if (
            "Return %" in backtest.columns
        ):

            st.subheader(
                "Strategy Returns"
            )

            chart = backtest.set_index(
                "Stock"
            )["Return %"]

            st.bar_chart(
                chart
            )

            if "Return %" in backtest.columns:

                best_stock = (
                    backtest
                    .sort_values(
                        "Return %",
                        ascending=False
                    )
                    .iloc[0]
                )

                st.success(
                    f"🏆 Best Strategy Stock: {best_stock['Stock']} "
                    f"({best_stock['Return %']:.2f}%)"
                )

    except Exception:

        st.warning(
            "portfolio_backtest.csv not found."
        )

# ==========================================
# AI ADVISOR PAGE
# ==========================================

elif page == "AI Advisor":

    st.header("🤖 AI Trade Advisor")

    try:

        signals = pd.read_csv(
            "reports/signals.csv"
        )

        for _, row in signals.iterrows():

            stock = row["Stock"]
            signal = row["Signal"]
            trend = row["Trend"]
            rsi = row["RSI"]

            score = 0
            reasons = []

            if trend == "UPTREND":
                score += 1
                reasons.append(
                    "Trend is positive"
                )
            else:
                reasons.append(
                    "Trend is negative"
                )

            if 40 <= rsi <= 60:
                score += 1
                reasons.append(
                    "RSI is healthy"
                )

            elif rsi < 30:
                reasons.append(
                    "RSI indicates oversold"
                )

            elif rsi > 70:
                reasons.append(
                    "RSI indicates overbought"
                )

            if signal in [
                "BUY",
                "STRONG BUY",
                "WEAK BUY"
            ]:
                score += 1
                reasons.append(
                    "Bullish signal detected"
                )

            confidence = round(
                (score / 3) * 100
            )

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

            with st.expander(stock):

                col1, col2 = st.columns(2)

                col1.write(
                    f"Signal: {signal}"
                )

                col2.write(
                    f"Trend: {trend}"
                )

                st.write(
                    f"RSI: {rsi:.2f}"
                )

                st.progress(
                    confidence / 100
                )

                st.write(
                    f"Confidence: {confidence}%"
                )

                if recommendation == "HIGH CONVICTION BUY":
                    st.success(
                        recommendation
                    )

                elif recommendation == "BUY":
                    st.info(
                        recommendation
                    )

                elif recommendation == "HOLD":
                    st.warning(
                        recommendation
                    )

                else:
                    st.error(
                        recommendation
                    )

                st.write(
                    "Reasons:"
                )

                for reason in reasons:

                    st.write(
                        f"• {reason}"
                    )

    except Exception as e:

        st.error(str(e))
elif page == "Market Summary":

    st.header(
        "📊 Daily Market Summary"
    )

    signals = pd.read_csv(
        "reports/signals.csv"
    )

    st.write(
        f"Total Stocks: {len(signals)}"
    )

    st.write(
        f"BUY Signals: "
        f"{signals['Signal'].astype(str).str.contains('BUY').sum()}"
    )

    st.write(
        f"SELL Signals: "
        f"{signals['Signal'].astype(str).str.contains('SELL').sum()}"
    )
# ==========================================
# RISK MANAGER
# ==========================================

elif page == "Risk Manager":

    st.header("🛡️ Risk Manager")

    capital = st.number_input(
        "Trading Capital (₹)",
        min_value=10000,
        value=100000,
        step=10000,
        key="capital_input"
    )

    risk_percent = st.slider(
        "Risk Per Trade (%)",
        min_value=1,
        max_value=10,
        value=2,
        key="risk_percent_slider"
    )

    stop_loss_percent = st.slider(
        "Stop Loss (%)",
        min_value=1,
        max_value=20,
        value=5,
        key="stop_loss_slider"
    )


    st.subheader(
        "🎯 Trade Setup Analyzer"
    )

    entry_price = st.number_input(
        "Entry Price (₹)",
        min_value=1.0,
        value=2500.0,
        key="risk_entry_price"
    )

    stop_loss_price = st.number_input(
        "Stop Loss Price (₹)",
        min_value=1.0,
        value=2400.0,
        key="risk_stop_loss"
    )

    target_price = st.number_input(
        "Target Price (₹)",
        min_value=1.0,
        value=2800.0,
        key="risk_target"
    )

    risk_per_share = (
        entry_price
        - stop_loss_price
    )

    reward_per_share = (
        target_price
        - entry_price
    )

    if risk_per_share > 0:

        rr_ratio = (
            reward_per_share
            / risk_per_share
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Risk / Share",
            f"₹{risk_per_share:.2f}"
        )

        c2.metric(
            "Reward / Share",
            f"₹{reward_per_share:.2f}"
        )

        c3.metric(
            "Risk/Reward",
            f"{rr_ratio:.2f}"
        )

        if rr_ratio >= 3:

            st.success(
                "✅ Excellent Setup"
            )

        elif rr_ratio >= 2:

            st.info(
                "👍 Good Setup"
            )

        elif rr_ratio >= 1:

            st.warning(
                "⚠️ Average Setup"
            )

        else:

            st.error(
                "❌ Poor Setup"
            )

    risk_amount = (
        capital
        * risk_percent
        / 100
    )

    risk_per_share = (
        entry_price
        - stop_loss_price
    )

    if risk_per_share > 0:

        shares_allowed = (
            risk_amount
            / risk_per_share
        )

        position_value = (
            shares_allowed
            * entry_price
        )

    else:

        shares_allowed = 0
        position_value = 0

    position_size = (
        risk_amount
        / (stop_loss_percent / 100)
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "Maximum Risk",
        f"₹{risk_amount:,.0f}"
    )

    c2.metric(
        "Suggested Position Size",
        f"₹{position_size:,.0f}"
    )

    st.info(
        f"""
        With ₹{capital:,.0f} capital,
        risking {risk_percent}% per trade
        and a {stop_loss_percent}% stop loss:

        Maximum loss per trade = ₹{risk_amount:,.0f}

        Recommended position size = ₹{position_size:,.0f}
        """
    )

    if risk_percent <= 2:
        st.success(
            "✅ Conservative Risk"
        )

    elif risk_percent <= 5:
        st.warning(
            "⚠️ Moderate Risk"
        )

    else:
        st.error(
            "🚨 High Risk"
        )

    st.subheader(
    "Suggested Trade"
)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Risk / Share",
        f"₹{risk_per_share:.2f}"
    )

    c2.metric(
        "Shares Allowed",
        f"{int(shares_allowed)}"
    )

    c3.metric(
        "Position Value",
        f"₹{position_value:,.0f}"
    )
# ==========================================
# WATCHLIST
# ==========================================

# ==========================================
# WATCHLIST
# ==========================================

elif page == "Watchlist":

    st.header("📋 Trading Watchlist")

    try:

        signals = pd.read_csv(
            "reports/signals.csv"
        )

        # Top Opportunities
        st.subheader(
            "🔥 Top 5 Opportunities"
        )

        if "Score" in signals.columns:

            top5 = (
                signals
                .sort_values(
                    by="Score",
                    ascending=False
                )
                .head(5)
            )

            st.dataframe(
                top5,
                use_container_width=True
            )

            st.bar_chart(
                top5
                .set_index("Stock")
                ["Score"]
            )

        # Highest RSI
        st.subheader(
            "📈 Highest RSI Stocks"
        )

        highest_rsi = (
            signals
            .sort_values(
                by="RSI",
                ascending=False
            )
            .head(5)
        )

        st.dataframe(
            highest_rsi[
                [
                    "Stock",
                    "RSI",
                    "Signal"
                ]
            ],
            use_container_width=True
        )

        # Lowest RSI
        st.subheader(
            "📉 Lowest RSI Stocks"
        )

        lowest_rsi = (
            signals
            .sort_values(
                by="RSI",
                ascending=True
            )
            .head(5)
        )

        st.dataframe(
            lowest_rsi[
                [
                    "Stock",
                    "RSI",
                    "Signal"
                ]
            ],
            use_container_width=True
        )

        # BUY Signals
        st.subheader(
            "✅ BUY Opportunities"
        )

        buy_signals = signals[
            signals["Signal"]
            .astype(str)
            .str.contains("BUY")
        ]

        if not buy_signals.empty:

            st.dataframe(
                buy_signals,
                use_container_width=True
            )

        else:

            st.info(
                "No BUY opportunities available."
            )

        # SELL Signals
        st.subheader(
            "❌ SELL Opportunities"
        )

        sell_signals = signals[
            signals["Signal"]
            .astype(str)
            .str.contains("SELL")
        ]

        if not sell_signals.empty:

            st.dataframe(
                sell_signals,
                use_container_width=True
            )

        else:

            st.info(
                "No SELL opportunities available."
            )

    except Exception as e:

        st.error(
            f"Unable to load watchlist\n\n{e}"
        )
# ==========================================
# ALERTS
# ==========================================

elif page == "Alerts":

    st.header("🔔 Trading Alerts")

    try:

        signals = pd.read_csv(
            "reports/signals.csv"
        )

        alert_stocks = signals[
            signals["Signal"]
            .astype(str)
            .str.contains("BUY|SELL")
        ]

        if not alert_stocks.empty:

            st.subheader(
                "Action Required"
            )

            st.dataframe(
                alert_stocks,
                use_container_width=True
            )

            strong_buys = alert_stocks[
                alert_stocks["Signal"]
                .astype(str)
                .str.contains(
                    "STRONG BUY|BUY"
                )
            ]

            strong_sells = alert_stocks[
                alert_stocks["Signal"]
                .astype(str)
                .str.contains(
                    "STRONG SELL|SELL"
                )
            ]

            c1, c2 = st.columns(2)

            c1.metric(
                "BUY Alerts",
                len(strong_buys)
            )

            c2.metric(
                "SELL Alerts",
                len(strong_sells)
            )

        else:

            st.success(
                "No alerts today."
            )

    except Exception as e:

        st.error(
            f"Unable to load alerts\n{e}"
        )

st.divider()

st.caption(
    "Harsha AI Trader v1.0 | Built with Python, Streamlit and Yahoo Finance"
)