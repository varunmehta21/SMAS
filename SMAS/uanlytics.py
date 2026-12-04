import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit as st

def ana():

 st.title("📊 Smart Business Analytics")
 st.markdown(
    "<h5 style='color:gray;'>Transform Sales Data into Business Insights</h5>",
    unsafe_allow_html=True
 )
 st.divider()

 # Read Excel File
 df = pd.read_excel("sales.xlsx", engine="openpyxl")

 # Remove extra spaces from column names
 df.columns = df.columns.str.strip()

 # Convert DATE column to datetime
 df["DATE"] = pd.to_datetime(df["DATE"])

 # Weekly Revenue
 # # ==========================================
 # Weekly Revenue Trend & Weekly Profit Trend
 # ==========================================

 col1, col2 = st.columns(2)

 # ------------------------------------------
 # Weekly Revenue Trend
 # ------------------------------------------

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

 # ------------------------------------------
 # Weekly Profit Trend
 # ------------------------------------------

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
 # -----------------------------
 # Revenue by Category
 # -----------------------------
 col1, col2 = st.columns(2)



 with col1:

    st.subheader("💰 Revenue by Category")

    # 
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

    st.plotly_chart(fig, use_container_width=True)


 # ===========================
 # Profit by Category
 # ===========================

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

    st.plotly_chart(fig, use_container_width=True)

    # ==========================================
 # Payment Method Analysis & Revenue vs Profit
 # ==========================================

 col1, col2 = st.columns(2)

 # ------------------------------------------
 # Payment Method Analysis
 # ------------------------------------------

 with col1:

    st.subheader("🤖 AI Business Insights")

    payment_data = (
        df.groupby("PAYMENT METHOD")
          .size()
          .reset_index(name="COUNT")
    )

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

 # ------------------------------------------
 # Revenue vs Profit
 # ------------------------------------------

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
    st.subheader("🤖 AI Business Insights",)

 top_category = (
    df.groupby("CATEGORY")["REVENUE"]
      .sum()
      .idxmax()
 )

 top_payment = (
    df["PAYMENT METHOD"]
      .mode()[0]
 )

 highest_profit = (
    df.groupby("CATEGORY")["GROSS PROFIT"]
      .sum()
      .idxmax()
 )

 lowest_sales = (
    df.groupby("CATEGORY")["QUANTITY SOLD"]
      .sum()
      .idxmin()
 )

 avg_profit = df["GROSS PROFIT"].mean()

 st.success(f"""
 📊 Top Revenue Category : {top_category}

 💰 Highest Profit Category : {highest_profit}

 💳 Most Used Payment Method : {top_payment}

 📉 Lowest Selling Category : {lowest_sales}

 📈 Average Profit per Sale : ₹{avg_profit:.2f}
 """)