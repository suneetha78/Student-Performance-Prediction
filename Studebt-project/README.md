# Student Performance Predictor
Predicts a student's final grade (0-20) using Python, SQL,
scikit-learn and Streamlit.

## Results (all features, 20% test data)
- With earlier grades: MAE about 0.75, R2 about 0.85
- Without earlier grades: MAE about 2.1, R2 below 0.2

The app uses Linear Regression with 5 inputs.

## Run
pip install -r requirements.txt
python -m streamlit run app.py

## Data
UCI Student Performance dataset (CC BY 4.0)