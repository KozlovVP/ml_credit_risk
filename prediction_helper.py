import joblib
import pandas as pd
import numpy as np

MODEL_PATH = 'artifacts/model_data.joblib'

model_data = joblib.load(MODEL_PATH)
model = model_data['model']
scaler = model_data['scaler']
features = model_data['features']
cols_to_scale = model_data['cols_to_scale']





def prepare_df(age, income, loan_amount, loan_tenure, avg_dpd, delinquency_ratio, credit_utilization_ratio, open_loan_accounts, residence_type, loan_purpose, loan_type):
    input_data = {
        'age': age,
        'loan_tenure_months': loan_tenure,
        'number_of_open_accounts': open_loan_accounts,
        'credit_utilization_ratio': credit_utilization_ratio,
        'loan_to_income': loan_amount / income if income > 0 else 0,
        'delinquent_ratio': delinquency_ratio,
        'avg_dpd_per_deliquency': avg_dpd,
        'residence_type_Owned': 1 if residence_type == 'Owned' else 0,
        'residence_type_Rented': 1 if residence_type == 'Rented' else 0,
        'loan_purpose_Education': 1 if loan_purpose == 'Education' else 0,
        'loan_purpose_Home': 1 if loan_purpose == 'Home' else 0,
        'loan_purpose_Personal': 1 if loan_purpose == 'Personal' else 0,
        'loan_type_Unsecured': 1 if loan_type == 'Unsecured' else 0
    }

    # dummy columns to remove later
    # add additional fields
    input_data['number_of_dependants'] = 1  # Dummy value
    input_data['years_at_current_address'] = 1  # Dummy value
    input_data['zipcode'] = 1  # Dummy value
    input_data['sanction_amount'] = 1  # Dummy value
    input_data['processing_fee'] = 1  # Dummy value
    input_data['gst'] = 1  # Dummy value
    input_data['net_disbursement'] = 1  # Computed dummy value
    input_data['principal_outstanding'] = 1  # Dummy value
    input_data['bank_balance_at_application'] = 1  # Dummy value
    input_data['number_of_closed_accounts'] = 1  # Dummy value
    input_data['enquiry_count'] = 1  # Dummy value

    df = pd.DataFrame([input_data])

    df[cols_to_scale] = scaler.transform(df[cols_to_scale])

    df = df[features]

    return df



def calculate_credit_risk(input_df, base_score=300, scale_length=600):
    x = np.dot(input_df.values, model.coef_.T) + model.intercept_

    default_probability = 1 / (1 + np.exp(-x))
    non_default_probability = 1 - default_probability

    credit_score = base_score + non_default_probability.flatten() * scale_length

    def get_rating(score):
        if 300 <= score < 500:
            return 'Poor'
        elif 500 <= score < 650:
            return 'Average'
        elif 650 <= score < 750:
            return 'Good'
        elif 750 <= score <= 900:
            return 'Excellent'
        else:
            return 'Undefined'  # in case of any

    rating = get_rating(credit_score[0])

    return default_probability.flatten()[0], credit_score, rating

def predict(age, income, loan_amount, loan_tenure, avg_dpd, delinquency_ratio, credit_utilization_ratio, open_loan_accounts, residence_type, loan_purpose, loan_type):

    input_df = prepare_df(age, income, loan_amount, loan_tenure, avg_dpd, delinquency_ratio, credit_utilization_ratio, open_loan_accounts, residence_type, loan_purpose, loan_type)

    return calculate_credit_risk(input_df)