import streamlit as st
from database import verify_user

def auth_dashboard():
    st.header("User Authentication")

    if st.session_state.get("is_logged_in", False):
        st.success("You are currently logged in.")
        if st.button("Logout"):
            st.session_state.is_logged_in = False
            st.rerun()
        
        st.subheader("Account Dashboard")
    else:
        login_user = st.text_input("Username")
        login_email = st.text_input("Email")
        if st.button("Login"):
            if verify_user(login_user, login_email):
                st.session_state.is_logged_in = True
                st.success("Login Successful!")
                st.rerun()
            else:
                st.error("Invalid Username or Email. Please register first.")
        return

    role = st.radio(
        "Login As ",
        ["Producer", "Wholesaler", "Retailer", "Consumer"]
    )

    if role == "Producer":
        st.success("Producer Dashboard Access")

    elif role == "Wholesaler":
        st.success("Wholesaler Dashboard Access")

    elif role == "Retailer":
        st.success("Retailer Dashboard Access")

    elif role == "Consumer":
        st.info("Consumer Dashboard Access")