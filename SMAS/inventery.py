import pandas as pd
import streamlit as st
def l():

 inventory=pd.read_excel("inventory1.xlsx")
 inventory["Main Model"] = inventory["Main Model"].astype(str)
 inventory["Compatible Models"] = inventory["Compatible Models"].astype(str)
 st.set_page_config(
    page_title="Inventory Management",
    page_icon="📦",
    layout="wide"
 )
 
 st.title("Inventory Management📦 ")
 tab1, tab2,tab3,tab4,tab5,tab6,tab7=st.tabs(["OVERVIEW📦","TOTAL GUARDS📱","TOTAL ACCEESSORIES🔌","LOW STOCK⚠️","UPCOMING STOCK📱", "INVENTORY VALUE💰","STOCK STATUS📈"])
 
 with tab1: 
    st.header("📊 Inventory Dashboard")

    # Convert numeric columns
    inventory["Stock"] = pd.to_numeric(inventory["Stock"], errors="coerce").fillna(0)
    inventory["Cost Price"] = pd.to_numeric(inventory["Cost Price"], errors="coerce").fillna(0)
    inventory["Selling Price"] = pd.to_numeric(inventory["Selling Price"], errors="coerce").fillna(0)

    # ==========================
    # KPI CARDS
    # ==========================

    total_products = len(inventory)
    guard_categories = [
    "Super X",
    "Milake Privacy",
    "8K Borderless",
    "Camera Lens"
 ]

    total_guards = inventory[
    inventory["Category"].isin(guard_categories)
    ].shape[0]
    total_accessories = 0
    low_stock = inventory[inventory["Stock"] <= 5].shape[0]

    total_units = inventory["Stock"].sum()

    inventory_value = (inventory["Stock"] * inventory["Cost Price"]).sum()
    selling_value = (inventory["Stock"] * inventory["Selling Price"]).sum()
    expected_profit = selling_value - inventory_value

    c1, c2, c3 = st.columns(3)

    c1.metric("📦 Total Products", total_products)
    c2.metric("🛡️ Total Guards", total_guards)
    c3.metric("🔌 Accessories", total_accessories)

    c4, c5, c6 = st.columns(3)

    c4.metric("⚠️ Low Stock", low_stock)
    c5.metric("📈 Total Units", int(total_units))
    c6.metric("💰 Inventory Value", f"₹{inventory_value:,.0f}")

    st.divider()

    # ==========================
    # CHARTS
    # ==========================

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📦 Stock by Category")
        stock = inventory.groupby("Category")["Stock"].sum()
        st.bar_chart(stock)

    with col2:
        st.subheader("📊 Product Distribution")
        products = inventory["Category"].value_counts()
        st.bar_chart(products)

    st.divider()

    # ==========================
    # LOW STOCK ALERT
    # ==========================

    st.subheader("⚠️ Low Stock Products")

    low = inventory[inventory["Stock"] <= 5]

    if len(low) > 0:
        st.dataframe(
            low[["Main Model", "Stock"]],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.success("✅ No Low Stock Products")

    st.divider()

    # ==========================
    # INVENTORY PREVIEW
    # ==========================

    st.subheader("📋 Inventory Preview")

    st.dataframe(
        inventory[
            ["Main Model", "Category", "Stock", "Compatible Models"]
        ].head(10),
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # ==========================
    # BUSINESS INSIGHTS
    # ==========================

    st.subheader("💡 Business Insights")

    highest = inventory.loc[inventory["Stock"].idxmax()]
    lowest = inventory.loc[inventory["Stock"].idxmin()]

    b1, b2 = st.columns(2)

    with b1:
        st.success(
            f"""
 **Highest Stock Product**

 📱 {highest['Main Model']}

 Stock : {int(highest['Stock'])}
 """
        )

    with b2:
        st.warning(
            f"""
 **Lowest Stock Product**

 📱 {lowest['Main Model']}

 Stock : {int(lowest['Stock'])}
 """
        )

    st.info(f"💰 Selling Value : ₹{selling_value:,.0f}")
    st.info(f"💵 Expected Profit : ₹{expected_profit:,.0f}")
 with tab2:
    

    st.header("🛡️ Total Guards")

    # Filter only guards
    guard_categories = [
    "Super X",
    "Milake Privacy",
    "8K Borderless",
    "Camera Lens"
 ]

    guards = inventory[
    inventory["Category"].isin(guard_categories)
    ].copy()

    # Convert numeric columns
    guards["Stock"] = pd.to_numeric(guards["Stock"], errors="coerce").fillna(0)
    guards["Cost Price"] = pd.to_numeric(guards["Cost Price"], errors="coerce").fillna(0)
    guards["Selling Price"] = pd.to_numeric(guards["Selling Price"], errors="coerce").fillna(0)

    # ==========================
    # KPI CARDS
    # ==========================

    total_models = len(guards)
    total_stock = guards["Stock"].sum()
    low_stock = len(guards[guards["Stock"] <= 5])
    total_value = (guards["Stock"] * guards["Cost Price"]).sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("📱 Guard Models", total_models)
    c2.metric("📦 Total Stock", int(total_stock))
    c3.metric("⚠️ Low Stock", low_stock)
    c4.metric("💰 Value", f"₹{total_value:,.0f}")

    st.divider()

    # ==========================
    # SEARCH
    # ==========================

    search = st.text_input(
    "🔍 Search Guard",
    key="guard_search"
 )

    if search:
        guards = guards[
            guards["Main Model"].str.contains(search, case=False, na=False) |
            guards["Compatible Models"].str.contains(search, case=False, na=False)
        ]

    # ==========================
    # SORT
    # ==========================

    sort = st.selectbox(
    "Sort By",
    ["A-Z", "Highest Stock", "Lowest Stock"],
    key="guard_sort"
 )
    guards["Main Model"] = guards["Main Model"].astype(str)
    if sort == "A-Z":
        guards = guards.sort_values("Main Model")

    elif sort == "Highest Stock":
        guards = guards.sort_values("Stock", ascending=False)

    elif sort == "Lowest Stock":
        guards = guards.sort_values("Stock")

    st.divider()

    # ==========================
    # TABLE
    # ==========================

    st.subheader("📋 Guard Inventory")

    st.dataframe(
        guards[
            [
                "Main Model",
                "Compatible Models",
                "Stock",
                "Cost Price",
                "Selling Price",
                "Supplier"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================
    # LOW STOCK
    # ==========================

    st.subheader("⚠️ Low Stock Guards")

    low = guards[guards["Stock"] <= 5]

    if len(low):

        st.dataframe(
            low[
                [
                    "Main Model",
                    "Stock"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.success("✅ No Low Stock Guards")

    st.divider()

    # ==========================
    # TOP STOCK
    # ==========================

    st.subheader("📈 Top Stock Guards")

    top = guards.sort_values("Stock", ascending=False).head(10)

    st.bar_chart(
        top.set_index("Main Model")["Stock"]
    )
 
    

    st.header("🔌 Total Accessories")

    # Filter Accessories
    accessories = inventory[
        inventory["Category"] == "Accessories"
    ].copy()

    # Convert numeric columns
    accessories["Stock"] = pd.to_numeric(
        accessories["Stock"], errors="coerce"
    ).fillna(0)

    accessories["Cost Price"] = pd.to_numeric(
        accessories["Cost Price"], errors="coerce"
    ).fillna(0)

    accessories["Selling Price"] = pd.to_numeric(
        accessories["Selling Price"], errors="coerce"
    ).fillna(0)

    # ==========================
    # KPI CARDS
    # ==========================

    total_products = len(accessories)
    total_stock = accessories["Stock"].sum()
    low_stock = len(accessories[accessories["Stock"] <= 3])
    inventory_value = (
        accessories["Stock"] * accessories["Cost Price"]
    ).sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🔌 Products", total_products)
    c2.metric("📦 Total Stock", int(total_stock))
    c3.metric("⚠️ Low Stock", low_stock)
    c4.metric("💰 Value", f"₹{inventory_value:,.0f}")

    st.divider()

    # ==========================
    # SEARCH
    # ==========================

    search = st.text_input(
        "🔍 Search Accessory",
        key="accessory_search"
    )

    if search:
        accessories = accessories[
            accessories["Main Model"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # ==========================
    # SORT
    # ==========================

    sort = st.selectbox(
        "Sort By",
        [
            "A-Z",
            "Highest Stock",
            "Lowest Stock"
        ],
        key="accessory_sort"
    )

    if sort == "A-Z":
        accessories = accessories.sort_values("Main Model")

    elif sort == "Highest Stock":
        accessories = accessories.sort_values(
            "Stock",
            ascending=False
        )

    elif sort == "Lowest Stock":
        accessories = accessories.sort_values("Stock")

    st.divider()

    # ==========================
    # TABLE
    # ==========================

    st.subheader("📋 Accessories Inventory")

    if len(accessories):

        st.dataframe(
            accessories[
                [
                    "Main Model",
                    "Category",
                    "Stock",
                    "Cost Price",
                    "Selling Price",
                    "Supplier"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No Accessories Available")

    st.divider()

    # ==========================
    # LOW STOCK
    # ==========================

    st.subheader("⚠️ Low Stock Accessories")

    low = accessories[accessories["Stock"] <= 3]

    if len(low):

        st.dataframe(
            low[
                [
                    "Main Model",
                    "Stock"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success("✅ No Low Stock Accessories")

    st.divider()

    # ==========================
    # STOCK CHART
    # ==========================

    if len(accessories):

        st.subheader("📊 Stock by Accessory")

        top = accessories.sort_values(
            "Stock",
            ascending=False
        ).head(10)

        st.bar_chart(
            top.set_index("Main Model")["Stock"]
        )
 with tab3:
    st.header("🔌 Total Accessories")

    # Filter Accessories
    accessories = inventory[
        inventory["Category"] == "Accessories"
    ].copy()

    # Convert numeric columns
    accessories["Stock"] = pd.to_numeric(
        accessories["Stock"], errors="coerce"
    ).fillna(0)

    accessories["Cost Price"] = pd.to_numeric(
        accessories["Cost Price"], errors="coerce"
    ).fillna(0)

    accessories["Selling Price"] = pd.to_numeric(
        accessories["Selling Price"], errors="coerce"
    ).fillna(0)

    # ==========================
    # KPI CARDS
    # ==========================

    total_products = len(accessories)
    total_stock = accessories["Stock"].sum()
    low_stock = len(accessories[accessories["Stock"] <= 3])
    inventory_value = (
        accessories["Stock"] * accessories["Cost Price"]
    ).sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("🔌 Products", total_products)
    c2.metric("📦 Total Stock", int(total_stock))
    c3.metric("⚠️ Low Stock", low_stock)
    c4.metric("💰 Value", f"₹{inventory_value:,.0f}")
 with tab4:
   

    st.header("⚠️ Low Stock Management")

    # Convert Stock to numeric
    inventory["Stock"] = pd.to_numeric(
        inventory["Stock"], errors="coerce"
    ).fillna(0)

    # Filter low stock items
    low_stock = inventory[inventory["Stock"] <= 5].copy()

    # KPI Cards
    c1, c2, c3 = st.columns(3)

    c1.metric("⚠️ Low Stock Items", len(low_stock))
    c2.metric("📦 Total Products", len(inventory))
    c3.metric("🔴 Out of Stock", len(inventory[inventory["Stock"] == 0]))

    st.divider()

    # Search
    search = st.text_input(
    "🔍 Search Product",
    key="low_stock_search"
 )

    if search:
        low_stock = low_stock[
            low_stock["Main Model"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

    # Status column
    def status(stock):
        if stock == 0:
            return "🔴 Out of Stock"
        elif stock <= 2:
            return "🟠 Urgent"
        else:
            return "🟡 Reorder Soon"

    low_stock["Status"] = low_stock["Stock"].apply(status)

    st.subheader("📋 Low Stock Products")

    st.dataframe(
        low_stock[
            [
                "Main Model",
                "Category",
                "Stock",
                "Supplier",
                "Status"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("📊 Low Stock Chart")

    st.bar_chart(
        low_stock.set_index("Main Model")["Stock"]
    )

    st.divider()

    st.warning(
        f"⚠️ {len(low_stock)} product(s) need to be reordered."
    )
    
 with tab5:
    

    st.header("📦 Upcoming Stock")

    try:
        upcoming = pd.read_excel("upcoming_stock.xlsx")
    except FileNotFoundError:
        upcoming = pd.DataFrame(columns=[
            "Product",
            "Category",
            "Ordered Qty",
            "Supplier",
            "Order Date",
            "Expected Date",
            "Status"
        ])

    # ==========================
    # KPI CARDS
    # ==========================

    total_orders = len(upcoming)
    total_qty = upcoming["Ordered Qty"].sum() if len(upcoming) else 0

    pending = len(
        upcoming[
            upcoming["Status"].isin(["Pending", "On The Way"])
        ]
    ) if len(upcoming) else 0

    c1, c2, c3 = st.columns(3)

    c1.metric("📦 Incoming Orders", total_orders)
    c2.metric("📱 Ordered Quantity", int(total_qty))
    c3.metric("🚚 Pending Deliveries", pending)

    st.divider()

    # ==========================
    # SEARCH
    # ==========================

    search = st.text_input(
    "🔍 Search Product",
    key="upcoming_search"
 )

    if search:
        upcoming = upcoming[
            upcoming["Product"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # ==========================
    # TABLE
    # ==========================

    st.subheader("📋 Upcoming Orders")

    st.dataframe(
        upcoming,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================
    # CHART
    # ==========================

    if len(upcoming):

        st.subheader("📊 Ordered Quantity")

        st.bar_chart(
            upcoming.set_index("Product")["Ordered Qty"]
        )

    else:

        st.info("No Upcoming Orders")

    st.divider()

    # ==========================
    # STATUS
    # ==========================

    st.subheader("🚚 Delivery Status")

    if len(upcoming):

        status = upcoming["Status"].value_counts()

        st.bar_chart(status)

    else:

        st.info("No Delivery Status Available")
 with tab6:
    

    st.header("💰 Inventory Value")

    # Convert numeric columns
    inventory["Stock"] = pd.to_numeric(
        inventory["Stock"], errors="coerce"
    ).fillna(0)

    inventory["Cost Price"] = pd.to_numeric(
        inventory["Cost Price"], errors="coerce"
    ).fillna(0)

    inventory["Selling Price"] = pd.to_numeric(
        inventory["Selling Price"], errors="coerce"
    ).fillna(0)

    # Calculate values
    inventory["Inventory Value"] = (
        inventory["Stock"] * inventory["Cost Price"]
    )

    inventory["Selling Value"] = (
        inventory["Stock"] * inventory["Selling Price"]
    )

    inventory["Expected Profit"] = (
        inventory["Selling Value"] - inventory["Inventory Value"]
    )

    # ==========================
    # KPI CARDS
    # ==========================

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "💰 Inventory Value",
        f"₹{inventory['Inventory Value'].sum():,.0f}"
    )

    c2.metric(
        "💵 Selling Value",
        f"₹{inventory['Selling Value'].sum():,.0f}"
    )

    c3.metric(
        "📈 Expected Profit",
        f"₹{inventory['Expected Profit'].sum():,.0f}"
    )

    st.divider()

    # ==========================
    # SEARCH
    # ==========================

    search = st.text_input(
        "🔍 Search Product",
        key="inventory_value_search"
    )

    if search:
        inventory_view = inventory[
            inventory["Main Model"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]
    else:
        inventory_view = inventory.copy()

    # ==========================
    # TABLE
    # ==========================

    st.subheader("📋 Inventory Value Details")

    st.dataframe(
        inventory_view[
            [
                "Main Model",
                "Category",
                "Stock",
                "Cost Price",
                "Selling Price",
                "Inventory Value",
                "Selling Value",
                "Expected Profit"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================
    # TOP 10 INVENTORY VALUE
    # ==========================

    st.subheader("📊 Highest Inventory Value")

    top = inventory.sort_values(
        "Inventory Value",
        ascending=False
    ).head(10)

    st.bar_chart(
        top.set_index("Main Model")["Inventory Value"]
    )

    st.divider()

    # ==========================
    # CATEGORY VALUE
    # ==========================

    st.subheader("📦 Inventory Value by Category")

    category_value = inventory.groupby("Category")[
        "Inventory Value"
    ].sum()

    st.bar_chart(category_value)

 with tab7:
    

    st.header("📈 Stock Status")

    # Convert Stock to numeric
    inventory["Stock"] = pd.to_numeric(
        inventory["Stock"], errors="coerce"
    ).fillna(0)

    # Create Status Column
    def stock_status(stock):
        if stock == 0:
            return "🔴 Out of Stock"
        elif stock <= 3:
            return "🟡 Low Stock"
        else:
            return "🟢 In Stock"

    inventory["Stock Status"] = inventory["Stock"].apply(stock_status)

    # ==========================
    # KPI CARDS
    # ==========================

    # KPI Counts
    in_stock = len(inventory[inventory["Stock"] > 3])

    low_stock = len(
     inventory[
        (inventory["Stock"] > 0) &
        (inventory["Stock"] <= 3)
      ]
  )

    out_stock = len(
    inventory[inventory["Stock"] == 0]
  )

    c1, c2, c3 = st.columns(3)

    c1.metric("🟢 In Stock", in_stock)
    c2.metric("🟡 Low Stock", low_stock)
    c3.metric("🔴 Out of Stock", out_stock)

    st.divider()

    # ==========================
    # SEARCH
    # ==========================

    search = st.text_input(
        "🔍 Search Product",
        key="stock_status_search"
    )

    stock_df = inventory.copy()

    if search:
        stock_df = stock_df[
            stock_df["Main Model"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # ==========================
    # FILTER
    # ==========================

    option = st.selectbox(
        "Filter Status",
        [
            "All",
            "🟢 In Stock",
            "🟡 Low Stock",
            "🔴 Out of Stock"
        ],
        key="status_filter"
    )

    if option != "All":
        stock_df = stock_df[
            stock_df["Stock Status"] == option
        ]

    st.divider()

    # ==========================
    # TABLE
    # ==========================

    st.subheader("📋 Stock Status")

    st.dataframe(
        stock_df[
            [
                "Main Model",
                "Category",
                "Stock",
                "Supplier",
                "Stock Status"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================
    # STATUS CHART
    # ==========================

    st.subheader("📊 Stock Status Distribution")

    chart = inventory["Stock Status"].value_counts()

    st.bar_chart(chart)

    st.divider()

    # ==========================
    # SUMMARY
    # ==========================

    st.success(f"🟢 {in_stock} product(s) are sufficiently stocked.")
    st.warning(f"🟡 {low_stock} product(s) need restocking soon.")
    st.error(f"🔴 {out_stock} product(s) are out of stock.")


if __name__ == "__main__":
    l()       

