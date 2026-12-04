
import os
import streamlit as st
import pandas as pd
import plotly.express as px


# -------------------------
# File Path
# -------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SALES_FILE = os.path.join(BASE_DIR, "sales.xlsx")


def ana():

    st.title("📊 Smart Business Analytics")

    st.markdown(
        "<h5 style='color:gray;'>Transform Sales Data into Business Insights</h5>",
        unsafe_allow_html=True
    )

    st.divider()

    # -------------------------
    # Read Excel File
    # -------------------------

    try:
        df = pd.read_excel(SALES_FILE, engine="openpyxl")

    except FileNotFoundError:
        st.error("Sales file not found. Please check sales.xlsx in the SMAS folder.")
        return

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Check whether sales data exists
    if df.empty:
        st.warning("No sales records available for analytics.")
        return

    # Check required columns
    required_columns = [
        "DATE",
        "REVENUE",
        "GROSS PROFIT",
        "CATEGORY",
        "PAYMENT METHOD",
        "QUANTITY SOLD"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        st.error(
            f"Missing columns in sales.xlsx: {', '.join(missing_columns)}"
        )
        return

    # Convert DATE column to datetime
    df["DATE"] = pd.to_datetime(
        df["DATE"], errors="coerce"
    )

    # Convert numeric columns
    df["REVENUE"] = pd.to_numeric(
        df["REVENUE"], errors="coerce"
    ).fillna(0)

    df["GROSS PROFIT"] = pd.to_numeric(
        df["GROSS PROFIT"], errors="coerce"
    ).fillna(0)

    df["QUANTITY SOLD"] = pd.to_numeric(
        df["QUANTITY SOLD"], errors="coerce"
    ).fillna(0)

    # Remove rows with invalid dates
    df = df.dropna(subset=["DATE"])

    if df.empty:
        st.warning("No valid sales dates found in the dataset.")
        return

    # -------------------------
    # Weekly Revenue and Profit
    # -------------------------

    col1, col2 = st.columns(2)

    # Weekly Revenue Trend
    with col1:

        weekly_revenue = (
            df.groupby(pd.Grouper(key="DATE", freq="W"))["REVENUE"]
            .sum()
            .reset_index()
        )

        st.subheader("📈 Weekly Revenue Trend")

        fig_revenue = px.line(
            weekly_revenue,
            x="DATE",
            y="REVENUE",
            markers=True,
            title="Weekly Revenue Trend"
        )

        fig_revenue.update_layout(
            xaxis_title="Week",
            yaxis_title="Revenue (₹)"
        )

        st.plotly_chart(
            fig_revenue,
            use_container_width=True,
            key="weekly_revenue_chart"
        )

    # Weekly Profit Trend
    with col2:

        weekly_profit = (
            df.groupby(pd.Grouper(key="DATE", freq="W"))["GROSS PROFIT"]
            .sum()
            .reset_index()
        )

        st.subheader("📈 Weekly Profit Trend")

        fig_profit = px.line(
            weekly_profit,
            x="DATE",
            y="GROSS PROFIT",
            markers=True,
            title="Weekly Profit Trend"
        )

        fig_profit.update_layout(
            xaxis_title="Week",
            yaxis_title="Profit (₹)"
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True,
            key="weekly_profit_chart"
        )

    st.divider()

    # -------------------------
    # Revenue and Profit by Category
    # -------------------------

    col1, col2 = st.columns(2)

    # Revenue by Category
    with col1:

        st.subheader("💰 Revenue by Category")

        category_revenue = (
            df.groupby("CATEGORY")["REVENUE"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
            .reset_index()
        )

        fig = px.bar(
            category_revenue,
            x="CATEGORY",
            y="REVENUE",
            color="CATEGORY",
            text_auto=True,
            title="Revenue by Category"
        )

        fig.update_layout(
            xaxis_title="Category",
            yaxis_title="Revenue (₹)",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Profit by Category
    with col2:

        st.subheader("📈 Profit by Category")

        category_profit = (
            df.groupby("CATEGORY")["GROSS PROFIT"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
            .reset_index()
        )

        fig = px.bar(
            category_profit,
            x="CATEGORY",
            y="GROSS PROFIT",
            color="CATEGORY",
            text_auto=True,
            title="Profit by Category"
        )

        fig.update_layout(
            xaxis_title="Category",
            yaxis_title="Profit (₹)",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # -------------------------
    # Payment Method Analysis
    # -------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("💳 Payment Method Analysis")

        payment_data = (
            df.groupby("PAYMENT METHOD")
            .size()
            .reset_index(name="COUNT")
        )

        if not payment_data.empty:

            fig_payment = px.pie(
                payment_data,
                names="PAYMENT METHOD",
                values="COUNT",
                hole=0.5,
                title="Payment Method Distribution"
            )

            fig_payment.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            st.plotly_chart(
                fig_payment,
                use_container_width=True,
                key="payment_chart"
            )

        else:
            st.info("No payment data available.")

    # -------------------------
    # Revenue vs Profit
    # -------------------------

    with col2:

        st.subheader("📊 Revenue vs Profit")

        comparison = pd.DataFrame({
            "Metric": ["Revenue", "Profit"],
            "Amount": [
                df["REVENUE"].sum(),
                df["GROSS PROFIT"].sum()
            ]
        })

        fig_compare = px.bar(
            comparison,
            x="Metric",
            y="Amount",
            color="Metric",
            text_auto=True,
            title="Revenue vs Profit"
        )

        fig_compare.update_layout(
            xaxis_title="",
            yaxis_title="Amount (₹)",
            showlegend=False
        )

        st.plotly_chart(
            fig_compare,
            use_container_width=True,
            key="revenue_profit_chart"
        )

    st.divider()

    # -------------------------
    # Business Insights
    # -------------------------

    st.subheader("🤖 AI Business Insights")

    category_revenue_all = (
        df.groupby("CATEGORY")["REVENUE"].sum()
    )

    category_profit_all = (
        df.groupby("CATEGORY")["GROSS PROFIT"].sum()
    )

    category_quantity = (
        df.groupby("CATEGORY")["QUANTITY SOLD"].sum()
    )

    if category_revenue_all.empty:
        st.info("Not enough category data to generate insights.")
        return

    top_category = category_revenue_all.idxmax()

    highest_profit = category_profit_all.idxmax()

    lowest_sales = category_quantity.idxmin()

    payment_modes = df["PAYMENT METHOD"].dropna()

    if not payment_modes.empty:
        top_payment = payment_modes.mode().iloc[0]
    else:
        top_payment = "Not Available"

    avg_profit = df["GROSS PROFIT"].mean()

    st.success(
        f"""
        📊 **Top Revenue Category:** {top_category}

        💰 **Highest Profit Category:** {highest_profit}

        💳 **Most Used Payment Method:** {top_payment}

        📉 **Lowest Selling Category:** {lowest_sales}

        📈 **Average Profit per Sale:** ₹{avg_profit:.2f}
        """
    )


if __name__ == "__main__":
    ana()
