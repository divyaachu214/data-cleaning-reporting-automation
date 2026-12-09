
import subprocess
import sys

print("\n======================================")
print("   DATA CLEANING & REPORT AUTOMATION")
print("======================================")

# Step 1: Create dataset
print("\nSTEP 1: Creating Dataset...")
subprocess.run(
    [sys.executable, "create_dataset.py"],
    check=True
)

# Step 2: Clean dataset
print("\nSTEP 2: Cleaning Dataset...")
subprocess.run(
    [sys.executable, "data_cleaning.py"],
    check=True
)

# Step 3: Generate reports
print("\nSTEP 3: Generating Reports...")
subprocess.run(
    [sys.executable, "generate_report.py"],
    check=True
)

print("\n======================================")
print("     PROJECT COMPLETED SUCCESSFULLY!")
print("======================================")

print("\nCheck the output folder for Excel reports.")
print("Check the charts folder for graphs.")
