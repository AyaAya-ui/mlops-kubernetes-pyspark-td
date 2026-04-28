from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

app = FastAPI(title="Iris Predictor API v0.1.0")

# Train model at startup
iris = load_iris()
model = LogisticRegression(max_iter=200, random_state=42)
model.fit(iris.data, iris.target)


class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float


@app.get("/")
async def root():
    return {"message": "Iris Predictor API", "version": "0.1.0", "model": "LogisticRegression"}


@app.get("/version")
async def version():
    return {"version": "0.1.0", "model": "LogisticRegression"}


@app.post("/predict")
async def predict(data: IrisInput):
    features = [[data.sepal_length, data.sepal_width, data.petal_length, data.petal_width]]
    prediction = model.predict(features)[0]
    proba = model.predict_proba(features)[0]
    species = iris.target_names[prediction]
    return {
        "prediction": int(prediction),
        "species": str(species),
        "confidence": round(float(max(proba)), 4),
        "model_version": "0.1.0",
        "model_type": "LogisticRegression",
    }
