import pandas as pd

df = pd.read_csv("student-por.csv", sep=";")
print(df.shape)
print(df.head())
print(df.isnull().sum())