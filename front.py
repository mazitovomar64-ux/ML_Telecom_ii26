import streamlit as st
import requests

api_url = 'http://127.0.0.1:9000/predict'

st.title('Telecom')

tenure_tele = st.number_input('Срок пребывания клиента в месяцах', min_value=0)
Monthly_tele = st.number_input('Месячный платеж')
Total_tele = st.number_input('Общая сумма платежей')
Contract_tele = st.selectbox('Тип контракта', ['Month-to-month', 'One year', 'Two year'])
Internet_tele = st.selectbox('Тип интернет-услуги', ['DSL', 'Fiber optic', 'No'])
Online_tele = st.selectbox('Наличие онлайн-защиты', ['Yes', 'No', 'No internet service'])
Tech_tele = st.selectbox('Наличие техподдержки', ['Yes', 'No', 'No internet service'])


telecom_data = {
    'tenure': tenure_tele,
    'MonthlyCharges': Monthly_tele,
    'TotalCharges': Total_tele,
    'Contract': Contract_tele,
    'InternetService': Internet_tele,
    'OnlineSecurity': Online_tele,
    'TechSupport': Tech_tele
}

if st.button('Предсказать'):
    try:
        answer = requests.post(api_url, json=telecom_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Result: {result['Telecom']}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось соединиться с API')