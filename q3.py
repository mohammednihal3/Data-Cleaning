# Boxplot – Final Marks
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student.csv")

plt.figure(figsize=(8, 5))

sns.boxplot(y=df["Final_Marks"])

plt.title("Boxplot of Final Marks")
plt.ylabel("Final Marks")

plt.show()
