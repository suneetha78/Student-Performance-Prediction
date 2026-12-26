import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("student-por.csv", sep=";")
y = df["G3"]

feature_sets = {
    "With G1 and G2": df.drop(columns=["G3"]),
    "Without G1 and G2": df.drop(columns=["G1", "G2", "G3"])
}

for name, X in feature_sets.items():
    X = pd.get_dummies(X, drop_first=True)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    for model in [LinearRegression(), RandomForestRegressor(random_state=42)]:
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        print(name, "|", type(model).__name__,
              "| MAE:", round(mean_absolute_error(y_test, pred), 2),
              "| R2:", round(r2_score(y_test, pred), 2))