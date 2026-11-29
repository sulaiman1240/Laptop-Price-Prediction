"""Dataset table, filters and charts."""
import plotly.express as px
import streamlit as st


def show(df, is_sample):
    st.title("📊 Data Explorer")

    brands = sorted(df["Company"].unique())
    selected = st.multiselect("Filter by brand", brands, default=brands)
    filtered = df[df["Company"].isin(selected)]

    if filtered.empty:
        st.warning("Select at least one brand.")
        return

    st.dataframe(filtered, hide_index=True)

    average = filtered.groupby("Company", as_index=False)["Price_euros"].mean()
    st.plotly_chart(px.bar(average, x="Company", y="Price_euros",
                           title="Average price by brand (EUR)"))
    st.plotly_chart(px.scatter(filtered, x="RAM_GB", y="Price_euros", color="Company",
                               title="RAM and price"))
    st.plotly_chart(px.histogram(filtered, x="Price_euros",
                                 title="Price distribution"))
