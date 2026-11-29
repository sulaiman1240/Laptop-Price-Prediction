"""Login and signup screen."""
import streamlit as st

import auth


def show():
    st.title("💻 Laptop Price Prediction")
    st.write("Please log in or create an account to open the dashboard.")
    login_tab, signup_tab = st.tabs(["Login", "Sign Up"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            if st.form_submit_button("Login"):
                if not username.strip() or not password:
                    st.error("Please enter your username and password.")
                elif auth.login(username, password):
                    st.session_state.username = username.strip()
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

    with signup_tab:
        with st.form("signup_form"):
            new_username = st.text_input("Username")
            email = st.text_input("Email")
            new_password = st.text_input("Password", type="password")
            confirm = st.text_input("Confirm Password", type="password")
            if st.form_submit_button("Create Account"):
                success, message = auth.signup(new_username, email, new_password, confirm)
                if success:
                    st.success(message)
                else:
                    st.error(message)
