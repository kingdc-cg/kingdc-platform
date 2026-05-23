import streamlit as st
from database import init_db

from welcome import show_welcome
from user_setup import user_setup
from questionaire import questionaire
from auth_dashboard import auth_dashboard
from reciept_system import reciept_system
from admin_panel import admin_panel


init_db()

st.set_page_config(
    page_title = "KINGDC PLATFORM",
    layout = "wide"
)

# Initialize session state for navigation
if "current_page" not in st.session_state:
    st.session_state.current_page = "Welcome"

if "is_logged_in" not in st.session_state:
    st.session_state.is_logged_in = False

pages = ["Welcome", "User Setup", "Questionaire", "Authentication", "Reciept System", "Admin Panel"]

st.sidebar.title("KINGDC PLATFORM")

# The radio button now tracks and updates the session state
page = st.sidebar.radio(
    "Navigation",
    pages,
    index=pages.index(st.session_state.current_page)
)
st.session_state.current_page = page

if page == "Welcome":
    show_welcome()

elif page == "User Setup":
    user_setup()  

elif page == "Questionaire":
    if st.session_state.is_logged_in:
        questionaire()
    else:
        st.warning("Access Denied. Please login to access the Questionnaire.")
        st.info("Navigate to 'Authentication' to login or 'User Setup' to register.")

elif page == "Authentication":
    auth_dashboard()

elif page == "Reciept System":
    reciept_system() 

elif page == "Admin Panel":
    admin_panel()  
