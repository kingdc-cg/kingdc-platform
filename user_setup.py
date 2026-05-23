import streamlit as st 
from database import get_connection

def user_setup():

    st.header("User Registration")

    username = st.text_input("Username")
    email = st.text_input("Email")
    business = st.text_input("Business")
    
    if st.button("save User info"):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('''INSERT INTO users (username, email, business)
                       VALUES (?,?,?)
                       ''', (username, email, business))
        
        conn.commit()
        conn.close()

        st.success("User saved to dashboard!")
        st.session_state.is_logged_in = True
        
        # Automatically move to the next page
        st.session_state.current_page = "Questionaire"
        st.rerun()