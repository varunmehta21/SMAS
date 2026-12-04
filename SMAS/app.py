
import streamlit as st

# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="SMAS Dashboard",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# SESSION STATE
# =========================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# =========================
# LOGIN PAGE
# =========================

def app():

    st.title("Smart Mobile Shop Analysis Dashboard 📱")
    st.subheader("Manage Sales and Business Insights in one place")

    choice = st.selectbox(
        "Login / Sign Up",
        ["login", "sign up"]
    )

    # =========================
    # LOGIN
    # =========================

    if choice == "login":

        email = st.text_input("Email Address 📧")

        password = st.text_input(
            "Password 🔒",
            type="password"
        )

        login = st.button("Login")

        if login:

            if (
                email == "varunmehtakpt21@gmail.com"
                and password == "varun212006"
            ):
                st.success("Login Successful")

                st.session_state.logged_in = True

                st.rerun()

            else:
                st.error("Wrong Email or Password")

    # =========================
    # SIGN UP
    # =========================

    else:

        email = st.text_input("Email Address 📧")

        password = st.text_input(
            "Password 🔒",
            type="password"
        )

        username = st.text_input("Username 👤")

        st.button("Create My Account")


# =========================
# OPEN LOGIN OR DASHBOARD
# =========================

if st.session_state.logged_in:

    import dashboard

    dashboard.app()

else:

    app()


# =========================
# FOOTER
# =========================

st.markdown(
    """
    <style>
    .footer {
        width: 100%;
        text-align: center;
        padding: 10px;
        color: gray;
        font-size: 14px;
    }
    </style>

    <div class="footer">
        © 2026 Smart Mobile Shop Analytics
    </div>
    """,
    unsafe_allow_html=True
)

