
import pandas as pd
import numpy as np
import os

print("====================================")
print("       DATA CLEANING AUTOMATION")
print("====================================")

# 1. Load original dataset
df = pd.read_excel("student_data.xlsx")

print("\nOriginal Dataset:")
print(df)

# 2. Display dataset information
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Remove duplicate student IDs
df = df.drop_duplicates(subset=["Student_ID"], keep="first")

# 5. Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Marks"] = df["Marks"].fillna(df["Marks"].median())
df["Department"] = df["Department"].fillna("Unknown")
df["Email"] = df["Email"].fillna("Not Available")

# 6. Standardize gender
df["Gender"] = df["Gender"].replace({
    "FEMALE": "Female",
    "female": "Female",
    "F": "Female",
    "MALE": "Male",
    "male": "Male",
    "M": "Male"
})

# 7. Standardize department
df["Department"] = df["Department"].str.upper()

# 8. Handle invalid marks
df.loc[(df["Marks"] < 0) | (df["Marks"] > 100), "Marks"] = np.nan
df["Marks"] = df["Marks"].fillna(df["Marks"].median())

# 9. Save cleaned dataset
os.makedirs("output", exist_ok=True)

df.to_excel("output/cleaned_data.xlsx", index=False)

# 10. Display final results
print("\nCleaned Dataset:")
print(df)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\n====================================")
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("Cleaned file saved in output folder.")
print("====================================")

