"""Project introduction page."""
import streamlit as st


def show(df, is_sample):
    st.title("🏠 Home")
    st.subheader("Problem")
    st.write(
        "Laptop buyers often find it hard to judge a fair price. This project aims "
        "to estimate a laptop's price from its specifications."
    )
    st.write("**Machine learning task:** Regression (the target is a price).")

    first, second, third = st.columns(3)
    first.metric("Laptops", len(df))
    second.metric("Brands", df["Company"].nunique())
    third.metric("Average price", f"€{df['Price_euros'].mean():,.0f}")

    st.info("This is the first version. Predictions are simulated; no model is trained yet.")
