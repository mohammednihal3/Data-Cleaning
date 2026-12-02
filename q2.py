import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student.csv")

# Histogram of Final Marks
plt.figure(figsize=(8, 5))

plt.hist(df["Final_Marks"], bins=10, edgecolor="black")

plt.title("Distribution of Final Marks")
plt.xlabel("Final Marks")
plt.ylabel("Number of Students")

plt.show()

# Scatterplot – Study Hours vs Final Marks
plt.figure(figsize=(8, 5))

sns.scatterplot(
    x="Study_Hours",
    y="Final_Marks",
    data=df
)

plt.title("Study Hours vs Final Marks")
plt.xlabel("Study Hours")
plt.ylabel("Final Marks")

plt.show()

