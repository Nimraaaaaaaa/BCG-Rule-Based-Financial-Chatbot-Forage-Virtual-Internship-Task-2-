import streamlit as st
import pandas as pd

# Load Excel file
@st.cache_data
def load_data():
    df = pd.read_csv("financial_data.csv")
    return df

df = load_data()

st.title("💰 Financial Chatbot (BCG Task)")

# Select company
company = st.selectbox("Select Company", df["Company"].unique())

# Select year
year = st.selectbox("Select Fiscal Year", df["Fiscal Year"].unique())

# Filter data
filtered_data = df[(df["Company"] == company) & (df["Fiscal Year"] == year)]

if not filtered_data.empty:
    row = filtered_data.iloc[0]
else:
    row = None

# Chatbot logic
def chatbot(query):
    query = query.lower()

    if row is None:
        return "Data not found."

    if "total revenue" in query:
        return f"{company} ({year}) Total Revenue is ${row['Total Revenue ($B)']} Billion"

    elif "net income" in query:
        return f"{company} ({year}) Net Income is ${row['Net Income ($B)']} Billion"

    elif "total assets" in query:
        return f"{company} ({year}) Total Assets are ${row['Total Assets ($B)']} Billion"

    elif "total liabilities" in query:
        return f"{company} ({year}) Total Liabilities are ${row['Total Liabilities ($B)']} Billion"

    elif "cash flow" in query:
        return f"{company} ({year}) Cash Flow from Operations is ${row['Cash Flow from Operations ($B)']} Billion"

    else:
        return "Sorry, I can only answer predefined financial queries."

# Input
user_query = st.text_input("Ask a financial question:")

if user_query:
    response = chatbot(user_query)
    st.write(response)