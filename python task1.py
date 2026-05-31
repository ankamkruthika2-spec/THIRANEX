import pandas as pd

# Load dataset
df = pd.read_csv("C:/Users/ADMIN/Downloads/gender_submission.csv")

# First 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Number of rows and columns
print("\nShape of Dataset:")
print(df.shape)

# Basic statistics
print("\nStatistics:")
print(df.describe())

print("\nTask Completed Successfully!")
