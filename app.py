from fastapi import FastAPI
from pydantic import BaseModel
from model import predict

app = FastAPI()

class Input(BaseModel):
    number: int

@app.post("/predict")
def prediction(data: Input):
    result = predict(data.number)
    return result