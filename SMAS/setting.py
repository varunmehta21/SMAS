
import streamlit as st

def setting():

    st.title("⚙️ Settings")
    st.subheader("Manage Your Account and Business Settings")

    # =========================
    # BUSINESS INFORMATION
    # =========================

    st.header("🏪 Business Information")

    business_name = st.text_input(
        "Business Name",
        value="Smart Mobile Shop"
    )

    owner_name = st.text_input(
        "Owner Name",
        value="Varun"
    )

    contact = st.text_input(
        "Contact Number"
    )

    # =========================
    # USER PROFILE
    # =========================

    st.header("👤 User Profile")

    username = st.text_input(
        "Username",
        value="Admin"
    )

    email = st.text_input(
        "Email",
        value="varunmehtakpt21@gmail.com"
    )

    # =========================
    # DASHBOARD PREFERENCES
    # =========================

    st.header("🎨 Dashboard Preferences")

    theme = st.selectbox(
        "Select Theme",
        ["Light", "Dark"]
    )

    currency = st.selectbox(
        "Currency",
        ["INR (₹)", "USD ($)"]
    )

    # =========================
    # SAVE SETTINGS
    # =========================

    if st.button("💾 Save Settings"):

        st.session_state.business_name = business_name
        st.session_state.owner_name = owner_name
        st.session_state.contact = contact
        st.session_state.username = username
        st.session_state.email = email
        st.session_state.theme = theme
        st.session_state.currency = currency

        st.success("Settings Saved Successfully!")

    st.divider()

    # =========================
    # LOGOUT
    # =========================

    if st.button("🚪 Logout"):

        st.session_state.logged_in = False
        st.rerun()
