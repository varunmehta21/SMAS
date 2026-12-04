
import os
import streamlit as st
import pandas as pd


# -------------------------
# File Paths
# -------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SALES_FILE = os.path.join(BASE_DIR, "sales.xlsx")
REPORT_FILE = os.path.join(BASE_DIR, "Daily_Report.xlsx")


def re():

    print("Running:", __file__)
    print("Current Folder:", os.getcwd())

    # -------------------------
    # Read Excel
    # -------------------------

    sales = pd.read_excel(SALES_FILE)

    sales.columns = sales.columns.str.strip()

    sales["DATE"] = pd.to_datetime(
        sales["DATE"], errors="coerce"
    )

    # Remove rows with invalid dates
    sales = sales.dropna(subset=["DATE"])

    # -------------------------
    # REPORT PAGE
    # -------------------------

    st.title("📄 Sales Reports")

    if sales.empty:
        st.warning("No sales records available.")
        return

    # Select Date
    selected_date = st.date_input(
        "Select Report Date",
        sales["DATE"].max().date()
    )

    # Filter Data
    report = sales[
        sales["DATE"].dt.date == selected_date
    ]

    st.divider()

    # -------------------------
    # SUMMARY CARDS
    # -------------------------

    revenue = report["REVENUE"].sum()
    profit = report["GROSS PROFIT"].sum()
    total_sales = len(report)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("💰 Revenue", f"₹{revenue:,.0f}")

    with col2:
        st.metric("📈 Profit", f"₹{profit:,.0f}")

    with col3:
        st.metric("🛒 Sales", total_sales)

    st.divider()

    # -------------------------
    # SALES TABLE
    # -------------------------

    st.subheader("📋 Sales Records")

    if not report.empty:
        st.dataframe(
            report,
            use_container_width=True
        )
    else:
        st.info("No sales found for the selected date.")

    # -------------------------
    # EXPORT BUTTON
    # -------------------------

    if st.button("📥 Export Report to Excel"):

        report.to_excel(
            REPORT_FILE,
            index=False
        )

        st.success("✅ Report Exported Successfully!")
