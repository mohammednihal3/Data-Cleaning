# Generate a Correlation Heatmap for Numerical Columns

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student.csv")

# Select numerical columns and calculate correlation
correlation = df.drop(columns=["Student_ID"]).corr()

# Create correlation heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap of Student Performance")

plt.show()