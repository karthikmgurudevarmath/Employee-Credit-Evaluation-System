import streamlit as st
import pandas as pd

# Define the employee data
data = {
    'Employee ID': [1, 2, 3, 4, 5, 6],
    'Income': ['High', 'High', 'High', 'Low', 'Low', 'Low'],
    'Credit Score': ['Good', 'Good', 'Poor', 'Good', 'Poor', 'Poor'],
    'Employment Status': [
        'Employed', 
        'Unemployed', 
        'Employed', 
        'Employed', 
        'Employed and Unemployed', 
        'Employed and Unemployed'
    ]
}

df = pd.DataFrame(data)

# Simple systematic rule to determine approval
def check_approval(row):
    # For example, if Credit Score is Good, approve them. If Poor, do not approve.
    if row['Credit Score'] == 'Good':
        return 'Approved'
    else:
        return 'Not Approved'

df['Loan Approval Status'] = df.apply(check_approval, axis=1)

# Set page config
st.set_page_config(page_title="Employee Loan Approval Dashboard", layout="wide")

st.title("🏦 Employee Loan Approval Dashboard")

st.markdown("### Systematic Approval Overview")
st.markdown("This dashboard tracks the loan approval status of employees based on their financial profiles.")

# Display metrics
col1, col2, col3 = st.columns(3)
approved_count = len(df[df['Loan Approval Status'] == 'Approved'])
not_approved_count = len(df[df['Loan Approval Status'] == 'Not Approved'])

col1.metric("Total Applications", len(df))
col2.metric("Approved ✅", approved_count)
col3.metric("Not Approved ❌", not_approved_count)

# Display tabular data
st.subheader("📋 Application Details")
# styled dataframe to highlight status
def color_status(val):
    color = '#d4edda' if val == 'Approved' else '#f8d7da'
    text_color = '#155724' if val == 'Approved' else '#721c24'
    return f'background-color: {color}; color: {text_color}; font-weight: bold;'

st.dataframe(df.style.applymap(color_status, subset=['Loan Approval Status']), use_container_width=True)

st.subheader("📊 Analytics")
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.markdown("**Approval by Credit Score**")
    credit_approval = df.groupby(['Credit Score', 'Loan Approval Status']).size().unstack(fill_value=0)
    st.bar_chart(credit_approval)

with col_chart2:
    st.markdown("**Approval by Income Level**")
    income_approval = df.groupby(['Income', 'Loan Approval Status']).size().unstack(fill_value=0)
    st.bar_chart(income_approval)
