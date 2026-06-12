import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="RetailPulse Dashboard",
    layout="wide"
)

# --------------------------------------------------
# PATHS
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_retail.csv"
SEG_PATH = BASE_DIR / "data" / "processed" / "customer_segments.csv"
FORECAST_PATH = BASE_DIR / "data" / "processed" / "forecast.csv"
CHURN_PATH = BASE_DIR / "data" / "processed" / "churn_data.csv"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
if not DATA_PATH.exists():
    st.error("cleaned_retail.csv not found. Run data_cleaning.py first.")
    st.stop()

df = pd.read_csv(DATA_PATH)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# --------------------------------------------------
# TITLE
# --------------------------------------------------
st.title("📊 RetailPulse - AI Retail Analytics Dashboard")

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>

.kpi-card{
background-color:#f8f9fa;
padding:20px;
border-radius:15px;
box-shadow:0px 2px 8px rgba(0,0,0,0.15);
text-align:center;
margin-bottom:15px;
}

.kpi-title{
font-size:18px;
font-weight:bold;
}

.kpi-value{
font-size:30px;
font-weight:bold;
color:#0066cc;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
page = st.sidebar.selectbox(
    "Navigation",
    [
        "🏠 Home",
        "📈 Sales Analytics",
        "📅 Monthly & Seasonal Sales",
        "🛍 Product Performance",
        "👥 Customer Analytics",
        "🧑 Customer Behaviour",
        "🌍 Regional Sales",
        "💰 Profit & Revenue",
        "📦 Inventory Risk",
        "🧾 Orders & Transactions",
        "👥 Customer Segmentation",
        "📊 Forecasting",
        "⚠️ Churn Analysis",
        "📈 Advanced Analytics",
        "🔍 Interactive Filters",
        "📦 Inventory"
    ]
)

# --------------------------------------------------
# HOME
# --------------------------------------------------
if page == "🏠 Home":

    revenue = df["TotalPrice"].sum()
    orders = df["Invoice"].nunique()
    customers = df["Customer ID"].nunique()

    c1,c2,c3 = st.columns(3)

    c1.metric("Revenue", f"₹ {revenue:,.0f}")
    c2.metric("Orders", orders)
    c3.metric("Customers", customers)

    st.subheader("Sales Trend")

    sales = df.groupby("InvoiceDate")["TotalPrice"].sum()

    st.line_chart(sales)

    st.subheader("Top Products")

    products = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(products)

# --------------------------------------------------
# SALES ANALYTICS
# --------------------------------------------------
elif page == "📈 Sales Analytics":

    sales = df.groupby("InvoiceDate")["TotalPrice"].sum()

    st.line_chart(sales)

# --------------------------------------------------
# MONTHLY SALES
# --------------------------------------------------
elif page == "📅 Monthly & Seasonal Sales":

    monthly = (
        df.groupby(df["InvoiceDate"].dt.month)
        ["TotalPrice"]
        .sum()
    )

    st.bar_chart(monthly)

# --------------------------------------------------
# PRODUCT PERFORMANCE
# --------------------------------------------------
elif page == "🛍 Product Performance":

    products = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(products)

# --------------------------------------------------
# CUSTOMER ANALYTICS
# --------------------------------------------------
elif page == "👥 Customer Analytics":

    customer_sales = (
        df.groupby("Customer ID")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
    )

    st.metric(
        "Average Customer Value",
        f"₹ {customer_sales.mean():,.0f}"
    )

    st.dataframe(
        customer_sales
        .reset_index()
        .head(20)
    )

# --------------------------------------------------
# CUSTOMER BEHAVIOUR
# --------------------------------------------------
elif page == "🧑 Customer Behaviour":

    purchases = (
        df.groupby("Customer ID")["Invoice"]
        .nunique()
    )

    st.metric(
        "Average Purchase Frequency",
        round(purchases.mean(),2)
    )

    st.bar_chart(
        purchases.value_counts()
    )

# --------------------------------------------------
# REGIONAL SALES
# --------------------------------------------------
elif page == "🌍 Regional Sales":

    country_sales = (
        df.groupby("Country")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(15)
    )

    st.bar_chart(country_sales)

    # --------------------------------------------------
# PROFIT & REVENUE
# --------------------------------------------------
elif page == "💰 Profit & Revenue":

    df["Profit"] = df["TotalPrice"] * 0.20

    revenue = df["TotalPrice"].sum()
    profit = df["Profit"].sum()

    c1,c2 = st.columns(2)

    c1.metric("Revenue", f"₹ {revenue:,.0f}")
    c2.metric("Profit", f"₹ {profit:,.0f}")

# --------------------------------------------------
# INVENTORY RISK
# --------------------------------------------------
elif page == "📦 Inventory Risk":

    inventory = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values()
    )

    st.subheader("Slow Moving Products")
    st.dataframe(inventory.head(10))

# --------------------------------------------------
# ORDERS & TRANSACTIONS
# --------------------------------------------------
elif page == "🧾 Orders & Transactions":

    total_orders = df["Invoice"].nunique()

    avg_order = (
        df["TotalPrice"].sum()
        /
        total_orders
    )

    st.metric("Total Orders", total_orders)

    st.metric(
        "Average Order Value",
        round(avg_order,2)
    )

# --------------------------------------------------
# CUSTOMER SEGMENTATION
# --------------------------------------------------
elif page == "👥 Customer Segmentation":

    if SEG_PATH.exists():

        seg = pd.read_csv(SEG_PATH)

        st.dataframe(seg.head())

        st.bar_chart(
            seg["Cluster"].value_counts()
        )

    else:
        st.warning("Run segmentation.py first")

# --------------------------------------------------
# FORECASTING
# --------------------------------------------------
elif page == "📊 Forecasting":

    if FORECAST_PATH.exists():

        forecast = pd.read_csv(FORECAST_PATH)

        st.line_chart(
            forecast["yhat"]
        )

        st.dataframe(
            forecast[
                ["ds","yhat"]
            ].tail(30)
        )

    else:
        st.warning("Run forecasting.py first")

# --------------------------------------------------
# CHURN ANALYSIS
# --------------------------------------------------
elif page == "⚠️ Churn Analysis":

    if CHURN_PATH.exists():

        churn = pd.read_csv(CHURN_PATH)

        st.dataframe(churn.head())

        st.bar_chart(
            churn["Churn"].value_counts()
        )

    else:
        st.warning("Run churn.py first")

# --------------------------------------------------
# ADVANCED ANALYTICS
# --------------------------------------------------
elif page == "📈 Advanced Analytics":

    top_customers = (
        df.groupby("Customer ID")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(top_customers)

# --------------------------------------------------
# INTERACTIVE FILTERS
# --------------------------------------------------
elif page == "🔍 Interactive Filters":

    countries = st.multiselect(
        "Country",
        df["Country"].unique(),
        default=df["Country"].unique()
    )

    filtered = df[
        df["Country"].isin(countries)
    ]

    st.dataframe(filtered.head(100))

    st.metric(
        "Filtered Revenue",
        f"₹ {filtered['TotalPrice'].sum():,.0f}"
    )

# --------------------------------------------------
# INVENTORY OPTIMIZATION
# --------------------------------------------------
elif page == "📦 Inventory":

    if FORECAST_PATH.exists():

        forecast = pd.read_csv(FORECAST_PATH)

        stock = (
            forecast["yhat"]
            .tail(30)
            .sum()
        )

        st.metric(
            "Recommended Stock",
            f"{stock:,.0f}"
        )

    else:
        st.warning("Run forecasting.py first")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.sidebar.markdown("---")

st.sidebar.info("""
RetailPulse

Models Used:
• RFM Analysis
• K-Means Clustering
• Prophet Forecasting
""")