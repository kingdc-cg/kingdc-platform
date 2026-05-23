import streamlit as st
from database import get_connection

def questionaire():
    st.header("Business Questionnaire")

    business_type = st.text_input("Business Type")
    purpose = st.text_input("Purpose")

    if st.button("Save Questionnaire"):
        if business_type and purpose:
            conn = get_connection()
            cursor = conn.cursor()

            # Matches the table name defined in database.py
            cursor.execute("""
                INSERT INTO questionnaire (business_type, purpose)
                VALUES (?, ?)
            """, (business_type, purpose))

            conn.commit()
            conn.close()
            st.success("Data saved successfully!")
        else:
            st.warning("Please fill in all fields.")
