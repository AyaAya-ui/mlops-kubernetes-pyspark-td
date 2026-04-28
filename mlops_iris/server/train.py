from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

def train():
    iris = load_iris()
    X = iris.data
    y = iris.target

    model = RandomForestClassifier()
    model.fit(X, y)

    joblib.dump(model, "model.pkl")
    print(" Modèle entraîné et enregistré !")

if __name__ == "__main__":
    train()
