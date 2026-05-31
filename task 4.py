import pandas as pd

df = pd.read_csv("C:/Users/ADMIN/Downloads/titanic.csv")

print("REAL WORLD DATA PROJECT")
print("----------------------")

print("Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nAverage Age:")
print(df['Age'].mean())

print("\nPassenger Class Distribution:")
print(df['Pclass'].value_counts())

print("\nGender Distribution:")
print(df['Sex'].value_counts())

print("\nSurvival Distribution:")
print(df['Survived'].value_counts())

print("\nProject Completed Successfully!")
