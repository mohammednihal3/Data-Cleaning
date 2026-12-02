# Create a pairplot to visualize relationships between selected features.

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")

# Select features for pairplot
selected_features = [
    "Study_Hours",
    "Attendance",
    "Previous_Marks",
    "Assignment_Marks",
    "Sleep_Hours",
    "Final_Marks"
]

# Create pairplot
sns.pairplot(df[selected_features])

plt.suptitle("Pairplot of Student Performance Features", y=1.02)

plt.show()