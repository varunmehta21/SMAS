import streamlit as st
import pandas as pd
import os

def re():

    print("Running:", __file__)
    print("Current Folder:", os.getcwd())

    # -------------------------
    # Read Excel
    # -------------------------
    sales = pd.read_excel("sales.xlsx")

    sales.columns = sales.columns.str.strip()
    sales["DATE"] = pd.to_datetime(sales["DATE"])

    # -------------------------
    # REPORT PAGE
    # -------------------------

    st.title("📄 Sales Reports")

    # Select Date
    selected_date = st.date_input(
        "Select Report Date",
        sales["DATE"].max()
    )

    # Filter Data
    report = sales[sales["DATE"].dt.date == selected_date]

    st.divider()

    # Summary Cards
    revenue = report["REVENUE"].sum()
    profit = report["GROSS PROFIT"].sum()
    total_sales = len(report)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("💰 Revenue", f"₹{revenue}")

    with col2:
        st.metric("📈 Profit", f"₹{profit}")

    with col3:
        st.metric("🛒 Sales", total_sales)

    st.divider()

    # Sales Table
    st.subheader("📋 Sales Records")

    st.dataframe(report, use_container_width=True)

    # Export Button
    if st.button("📥 Export Report to Excel"):

        report.to_excel(
            "Daily_Report.xlsx",
            index=False
        )

        st.success("✅ Report Exported Successfully!")