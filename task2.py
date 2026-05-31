import pandas as pd

# Load dataset
df = pd.read_csv("C:/Users/ADMIN/Downloads/titanic.csv")

# Basic Analysis
total = len(df)
survived = df['Survived'].sum()
not_survived = total - survived

survival_rate = (survived / total) * 100

print("TITANIC DATA ANALYSIS")
print("----------------------")
print("Total Passengers:", total)
print("Survived:", survived)
print("Not Survived:", not_survived)
print("Survival Rate:", round(survival_rate, 2), "%")

# Simple Prediction
if survival_rate > 50:
    print("Prediction: Most passengers survived")
else:
    print("Prediction: Most passengers did not survive")
