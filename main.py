import pandas as pd

from src.data_profiler import DataProfiler

# Load dataset
data = pd.read_csv("raw_retail_sales_dirty_dataset.csv")


# Create object
profiler = DataProfiler(data)

# Display dataset shape
profiler.show_shape()

profiler.missing_values()

profiler.duplicate_records()

profiler.data_types()

print("All Numerical Column in the dataset.".center(50,"*").upper())

print(data.select_dtypes(include="number").columns.to_list())

profiler.outlier_detection()

from src.data_cleaner import Datacleaner

cleaner = Datacleaner(data)

cleaner.handle_missing_value()

print("\n"+"MISSING VALUES AFTER CLEANING".center(50,"*"))


cleaner.handle_categorical_missing_values()

print("Missing City Name: ",cleaner.data["City"].isnull().sum())

cleaner.handle_customer_name()

print("Missing Customer Name: ",cleaner.data["Customer_Name"].isnull().sum())

cleaner.handle_email()

print("Missing Email Name: ",cleaner.data["Email"].isnull().sum())

cleaner.inspect_shipping_dates()

print("Filled Missing Ship_Date Values".center(50,"*").upper())
cleaner.handle_invalid_order_dates()

cleaner.handle_missing_ship_dates()

cleaner.handle_duplicates()

cleaner.handle_outliers()

cleaner.validate_age()

cleaner.handle_invalid_age()

cleaner.verify_age()

cleaner.final_data_quality_report()

cleaner.report_remaining_missing_values()

cleaner.save_cleaned_data()