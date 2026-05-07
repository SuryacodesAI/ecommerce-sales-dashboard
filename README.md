E-Commerce Sales Dashboard

An interactive and end-to-end E-Commerce Sales Analytics Dashboard built using Python, Pandas, Plotly, Streamlit, and OOP concepts.
This project performs data cleaning, exploratory data analysis (EDA), revenue tracking, customer segmentation using RFM analysis, and interactive business visualization.

Project Overview

This project analyzes real-world e-commerce transactional data to generate meaningful business insights such as:

Revenue trends
Monthly sales growth
Top-performing countries
Product performance
Customer purchase behavior
RFM customer segmentation
Interactive dashboards

The project follows a professional modular structure suitable for:

Resume Projects
Portfolio Projects
Data Analytics Practice
Data Science Learning
Python OOP Demonstration
Features
Data Cleaning
Removes null values
Removes cancelled invoices
Removes invalid quantities and prices
Converts date columns properly
Creates revenue columns
Exploratory Data Analysis (EDA)
Country-wise revenue analysis
Monthly sales trends
Top products analysis
Revenue distribution insights
RFM Customer Segmentation

Implements:

Recency
Frequency
Monetary

analysis for customer segmentation.

Used to identify:

VIP Customers
Loyal Customers
Lost Customers
Regular Customers
Interactive Dashboard

Built using:

Streamlit
Plotly

Dashboard includes:

KPI Metrics
Revenue Charts
Country-wise Analysis
Interactive Visualizations
Tech Stack
Technology	Usage
Python	Core Programming
Pandas	Data Manipulation
NumPy	Numerical Operations
Matplotlib	Visualization
Plotly	Interactive Charts
Streamlit	Dashboard
OOP	Project Architecture
Project Structure
ecommerce-sales-dashboard/
│
├── data/
│   ├── raw/
│   │   └── data.csv
│   │
│   └── processed/
│       └── cleaned_data.csv
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_rfm_analysis.ipynb
│
├── src/
│   ├── classes/
│   │   ├── customer.py
│   │   ├── product.py
│   │   └── order.py
│   │
│   ├── utils/
│   │   └── helper.py
│   │
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── rfm_analysis.py
│   └── dashboard.py
│
├── dashboard/
│   └── app.py
│
├── visuals/
│
├── requirements.txt
├── README.md
└── main.py
Dataset

Dataset used:

Kaggle E-Commerce Dataset

Dataset contains:

Orders
Products
Customers
Countries
Revenue Information
Invoice Details
Installation
Clone Repository
git clone https://github.com/yourusername/ecommerce-sales-dashboard.git
Move Into Project Folder
cd ecommerce-sales-dashboard
Install Dependencies
pip install -r requirements.txt
Run Project
Run Main Analysis
python main.py
Run Dashboard
python -m streamlit run dashboard/app.py
Output

The project generates:

Cleaned datasets
Revenue analysis
Monthly trend charts
Customer segmentation
Interactive dashboard
Dashboard Preview

Dashboard includes:

Revenue KPI
Orders KPI
Customer KPI
Country-wise sales chart
Monthly revenue trend
Learning Outcomes

Through this project, you will learn:

Data Cleaning Techniques
Exploratory Data Analysis
Business Analytics
Customer Segmentation
Object-Oriented Programming in Python
Dashboard Development
Data Visualization
Modular Project Structuring
Future Improvements

Possible enhancements:

Machine Learning Sales Prediction
Customer Churn Prediction
Recommendation System
SQL Database Integration
Deployment on Streamlit Cloud
Advanced Filters
Real-time Analytics
Resume Description

Built an end-to-end E-Commerce Sales Dashboard using Python, Pandas, Plotly, Streamlit, and OOP concepts. Implemented data cleaning, exploratory data analysis, revenue tracking, RFM customer segmentation, and interactive business visualizations for customer and sales insights.

Author

Venkatasurya Abburi

License

This project is open-source and available under the MIT License.