# SQL-First RFM Customer Segmentation Dashboard

## Overview

This project builds an end-to-end customer segmentation system using RFM (Recency, Frequency, Monetary) analysis. The entire feature engineering pipeline is implemented in SQL, followed by clustering using K-Means and an interactive dashboard built with Streamlit.

The goal is to identify high-value customers, detect churn risk, and generate actionable business insights.

---

## Problem Statement

E-commerce businesses need to understand customer behavior to improve retention and maximize revenue. This project segments customers based on purchase patterns and provides insights for targeted marketing strategies.

---

## Tech Stack

- SQL (MySQL) – Data modeling and RFM computation  
- Python – Data processing and clustering  
- Scikit-learn – K-Means clustering  
- Streamlit – Interactive dashboard  
- Plotly – Data visualization  

---

## Dataset

- Brazilian E-Commerce Public Dataset (Olist)
- Contains 100k+ orders with customer, payment, and order information

---

## Project Workflow

1. Data loaded into MySQL database  
2. RFM metrics computed entirely using SQL (joins + aggregations)  
3. Data exported to Python for clustering  
4. K-Means applied on normalized RFM features  
5. Customers segmented into behavioral groups  
6. Streamlit dashboard built for interactive analysis  

---

## RFM Metrics

- Recency: Days since last purchase  
- Frequency: Number of orders  
- Monetary: Total spending  

---

## Customer Segments

- Champions – High value, frequent, recent customers  
- Loyal Customers – Repeat buyers  
- Potential – Moderate engagement  
- At Risk – Declining activity  
- Lost – Inactive customers  

---

## Dashboard Features

- Segment distribution visualization  
- Revenue contribution by segment  
- Customer behavior scatter analysis  
- Interactive filtering (segment, recency, monetary)  
- Top customers identification  
- Business recommendations  

---

## Key Insights

- A small group of customers contributes a large share of revenue  
- At-risk customers can be targeted with retention campaigns  
- High-frequency users show strong revenue potential  

---

## How to Run

1. Clone the repository  
2. Create and activate a virtual environment  
3. Install dependencies  

```bash
pip install -r requirements.txt