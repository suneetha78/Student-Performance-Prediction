import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student-por.csv", sep=";")
print("Duplicate rows:", df.duplicated().sum())

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

sns.histplot(df["G3"], bins=20, ax=axes[0, 0])
axes[0, 0].set_title("Final marks")

sns.barplot(data=df, x="studytime", y="G3", ax=axes[0, 1])
axes[0, 1].set_title("Study time vs marks")

sns.barplot(data=df, x="failures", y="G3", ax=axes[1, 0])
axes[1, 0].set_title("Past failures vs marks")

sns.scatterplot(data=df, x="G2", y="G3", ax=axes[1, 1])
axes[1, 1].set_title("Second period grade vs final grade")

plt.tight_layout()
plt.savefig("charts.png")
plt.show()