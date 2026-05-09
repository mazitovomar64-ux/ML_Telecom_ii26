from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel

model = joblib.load('telecom_log_model.pkl')
scaler = joblib.load('scaler_telecom.pkl')


telecom_app = FastAPI()

class TelecomSchema(BaseModel):
    tenure: int
    MonthlyCharges: float
    TotalCharges: float
    Contract: object
    InternetService: object
    OnlineSecurity: object
    TechSupport: object


@telecom_app.post('/predict', response_model=dict)
async def predict_telecom(telecom: TelecomSchema):
    telecom_data = telecom.dict()



    Contract = telecom_data.pop('Contract')
    Contract_1_0 = [
        1 if Contract == 'One year' else 0,
        1 if Contract == 'Two year' else 0
    ]

    InternetService = telecom_data.pop('InternetService')
    InternetService_1_0 = [
        1 if InternetService == 'Fiber optic' else 0,
        1 if InternetService == 'No' else 0
    ]

    OnlineSecurity = telecom_data.pop('OnlineSecurity')
    OnlineSecurity_1_0 = [
        1 if OnlineSecurity == 'Yes' else 0,
        1 if OnlineSecurity == 'No internet service' else 0
    ]


    TechSupport = telecom_data.pop('TechSupport')
    TechSupport_1_0 = [
        1 if TechSupport == 'Yes' else 0,
        1 if TechSupport == 'No internet service' else 0
    ]




    data = list(telecom_data.values()) + Contract_1_0 + InternetService_1_0 + OnlineSecurity_1_0 + TechSupport_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = {1: 'Yes' , 0: 'No'}
    return {'Telecom': new_data[pred]}


if __name__ == '__main__':
    uvicorn.run(telecom_app, host='127.0.0.1', port=9000)