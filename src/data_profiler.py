import pandas as pd

class DataProfiler:

    def __init__(self, data):
        self.data = data

    def show_shape(self):
        print("Dataset Shape: ",self.data.shape)

    def missing_values(self):
        missing_count = self.data.isnull().sum()

        missing_percentage = (
            self.data.isnull().mean()*100
        )

        result = pd.DataFrame({
            "Missing Count":missing_count,
            "Missing Percentage":missing_percentage
        })

        print("\n"+"Missing Values Record Report".center(50,"*").upper())

        print(result)

    def duplicate_records(self):

        duplicate_records = self.data.duplicated().sum()

        duplicate_record_percentage = (
            self.data.duplicated().mean()*100
        )

        result = pd.DataFrame({
            "Duplicate Count":[duplicate_records],
            "Duplicate Percenatge":[duplicate_record_percentage]
        })

        print("\n"+"Duplicate Record Report".center(50,"*").upper())

        print(result.to_string(index=False))

    def data_types(self):

            result = pd.DataFrame({
                "Column Name":self.data.columns,
                "Data Type":self.data.dtypes.astype(str).values
            })

            print("\n"+"Data Types Recort Report".center(50,"*").upper())
            print(result.to_string(index=False))

    def outlier_detection(self):
         Q1 = self.data["Age"].quantile(0.25)
         Q3 = self.data["Age"].quantile(0.75)
         IQR = Q3-Q1
         lower_boundary = Q1-1.5*(IQR)
         upper_boundary = Q3+1.5*(IQR)

         outliers = self.data[(self.data["Age"]<lower_boundary)|
                              (self.data["Age"]>upper_boundary)]

         outlier_count = len(outliers)

         print("\n"+"outliers detection report".center(50,"*").upper())
         print("Lower Boundary: ",lower_boundary)
         print("Upper Boundary: ",upper_boundary)
         print("Total Outliers: ",outlier_count)
         

