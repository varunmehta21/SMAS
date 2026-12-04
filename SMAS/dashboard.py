import os
import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import plotly.express as px

import tales
import treport
import uanlytics
import inventery
import setting


# -------------------------
# Read Excel File
# -------------------------

sales = pd.read_excel(os.path.join(os.path.dirname(__file__), "sales.xlsx"))

# Remove extra spaces from column names
sales.columns = sales.columns.str.strip()

# Convert DATE column to datetime
sales["DATE"] = pd.to_datetime(sales["DATE"])


# -------------------------
# Dashboard
# -------------------------

def app():

    with st.sidebar:

        st.title("📱 Mobile Shop")

        opt = option_menu(
            "Dashboard",
            [
                "Overview",
                "Inventory",
                "Sales",
                "Report",
                "Analytics",
                "Setting",
                "Logout"
            ],

            icons=[
                "house",
                "boxes",
                "cart",
                "file-earmark-text",
                "bar-chart",
                "gear",
                "box-arrow-right"
            ],

            default_index=0
        )

    # ==========================
    # OVERVIEW
    # ==========================

    if opt == "Overview":

        st.title("📊 Business Insights Dashboard")
        st.subheader("Manage your Mobile Shop Efficiently")

        selected_date = st.date_input(
            "Select Date",
            sales["DATE"].max()
        )

        filtered_sales = sales[
            sales["DATE"].dt.date == selected_date
        ]

        today_revenue = filtered_sales["REVENUE"].sum()
        today_profit = filtered_sales["GROSS PROFIT"].sum()
        total_sales = len(filtered_sales)

        # KPI Cards

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("💰 Revenue", f"₹{today_revenue}")

        with col2:
            st.metric("📈 Profit", f"₹{today_profit}")

        with col3:
            st.metric("🛒 Sales", total_sales)

        st.divider()

        # Sales Records

        st.subheader("Sales Records")

        st.dataframe(
            filtered_sales,
            use_container_width=True
        )

        # Revenue Trend

        st.subheader("📈 Revenue Trend")

        daily_revenue = (
            sales.groupby("DATE")["REVENUE"]
            .sum()
            .reset_index()
        )

        fig = px.line(
            daily_revenue,
            x="DATE",
            y="REVENUE",
            markers=True,
            title="Daily Revenue Trend"
        )

        st.plotly_chart(fig, use_container_width=True)

        # Top Selling Products

        st.subheader("🏆 Top Selling Products")

        top_products = (
            sales.groupby("CATEGORY")["QUANTITY SOLD"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
            .reset_index()
        )

        fig = px.bar(
            top_products,
            x="QUANTITY SOLD",
            y="CATEGORY",
            orientation="h",
            title="Top 5 Selling Products"
        )

        fig.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(fig, use_container_width=True)

        # Revenue by Category

        st.subheader("💰 Revenue by Category")

        category_revenue = (
            sales.groupby("CATEGORY")["REVENUE"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            category_revenue,
            x="CATEGORY",
            y="REVENUE",
            title="Revenue by Category",
            color="CATEGORY"
        )

        st.plotly_chart(fig, use_container_width=True)

    # ==========================
    # INVENTORY
    # ==========================

    elif opt == "Inventory":

        inventery.l()

    # ==========================
    # SALES
    # ==========================

    elif opt == "Sales":

        tales.ap()

    # ==========================
    # REPORT
    # ==========================

    elif opt == "Report":

        treport.re()

    # ==========================
    # ANALYTICS
    # ==========================

    elif opt == "Analytics":

        uanlytics.ana()

    # ==========================
    # SETTINGS
    # ==========================

    # ==========================
# SETTINGS
# ==========================

    elif opt == "Setting":

      st.title("Settings Section Opened")

      st.write("Loading setting.py...")

      setting.setting()

    # ==========================
    # LOGOUT
    # ==========================

    elif opt == "Logout":

        st.session_state.logged_in = False
        st.rerun()
