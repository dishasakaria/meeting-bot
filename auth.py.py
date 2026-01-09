import streamlit as st

def login():
    if "user" not in st.session_state:
        st.session_state.user = None

    if st.session_state.user is None:
        st.subheader("🔐 Login")
        username = st.text_input("Enter your name")

        if st.button("Login") and username.strip():
            st.session_state.user = username
            st.rerun()
        return False
    return True
