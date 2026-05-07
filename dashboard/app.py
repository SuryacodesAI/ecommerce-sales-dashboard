import streamlit as st
import pandas as pd
import plotly.express as px

st.title("E-Commerce Dashboard")

df = pd.read_csv(
    "data/processed/cleaned_data.csv"
)

total_revenue = round(
    df['Revenue'].sum(),
    2
)

total_orders = df['InvoiceNo'].nunique()

total_customers = df['CustomerID'].nunique()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Revenue",
    f"${total_revenue}"
)

col2.metric(
    "Orders",
    total_orders
)

col3.metric(
    "Customers",
    total_customers
)

country_sales = (
    df.groupby('Country')['Revenue']
    .sum()
    .reset_index()
)

fig = px.bar(
    country_sales.head(10),
    x='Country',
    y='Revenue',
    title='Country Revenue'
)

st.plotly_chart(fig)