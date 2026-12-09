
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("================================")
print("      AUTOMATED REPORT")
print("================================")

# Load cleaned dataset
df = pd.read_excel("output/cleaned_data.xlsx")

# Create folders
os.makedirs("charts", exist_ok=True)
os.makedirs("output", exist_ok=True)

# Basic statistics
total_students = len(df)
average_marks = df["Marks"].mean()
highest_marks = df["Marks"].max()
lowest_marks = df["Marks"].min()

print("\nTOTAL STUDENTS:", total_students)
print("AVERAGE MARKS:", round(average_marks, 2))
print("HIGHEST MARKS:", highest_marks)
print("LOWEST MARKS:", lowest_marks)

# Department-wise student count
department_count = df["Department"].value_counts()

# Gender distribution
gender_count = df["Gender"].value_counts()

# Department-wise average marks
department_marks = df.groupby("Department")["Marks"].mean()

# Chart 1: Department-wise student count
plt.figure(figsize=(8, 5))
department_count.plot(kind="bar")
plt.title("Students by Department")
plt.xlabel("Department")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("charts/department_count.png")
plt.close()

# Chart 2: Gender distribution
plt.figure(figsize=(6, 6))
gender_count.plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/gender_distribution.png")
plt.close()

# Chart 3: Department-wise average marks
plt.figure(figsize=(8, 5))
department_marks.plot(kind="bar")
plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("charts/department_performance.png")
plt.close()

# Create report Excel file
summary = pd.DataFrame({
    "Metric": [
        "Total Students",
        "Average Marks",
        "Highest Marks",
        "Lowest Marks"
    ],
    "Value": [
        total_students,
        round(average_marks, 2),
        highest_marks,
        lowest_marks
    ]
})

with pd.ExcelWriter("output/final_report.xlsx") as writer:
    summary.to_excel(writer, sheet_name="Summary", index=False)
    department_count.rename("Student Count").to_frame().to_excel(
        writer, sheet_name="Department Statistics"
    )
    department_marks.rename("Average Marks").to_frame().to_excel(
        writer, sheet_name="Performance"
    )

print("\nReports generated successfully!")
print("Charts saved in charts folder.")
print("Excel report saved in output folder.")
