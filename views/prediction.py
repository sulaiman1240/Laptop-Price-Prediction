"""Input form and simulated prediction."""
import streamlit as st

import predictor


def show(df, is_sample):
    st.title("💰 Price Prediction")
    st.warning("Simulated output: this price comes from fixed rules, not a trained model.")

    with st.form("prediction_form"):
        brand = st.selectbox("Brand", sorted(df["Company"].unique()))
        laptop_type = st.selectbox("Laptop type", sorted(df["TypeName"].unique()))
        ram_gb = st.selectbox("RAM (GB)", [2, 4, 8, 12, 16, 32, 64], index=2)
        storage_gb = st.selectbox("Storage (GB)", [32, 64, 128, 256, 512, 1000, 2000], index=3)
        submitted = st.form_submit_button("Predict Price")

    if submitted:
        price = predictor.predict_price(laptop_type, ram_gb, storage_gb)
        st.success(f"Estimated price: €{price:,.2f}")
        st.table({
            "Feature": ["Brand", "Type", "RAM", "Storage"],
            "Value": [brand, laptop_type, f"{ram_gb} GB", f"{storage_gb} GB"],
        })
        st.caption("Brand is collected for the future model but does not change this simulated price.")
