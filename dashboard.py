
import streamlit as st
import requests
import pandas as pd

# FastAPI backend address
API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="UPI Transaction Intelligence",
    page_icon="💳",
    layout="wide"
)

st.title("💳 UPI Transaction Intelligence")
st.caption("Analyze your transactions, spending patterns, and income.")

# Fetch data from FastAPI
def fetch_data(endpoint):
    try:
        response = requests.get(
            f"{API_URL}/{endpoint}",
            timeout=5
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        st.error("Cannot connect to FastAPI. Please start the API server.")
        return None


# Get analytics
spending_data = fetch_data("spending")
income_data = fetch_data("income")
category_data = fetch_data("categories")
monthly_data = fetch_data("monthly-spending")
transaction_data = fetch_data("transactions")
high_value_data = fetch_data("high-value")
duplicate_data = fetch_data("duplicates")


# Display summary metrics
if spending_data and income_data:

    total_spending = spending_data["total_spending"]
    total_income = income_data["total_income"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Spending",
        f"₹{total_spending:,.2f}"
    )

    col2.metric(
        "Total Income",
        f"₹{total_income:,.2f}"
    )

    col3.metric(
        "Remaining Balance",
        f"₹{total_income - total_spending:,.2f}"
    )


# Category-wise spending
st.subheader("Category-wise Spending")

if category_data:
    category_df = pd.DataFrame(category_data)

    st.bar_chart(
        category_df.set_index("category")["total_spending"]
    )


# Monthly spending
st.subheader("Monthly Spending")

if monthly_data:
    monthly_df = pd.DataFrame(monthly_data)

    st.line_chart(
        monthly_df.set_index("month")["total_spending"]
    )


# Transaction history
st.subheader("Transaction History")

if transaction_data:
    transaction_df = pd.DataFrame(transaction_data)

    st.dataframe(
        transaction_df,
        use_container_width=True
    )


# High-value transactions
st.subheader("High-Value Transactions")

if high_value_data:
    high_value_df = pd.DataFrame(high_value_data)

    st.dataframe(
        high_value_df,
        use_container_width=True
    )
else:
    st.info("No high-value transactions found.")


# Possible duplicate transactions
st.subheader("Possible Duplicate Transactions")

if duplicate_data:
    duplicate_df = pd.DataFrame(duplicate_data)

    st.warning(
        "These transactions may be duplicates. "
        "Please verify them manually."
    )

    st.dataframe(
        duplicate_df,
        use_container_width=True
    )
else:
    st.success("No possible duplicates found.")
