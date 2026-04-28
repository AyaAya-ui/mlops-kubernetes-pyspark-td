from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.encoders import jsonable_encoder
import joblib
import numpy as np

class IrisFeatures(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

app = FastAPI()

model = joblib.load("model.pkl")

# mapping id → nom
iris_names = ["setosa", "versicolor", "virginica"]

@app.post("/predict")
def predict(features: IrisFeatures):
    data = jsonable_encoder(features)
    arr = np.array([list(data.values())])

    pred = model.predict(arr)[0]

    return {
        "prediction_id": int(pred),
        "prediction_name": iris_names[pred]
    }
