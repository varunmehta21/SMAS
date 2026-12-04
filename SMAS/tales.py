
import os
import streamlit as st
import pandas as pd


# Get the folder where this Python file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Excel file paths
SALES_FILE = os.path.join(BASE_DIR, "sales.xlsx")
INVENTORY_FILE = os.path.join(BASE_DIR, "inventory.xlsx")


def ap():

    # Read sales data
    sales = pd.read_excel(SALES_FILE)

    # Clean column names
    sales.columns = sales.columns.str.strip().str.replace(
        r"\s+", " ", regex=True
    )

    st.subheader("🛒 Add New Sale")

    date = st.date_input("Date")

    product = st.text_input("Product Name")

    category = st.selectbox(
        "Category",
        [
            "Display",
            "Battery",
            "Back Glass",
            "Normal",
            "Speaker",
            "Charging Port"
        ]
    )

    quantity = st.number_input(
        "Quantity Sold",
        min_value=1
    )

    sale_price = st.number_input(
        "Unit Sale Price",
        min_value=0
    )

    cost_price = st.number_input(
        "Unit Cost Price",
        min_value=0
    )

    payment = st.selectbox(
        "Payment Method",
        ["Cash", "GPay", "Pending"]
    )

    if st.button("Save Sale"):

        if not product.strip():

            st.warning("Please enter Product Name.")

        else:

            # Calculate revenue and profit
            revenue = quantity * sale_price
            profit = (sale_price - cost_price) * quantity

            # Create new sale record
            new_sale = pd.DataFrame({
                "DATE": [date],
                "PRODUCT NAME": [product],
                "CATEGORY": [category],
                "QUANTITY SOLD": [quantity],
                "UNIT SALE PRICE": [sale_price],
                "UNIT COST PRICE": [cost_price],
                "REVENUE": [revenue],
                "GROSS PROFIT": [profit],
                "PAYMENT METHOD": [payment]
            })

            # Add new sale to existing records
            sales = pd.concat(
                [sales, new_sale],
                ignore_index=True
            )

            # Save updated sales file
            sales.to_excel(
                SALES_FILE,
                index=False
            )

            st.success("Sale Saved Successfully!")

            # Update inventory
            inventory = pd.read_excel(INVENTORY_FILE)

            if product in inventory["Main Model"].values:

                inventory.loc[
                    inventory["Main Model"] == product,
                    "Stock"
                ] -= quantity

                inventory.to_excel(
                    INVENTORY_FILE,
                    index=False
                )

                st.success("Inventory Updated Successfully!")

            else:

                st.warning(
                    "Sale saved, but product was not found in inventory."
                )


if __name__ == "__main__":
    ap()
