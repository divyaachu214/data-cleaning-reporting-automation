# Data Cleaning & Reporting Automation

## Project Overview
This project automates the process of cleaning student data, analysing information, and generating Excel reports and visualizations using Python.

It uses a sample student dataset containing missing values, duplicate records, inconsistent formats, and invalid marks.

## Objectives
- Clean incomplete and incorrect data.
- Remove duplicate records.
- Handle missing values.
- Standardize gender and department formats.
- Analyse student performance.
- Generate Excel reports automatically.
- Create graphs for better understanding.

## Technologies Used
- Python
- Pandas
- NumPy
- OpenPyXL
- Matplotlib
- Seaborn

## Project Structure
```text
Data_Cleaning_Project/
│
├── main.py
├── create_dataset.py
├── data_cleaning.py
├── generate_report.py
├── README.md
│
├── student_data.xlsx
│
├── output/
│   ├── cleaned_data.xlsx
│   └── final_report.xlsx
│
└── charts/
    ├── department_count.png
    ├── gender_distribution.png
    └── department_performance.png
```

## How to Run the Project

1. Install Python.
2. Install the required libraries:

```bash
py -3.13 -m pip install pandas numpy openpyxl matplotlib seaborn
```

3. Open the project folder in VS Code.
4. Run the main program:

```bash
py -3.13 main.py
```

## Project Workflow
1. Create a sample student dataset.
2. Clean the dataset using Python.
3. Analyse the cleaned data.
4. Generate Excel reports.
5. Create graphs and visualizations.

## Output
The project generates:

- `cleaned_data.xlsx` – Cleaned student dataset.
- `final_report.xlsx` – Summary and department-wise reports.
- `department_count.png` – Department-wise student count.
- `gender_distribution.png` – Gender distribution chart.
- `department_performance.png` – Department-wise average marks.

## Conclusion
This project demonstrates how Python can automate data cleaning, data analysis, Excel reporting, and visualization. It reduces manual work and makes data processing easier and more efficient.
