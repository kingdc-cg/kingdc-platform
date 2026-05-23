import streamlit as st

def show_welcome():

    st.title("Welcome to KINGDC PLATFORM")
    
    st.write('''
this platform helps businesses:
- Generate reciepts
- Verify reciepts
- Manage customer transactions
- Get enganged with sellers
''')

    name = st.text_input("Enter Your Name")
    if name:
        st.success(f"Welcome {name}")