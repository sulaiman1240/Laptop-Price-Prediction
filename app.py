"""Main entry point. Run with: streamlit run app.py"""
import streamlit as st

import data_utils
import database
from views import auth_page, explorer, home, prediction

st.set_page_config(page_title="Laptop Price Prediction", page_icon="💻", layout="wide")
database.create_users_table()

if "username" not in st.session_state:
    st.session_state.username = None

# The dashboard is only reachable after a successful login.
if not st.session_state.username:
    auth_page.show()
    st.stop()

PAGES = {"Home": home, "Data Explorer": explorer, "Price Prediction": prediction}

st.sidebar.write(f"Logged in as: {st.session_state.username}")
choice = st.sidebar.radio("Navigation", list(PAGES))
if st.sidebar.button("Logout"):
    st.session_state.username = None
    st.rerun()

try:
    df, is_sample = data_utils.load_data()
except (OSError, ValueError) as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

if is_sample:
    st.sidebar.warning("Using made-up sample data.")

PAGES[choice].show(df, is_sample)
