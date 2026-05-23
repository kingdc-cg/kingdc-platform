import streamlit as st
from database import get_connection

def admin_panel():
    st.title("ADMIN CONTROL PANEL")

    password = st.text_input("Enter Admin Password",type="password")

    if password != "kingdc123":
        st.warning("Access denied")
        st.stop()

    st.success("Access Granted")

    conn = get_connection()
    cursor = conn.cursor()

    st.subheader("Registerd Users")
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    for u in users:
        st.write(u)

    st.subheader("Questionnaires")
    cursor.execute("SELECT * FROM questionnaire")
    data = cursor.fetchall()

    for q in data:
        st.write(q)
    
    conn.close()