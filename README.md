# 🧹 Automated Data Cleaning System Using Python

## 📌 Project Overview

The **Automated Data Cleaning System** is a Python-based project developed using Pandas to automate the process of identifying, analyzing, and handling data-quality issues in a retail sales dataset.

The project focuses on transforming raw, inconsistent data into a cleaner and more structured dataset that can be used for further data analysis.

## 🎯 Project Objectives

- Identify missing values in the dataset.
- Detect and remove duplicate records.
- Handle missing numerical and categorical values.
- Convert inconsistent date formats into a standard datetime format.
- Detect and handle outliers using the IQR method.
- Identify and correct invalid age values.
- Generate data-quality reports.
- Export the cleaned dataset into CSV format.

## 🛠️ Technologies Used

- **Python** – Core programming language
- **Pandas** – Data manipulation and cleaning
- **NumPy** – Numerical data operations
- **VS Code** – Development environment

## 📂 Project Structure

```text
Automated_Data_Cleaning_System/
│
├── data/
│   ├── raw_retail_sales_dirty_dataset.csv
│   └── cleaned_retail_sales.csv
│
├── src/
│   ├── data_profiler.py
│   └── data_cleaner.py
│
├── reports/
│
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Features and Implementation

### 1. Data Profiling

- Dataset shape analysis.
- Missing value count and percentage.
- Duplicate record detection.
- Data type identification.
- Numerical column identification.
- Outlier detection using the IQR method.

### 2. Missing Value Handling

- Numerical missing values filled using median imputation.
- Missing city values handled using mode imputation.
- Missing customer names replaced with "Unknown".
- Missing emails replaced with "Not Provided".

### 3. Date Cleaning

- Converted inconsistent date formats into datetime format.
- Identified invalid date values.
- Handled missing shipping dates using median shipping duration.
- Flagged invalid order dates for manual review.

### 4. Duplicate Record Handling

- Identified duplicate rows.
- Removed duplicate records while preserving the first occurrence.

### 5. Outlier Handling

- Used the Interquartile Range (IQR) method.
- Calculated lower and upper boundaries.
- Applied outlier capping to the Age column.

### 6. Age Validation

- Identified negative ages and ages above 100.
- Replaced invalid age values with missing values.
- Filled invalid ages using median imputation.
- Verified the final age range.

### 7. Data Export

- Exported the cleaned dataset into CSV format.
- Generated a final data-quality report.

## 📊 Project Results

The project processed an original retail sales dataset containing 20,150 records.

| Metric                      | Result |
| --------------------------- | -----: |
| Original Records            | 20,150 |
| Final Records               | 20,000 |
| Original Columns            |     24 |
| Final Columns               |     25 |
| Duplicate Records Removed   |    150 |
| Age Outliers Capped         |     26 |
| Invalid Ages Handled        |     16 |
| Invalid Order Dates Flagged |    100 |
| Remaining Missing Values    |    101 |

### Remaining Missing Values

| Column     | Missing Values |
| ---------- | -------------: |
| Order_Date |            100 |
| Ship_Date  |              1 |
| **Total**  |        **101** |

## 📚 Key Learning Outcomes

Through this project, I gained practical experience in:

- Python programming and object-oriented programming.
- Data manipulation using Pandas.
- Handling missing and duplicate values.
- Statistical outlier detection using IQR.
- Data validation and preprocessing.
- Working with datetime data.
- Building reusable Python classes and methods.
- Exporting cleaned datasets.
