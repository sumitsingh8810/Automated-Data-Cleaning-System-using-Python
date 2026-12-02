import pandas as pd

class Datacleaner:
    def __init__(self,data):
        self.data = data.copy()

    def handle_missing_value(self):
        self.data["Age"] = self.data["Age"].fillna(self.data["Age"].median())

        self.data["Rating"] = self.data["Rating"].fillna(self.data["Rating"].median())

        self.data["Discount_Percentage"] = self.data["Discount_Percentage"].fillna(self.data["Discount_Percentage"].median())


        print("Numerical missing values handled successfully!")


    def handle_categorical_missing_values(self):

        city_mode = self.data["City"].mode()[0]

        self.data["City"] = self.data["City"].fillna(city_mode)

        print("City missing values handled successfully!")


    def handle_customer_name(self):

        self.data["Customer_Name"] = self.data["Customer_Name"].fillna("Unknown")

        print("Customer Name missing values handled!")

    def handle_email(self):

        self.data["Email"] = self.data["Email"].fillna("Not Provided")

        print("Email missing values handled successfully!")

    def inspect_shipping_dates(self):

        order_dates = pd.to_datetime(self.data["Order_Date"],errors="coerce")

        ship_dates = pd.to_datetime(self.data["Ship_Date"],errors="coerce")

        shipping_days = (ship_dates-order_dates).dt.days

        valid_days = shipping_days[shipping_days>=0].dropna()

        print("\n"+"Shipping Date Analysis".center(50,"*").upper())

        print("Missing Ship Dates: ",ship_dates.isnull().sum())

        print("Median Shipping Days: ",valid_days.median())

        print("Minimum Shipping Days: ",valid_days.min())

        print("Maximum Shipping Days: ",valid_days.max())


    
    def handle_missing_ship_dates(self):

        # Step 1: Preserve original Ship_Date values
        raw_ship_dates = (
            self.data["Ship_Date"]
            .astype("string")
            .str.strip()
        )

        # Step 2: Parse YYYY-MM-DD format
        ship_dates = pd.to_datetime(
            raw_ship_dates,
            format="%Y-%m-%d",
            errors="coerce"
        )

        # Step 3: Parse remaining DD/MM/YYYY format
        remaining_dates = ship_dates.isna()

        ship_dates.loc[remaining_dates] = pd.to_datetime(
            raw_ship_dates.loc[remaining_dates],
            format="%d/%m/%Y",
            errors="coerce"
        )

        # Step 4: Convert Order_Date
        order_dates = pd.to_datetime(
            self.data["Order_Date"],
            errors="coerce"
        )

        # Step 5: Calculate shipping duration
        shipping_days = (ship_dates - order_dates).dt.days

        valid_days = shipping_days[
            shipping_days >= 0
        ].dropna()

        median_days = valid_days.median()

        # Step 6: Identify missing shipping dates
        missing_mask = (
            ship_dates.isna() & order_dates.notna()
        )

        # Step 7: Fill missing shipping dates
        ship_dates.loc[missing_mask] = (
            order_dates.loc[missing_mask]
            + pd.to_timedelta(median_days, unit="D")
        )

        # Step 8: Update dataset
        self.data["Ship_Date"] = ship_dates

        # Step 9: Display report
        print("\n" + "SHIP DATE CLEANING REPORT".center(50, "*"))

        print("Missing Ship Dates Filled:", missing_mask.sum())

        print("Remaining Missing Ship Dates:", ship_dates.isna().sum())

        print("\n" + "RECORDS WITH MISSING SHIP DATES".center(50, "*"))

        remaining_missing = self.data[
            self.data["Ship_Date"].isna()
        ]

        print(
            remaining_missing[
                ["Order_ID", "Ship_Date", "Order_Date"]
            ].to_string(index=False)
        )
        



    
    def handle_invalid_order_dates(self):

        # Step 1: Keep original date values
        raw_order_dates = (
            self.data["Order_Date"]
            .astype("string")
            .str.strip()
        )

        # Step 2: Parse YYYY-MM-DD format
        parsed_dates = pd.to_datetime(
            raw_order_dates,
            format="%Y-%m-%d",
            errors="coerce"
        )

        # Step 3: Parse remaining DD/MM/YYYY format
        missing_dates = parsed_dates.isna()

        parsed_dates.loc[missing_dates] = pd.to_datetime(
            raw_order_dates.loc[missing_dates],
            format="%d/%m/%Y",
            errors="coerce"
        )

        # Step 4: Update Order_Date column
        self.data["Order_Date"] = parsed_dates

        # Step 5: Identify invalid dates
        invalid_dates = self.data["Order_Date"].isna()

        # Step 6: Create a data-quality flag
        self.data["Invalid_Order_Date"] = invalid_dates

        # Step 7: Display report
        print("\n" + "INVALID ORDER DATE REPORT".center(50, "*"))
        print("Invalid Order Dates:", invalid_dates.sum())
        print("Valid Order Dates:", (~invalid_dates).sum())
        print("Invalid records flagged successfully!")

        # Step 8: Display first 10 invalid records
        invalid_report = pd.DataFrame({
            "Order_ID": self.data.loc[
                invalid_dates, "Order_ID"
            ],
            "Original_Order_Date": raw_order_dates.loc[
                invalid_dates
            ]
        })

        print("\nOriginal invalid date values:")
        print(invalid_report.head(10).to_string(index=False))

    def handle_duplicates(self):

        duplicate_count = self.data.duplicated().sum()

        print("\n"+"duplicate record report".center(50,"*").upper())

        print("Total Duplicate Record: ",duplicate_count)

        self.data = self.data.drop_duplicates()

        print("Record After Removing Duplicates: ",len(self.data))



    def handle_outliers(self):

    # Step 1: Calculate quartiles
        Q1 = self.data["Age"].quantile(0.25)
        Q3 = self.data["Age"].quantile(0.75)

    # Step 2: Calculate IQR
        IQR = Q3 - Q1

    # Step 3: Calculate lower and upper limits
        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR

    # Step 4: Count outliers before handling
        outliers_before = (
            (self.data["Age"] < lower_limit) |
            (self.data["Age"] > upper_limit)
        ).sum()

    # Step 5: Cap outliers
        self.data["Age"] = self.data["Age"].clip(
            lower=lower_limit,
            upper=upper_limit
    )

    # Step 6: Display report
        print("\n" + "AGE OUTLIER HANDLING REPORT".center(50, "*"))
        print("Lower Limit:", lower_limit)
        print("Upper Limit:", upper_limit)
        print("Outliers Capped:", outliers_before)


    def validate_age(self):

        invalid_age_mask = ((self.data["Age"] < 0)|
                            (self.data["Age"] > 100))

        invalid_ages = self.data[invalid_age_mask]

        print("\n"+"age validation report".center(50,"*").upper())

        print("Invalid Age Records: ",len(invalid_ages))


        print("\n"+"First Ten Invalid Records".center(50,"*"))

        print(invalid_ages[["Customer_ID","Age"]].head(10).to_string(index=False))


    def handle_invalid_age(self):

        invalid_age_mask =   ((self.data["Age"] < 0) |
                              (self.data["Age"] > 100))



        self.data.loc[invalid_age_mask,"Age"] = float("nan")

        median_age = self.data["Age"].median()

        self.data["Age"] = self.data["Age"].fillna(median_age)

        print("\n" + "INVALID AGE HANDLING REPORT".center(50, "*"))
        print("Invalid Ages Handled:", invalid_age_mask.sum())
        print("Median Age Used:", median_age)
        print("Remaining Missing Ages:", self.data["Age"].isna().sum())


    def verify_age(self):

        print("\n" + "FINAL AGE VALIDATION".center(50, "*"))

        print("Missing Ages:", self.data["Age"].isna().sum())

        print("Negative Ages:", (self.data["Age"] < 0).sum())

        print("Ages Above 100:", (self.data["Age"] > 100).sum())

        print("Minimum Age:", self.data["Age"].min())

        print("Maximum Age:", self.data["Age"].max())


    def final_data_quality_report(self):

        print("\n"+"final data quality report".center(60,"*").upper())

        print("Dataset Shape: ",self.data.shape)

        print("\n"+"Missing Values Per Column: ")

        print(self.data.isnull().sum())

        print("\n"+"Total Missing Values In Dataset: ",self.data.isnull().sum().sum())

        print("\n"+"Total Duplicate Records: ",self.data.duplicated().sum())

        print("Total Invalid Ages: ",
              ((self.data["Age"] < 0) |
               (self.data["Age"]) > 100).sum())

        print("\n"+"Data Types: ")
        print(self.data.dtypes)


    def report_remaining_missing_values(self):

        print("\n" + "REMAINING MISSING VALUES REPORT".center(55, "*"))

        print("Missing Order Dates:",
            self.data["Order_Date"].isna().sum())

        print("Missing Ship Dates:",
            self.data["Ship_Date"].isna().sum())

        print("Invalid Order Dates Flagged:",
            self.data["Invalid_Order_Date"].sum())

        print("\nRecords Requiring Manual Review:")

        review_records = self.data[
            self.data["Order_Date"].isna() |
            self.data["Ship_Date"].isna()
        ]

        print(
            review_records[
                ["Order_ID", "Order_Date", "Ship_Date"]
            ].head(10).to_string(index=False)
        )


    def save_cleaned_data(self):
    
                output_path = "data/cleaned_retail_sales.csv"
    
                self.data.to_csv(output_path, index=False)
    
                print("\nCleaned dataset saved successfully!")
                print("File:", output_path)
                print("Final Dataset Shape:", self.data.shape)         









