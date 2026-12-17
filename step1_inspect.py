import pandas as pd

# Read practice dataset
df = pd.read_csv("practice-data.csv")

# Display first 5 records
print("First 5 Records:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display sensor types
print("\nSensor Types:")
print(df["sensor"].unique())

# Display status types
print("\nStatus Types:")
print(df["status"].unique())

# Basic statistics analysis
print("\nStatistical Summary:")
print(df.describe())

# Count sensor readings
print("\nSensor Readings Count:")
print(df["sensor"].value_counts())

# Count status readings
print("\nStatus Readings Count:")
print(df["status"].value_counts())