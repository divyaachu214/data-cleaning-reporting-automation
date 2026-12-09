
import pandas as pd

# Sample student records with data errors
data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108, 101, 110, 111, 112],
    "Student_Name": [
        "Anu", "Rahul", "Priya", "Karthik", "Meena",
        "Arun", "Divya", "Sneha", "Anu", "Vijay",
        "Ravi", "Nisha"
    ],
    "Age": [20, 21, None, 22, 20, 23, 21, None, 20, 22, 24, 21],
    "Gender": [
        "Female", "Male", "FEMALE", "Male", "female",
        "Male", "Female", "F", "Female", "Male",
        "Male", "Female"
    ],
    "Department": [
        "CSE", "IT", "ECE", "cse", "IT", "ECE",
        "CSE", "IT", "CSE", "ECE", None, "CSE"
    ],
    "Marks": [85, 78, 92, None, 88, 67, 95, 82, 85, 73, 105, 89],
    "Email": [
        "anu@gmail.com", "rahul@gmail.com", None,
        "karthik@gmail.com", "meena@gmail.com",
        "arun@gmail.com", "divya@gmail.com",
        "sneha@gmail.com", "anu@gmail.com",
        "vijay@gmail.com", "ravi@gmail.com",
        "nisha@gmail.com"
    ]
}

df = pd.DataFrame(data)

# Save dataset
df.to_excel("student_data.xlsx", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df)
