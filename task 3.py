import pandas as pd

# Load Dataset
df = pd.read_csv("C:/Users/ADMIN/Downloads/titanic.csv")

print("===== TITANIC DATASET EDA =====")

# Basic Information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\nSurvival Count:")
print(df['Survived'].value_counts())

print("\nPassenger Class Count:")
print(df['Pclass'].value_counts())

print("\nGender Count:")
print(df['Sex'].value_counts())

print("\nAverage Age:")
print(df['Age'].mean())

print("\nEDA Completed Successfully!")
