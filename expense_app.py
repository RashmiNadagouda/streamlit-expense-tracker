import streamlit as st
import pandas as pd
import os
from datetime import date

# -------------------------------
# Page Config (VERY IMPORTANT)
# -------------------------------
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# -------------------------------
# Title
# -------------------------------
st.title("💰 Daily Expense Tracker")
st.caption("Track, analyze, and manage your daily expenses easily")

st.divider()

# -------------------------------
# Load or Initialize Data
# -------------------------------
if "expenses" not in st.session_state:
    if os.path.exists("expenses.csv"):
        st.session_state.expenses = pd.read_csv("expenses.csv").to_dict("records")
    else:
        st.session_state.expenses = []

# -------------------------------
# SIDEBAR (Inputs + Filters)
# -------------------------------
st.sidebar.header("➕ Add Expense")

expense_amount = st.sidebar.number_input(
    "Amount (₹)",
    min_value=0.0,
    step=10.0
)

expense_category = st.sidebar.selectbox(
    "Category",
    ["Food", "Travel", "Shopping", "Bills", "Others"]
)

expense_date = st.sidebar.date_input(
    "Date",
    value=date.today()
)

if st.sidebar.button("Add Expense"):
    new_expense = {
        "Date": expense_date,
        "Category": expense_category,
        "Amount (₹)": expense_amount
    }
    st.session_state.expenses.append(new_expense)
    pd.DataFrame(st.session_state.expenses).to_csv("expenses.csv", index=False)
    st.sidebar.success("Expense added!")

st.sidebar.divider()
st.sidebar.header("🔍 Filters")

if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.strftime("%B")

    selected_category = st.sidebar.selectbox(
        "Filter by Category",
        ["All"] + sorted(df["Category"].unique().tolist())
    )

    selected_month = st.sidebar.selectbox(
        "Filter by Month",
        ["All"] + df["Month"].unique().tolist())
else:
    df = pd.DataFrame()
    selected_category = "All"
    selected_month = "All"

# Apply filters
filtered_df = df.copy()

if not df.empty:
    if selected_category != "All":
        filtered_df = filtered_df[filtered_df["Category"] == selected_category]

    if selected_month != "All":
        filtered_df = filtered_df[filtered_df["Month"] == selected_month]

# -------------------------------
# TOP SUMMARY METRICS
# -------------------------------
st.subheader("📊 Overview")

col1, col2 = st.columns(2)

with col1:
    total_spent = filtered_df["Amount (₹)"].sum() if not filtered_df.empty else 0
    st.metric("Total Spent (₹)", f"{total_spent:.2f}")

with col2:
    total_entries = len(filtered_df)
    st.metric("Total Expenses", total_entries)

st.divider()

# -------------------------------
# TABLE
# -------------------------------
st.subheader("🧾 Expense Details")

if not filtered_df.empty:
    st.dataframe(
        filtered_df[["Date", "Category", "Amount (₹)"]],
        use_container_width=True
    )
else:
    st.info("No expenses found for selected filters.")

# -------------------------------
# CHART
# -------------------------------
st.subheader("📈 Expense Summary by Category")

if not filtered_df.empty:
    summary = filtered_df.groupby("Category")["Amount (₹)"].sum()
    st.bar_chart(summary)
else:
    st.info("No data available for chart.")

st.divider()

# -------------------------------
# CLEAR DATA
# -------------------------------
st.subheader("⚠️ Danger Zone")

if st.button("Clear All Expenses"):
    st.session_state.expenses = []
    if os.path.exists("expenses.csv"):
        os.remove("expenses.csv")
    st.warning("All expenses have been cleared!")
