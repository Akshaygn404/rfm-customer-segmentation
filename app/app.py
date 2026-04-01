# app/app.py

import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    layout="wide"
)


@st.cache_data
def load_data():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(BASE_DIR, "data/processed", "rfm_segmented.csv")
    return pd.read_csv(file_path)

df = load_data()

st.title("SQL-First RFM Customer Segmentation Dashboard")

st.markdown("""
Analyze customer behavior using **RFM segmentation + K-Means clustering**  
Interactively explore high-value, at-risk, and lost customers.
""")

st.sidebar.header("Filters")

selected_segments = st.sidebar.multiselect(
    "Select Customer Segments",
    options=df['segment'].unique(),
    default=df['segment'].unique()
)


min_monetary = st.sidebar.slider(
    "Minimum Monetary Value",
    0,
    int(df['monetary'].max()),
    0
)


max_recency = st.sidebar.slider(
    "Maximum Recency (days)",
    0,
    int(df['recency'].max()),
    int(df['recency'].max())
)


filtered_df = df[
    (df['segment'].isin(selected_segments)) &
    (df['monetary'] >= min_monetary) &
    (df['recency'] <= max_recency)
]


st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Customers", filtered_df.shape[0])
col2.metric("Revenue", f"{filtered_df['monetary'].sum():,.2f}")
col3.metric("Avg Spend", f"{filtered_df['monetary'].mean():,.2f}")

st.markdown("---")


st.subheader("Customer Segment Distribution")

segment_counts = filtered_df['segment'].value_counts().reset_index()
segment_counts.columns = ['segment', 'count']

fig1 = px.pie(
    segment_counts,
    names='segment',
    values='count',
    title="Segment Distribution"
)

st.plotly_chart(fig1, use_container_width=True)


st.subheader("Revenue Contribution by Segment")

revenue = filtered_df.groupby('segment')['monetary'].sum().reset_index()

fig2 = px.bar(
    revenue,
    x='segment',
    y='monetary',
    color='segment',
    title="Revenue by Segment",
    text_auto=True
)

st.plotly_chart(fig2, use_container_width=True)


st.subheader("Customer Behavior Analysis")

fig3 = px.scatter(
    filtered_df,
    x='recency',
    y='monetary',
    color='segment',
    size='frequency',
    hover_data=['customer_unique_id'],
    title="Recency vs Monetary (Bubble = Frequency)"
)

st.plotly_chart(fig3, use_container_width=True)


st.subheader("Top 10 High-Value Customers")

top_customers = filtered_df.sort_values(by='monetary', ascending=False).head(10)

st.dataframe(top_customers, use_container_width=True)


st.subheader("Explore Filtered Data")

st.dataframe(filtered_df, use_container_width=True)

st.markdown("---")
st.subheader("Business Recommendations")

recommendations = {
    "Champions": "Reward with loyalty programs, early access, and exclusive perks.",
    "Loyal Customers": "Upsell premium products and subscriptions.",
    "Potential": "Target with personalized offers to increase engagement.",
    "At Risk": "Send win-back campaigns and discounts.",
    "Lost": "Re-engage with strong offers or feedback campaigns."
}

for segment, rec in recommendations.items():
    st.write(f"**{segment} →** {rec}")


st.markdown("---")
st.markdown("Built with using MySQL, Machine Learning, and Streamlit")