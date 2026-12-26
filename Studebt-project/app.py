import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("student-por.csv", sep=";")
cols = ["G1", "G2", "studytime", "failures", "absences"]
X_train, X_test, y_train, y_test = train_test_split(
    df[cols], df["G3"], test_size=0.2, random_state=42)

model = LinearRegression().fit(X_train, y_train)
error = mean_absolute_error(y_test, model.predict(X_test))

st.title("Student Performance Predictor")
g1 = st.slider("First period grade (G1)", 0, 20, 10)
g2 = st.slider("Second period grade (G2)", 0, 20, 10)
study = st.selectbox("Weekly study time (1: <2h, 2: 2-5h, 3: 5-10h, 4: >10h)", [1, 2, 3, 4])
fails = st.selectbox("Past failures", [0, 1, 2, 3])
absent = st.number_input("Absences", 0, 100, 2)

if st.button("Predict"):
    row = pd.DataFrame([[g1, g2, study, fails, absent]], columns=cols)
    mark = min(max(model.predict(row)[0], 0), 20)
    st.success(f"Predicted final mark: {mark:.1f} / 20")
    if mark < 10:
        st.warning("This student may need extra support.")

st.caption(f"Average test error: {error:.2f} marks")