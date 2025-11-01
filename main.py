import streamlit as st
from prediction_helper import predict

st.set_page_config(page_title="Кредитный риск", layout="wide")
st.title("Оценка кредитного риска")

# Создаем три колонки
col1, col2, col3 = st.columns(3)

with col1:
    st.header("Основная информация")

    # Возраст
    age = st.number_input("Age", min_value=18, max_value=100, value=50, step=1)

    # Доход
    income = st.number_input("Income", min_value=0, value=1200000, step=1000)

    # Сумма кредита
    loan_amount = st.number_input("Loan Amount", min_value=0, value=8560000, step=1000)

    # Срок кредита
    loan_tenure = st.number_input("Loan Tenure (months)", min_value=1, max_value=120, value=36, step=1)

with col2:
    st.header("Кредитная история")

    # Средний DPD
    avg_dpd = st.number_input("Avg DPD", min_value=0, value=2, step=1)

    # Delinquency Ratio
    delinquency_ratio = st.number_input("Delinquency Ratio", min_value=0, max_value=100, value=10, step=1)

    # Credit Utilization Ratio
    credit_utilization_ratio = st.number_input("Credit Utilization Ratio", min_value=0, max_value=100, value=30, step=1)

    # Open Loan Accounts
    open_loan_accounts = st.number_input("Open Loan Accounts", min_value=1, value=1, step=1)

with col3:
    st.header("Дополнительная информация")

    # Расчет Loan to Income Ratio
    if income > 0:
        loan_to_income_ratio = loan_amount / income
    else:
        loan_to_income_ratio = 0

    # Loan to Income Ratio (только вывод)
    st.number_input(
        "Loan to Income Ratio",
        value=float(f"{loan_to_income_ratio:.2f}"),
        format="%.2f",
        key="loan_to_income_display",
        disabled=True
    )

    # Тип проживания
    residence_type = st.selectbox(
        "Residence Type",
        ["Owned", "Mortgage", "Rented"]
    )

    # Цель кредита
    loan_purpose = st.selectbox(
        "Loan Purpose",
        ["Home", "Auto", "Personal", "Education"]
    )

    # Тип кредита
    loan_type = st.selectbox(
        "Loan Type",
        ["Secured", "Unsecured"]
    )

# Кнопка расчета
if st.button("Calculate Risk"):
    probability, credit_score, rating = predict(age, income, loan_amount, loan_tenure, avg_dpd, delinquency_ratio, credit_utilization_ratio, open_loan_accounts, residence_type, loan_purpose, loan_type)

    st.write(f"Default Probability: {probability:.2%}")
    st.write(f"Credit Score: {credit_score}")
    st.write(f"Rating: {rating}")