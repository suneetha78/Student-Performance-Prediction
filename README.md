# 🎓 Student Performance Predictor

A machine learning web app that predicts a student's final grade (0–20) and flags students who may need extra support.

## Features
- Data exploration using SQL (SQLite)
- Charts showing factors linked to final grades
- Comparison of Linear Regression and Random Forest
- Interactive Streamlit web app

## Tech Stack
Python, SQL, Pandas, Matplotlib, Seaborn, scikit-learn, Streamlit

## Dataset
[UCI Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance) (Portuguese language course): 649 students, 33 columns, no missing values. Licensed under CC BY 4.0.

## Key Findings
- Students with no past failures averaged 12.51, compared with about 8–9 for those with failures.
- Average grades were higher for students who studied more, levelling off in the top group.
- The second period grade (G2) has a strong positive relationship with the final grade (G3).

These are associations and do not prove cause.

![Charts](charts.png)

## Model Results
Tested on 20% of the data.

| Features | Model | MAE | R² |
|---|---|---|---|
| With G1 and G2 | Linear Regression | 0.77 | 0.85 |
| With G1 and G2 | Random Forest | 0.75 | 0.84 |
| Without G1 and G2 | Linear Regression | 2.16 | 0.16 |
| Without G1 and G2 | Random Forest | 2.06 | 0.18 |

The web app uses Linear Regression with five inputs: G1, G2, study time, past failures and absences.

## Project Structure
| File | Purpose |
|---|---|
| `load.py` | Loads and checks the data |
| `explore.py` | Runs SQL queries |
| `charts.py` | Creates charts |
| `train.py` | Trains and compares models |
| `app.py` | Streamlit web app |

## How to Run
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Limitations
- Accuracy depends heavily on earlier grades (G1 and G2).
- The data comes from two Portuguese schools, so results may not apply elsewhere.

## Author
**Suneetha**, B.Tech CSE, KITS
