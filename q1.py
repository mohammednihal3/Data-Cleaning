import pandas as pd

df = pd.read_csv("student.csv")
print(df)

# print("First five records")
# print(df.head())

# print("\nLast five records")
# print(df.tail())

# print("No of rows and columns")
# print(df.shape)

# print("Column names")
# print(df.columns)

# print("\n Data types")
# print(df.dtypes)

# print("Display dataset information")
# print(df.info())

# print("Missing values")
# print(df.isnull().sum())

# print("Duplicate records")
# print(df.duplicated().sum())


# convert numeric colums to types
numeric_columns = [
    "Student_ID",
    "Study_Hours",
    "Attendance",
    "Previous_Marks",
    "Assignment_Marks",
    "Sleep_Hours",
    "Final_Marks"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce" )
    
# fill missing values using median
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())
    
# 4. Remove duplicate records
df = df.drop_duplicates()

# 5. Check cleaned dataset
print("\nCLEANED DATASET:")
print(df.head())

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS AFTER CLEANING:")
print(df.duplicated().sum())

# Check for unusual or invalid values

print("CHECKING INVALID VALUES")

# Study hours should be between 0 and 24
print("\nInvalid Study Hours:")
print(df[(df["Study_Hours"] < 0) | (df["Study_Hours"] > 24)])

# Attendance should be between 0 and 100
print("\nInvalid Attendance:")
print(df[(df["Attendance"] < 0) | (df["Attendance"] > 100)])

# Marks should be between 0 and 100
marks_columns = ["Previous_Marks", "Assignment_Marks", "Final_Marks"]

for col in marks_columns:
    print(f"\nInvalid values in {col}:")
    print(df[(df[col] < 0) | (df[col] > 100)])

# Sleep hours should be between 0 and 24
print("\nInvalid Sleep Hours:")
print(df[(df["Sleep_Hours"] < 0) | (df["Sleep_Hours"] > 24)])