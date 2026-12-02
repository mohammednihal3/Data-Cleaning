# Analyze the relationship between attendance and final marks
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student.csv")

plt.figure(figsize=(8, 5))

sns.scatterplot(
    x="Attendance",
    y="Final_Marks",
    data=df
)

plt.title("Attendance vs Final Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Final Marks")

plt.show()