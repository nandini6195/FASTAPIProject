from fastapi import FastAPI
from pydantic import BaseModel
from model import model
import uvicorn

app=FastAPI()

class InputData(BaseModel):
   
   feature1: float

@app.get('/')
def index():
    return {'Message': 'hello world'}

@app.post("/predict")
def predict(data: InputData):
    input_features=[[data.feature1]]
    prediction = model.predict(input_features)
    return {"prediction": prediction[0]}