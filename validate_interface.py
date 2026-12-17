import pandas as pd
from pathlib import Path

#Read interface specification
df = pd.read_csv("interface_spec.csv")
print("Interface Specification:")
print(df)

# Validate required columns
required_columns = ["sensor_name", "unit", "data_type", "min_value", "max_value", "description"]

errors = []
for col in required_columns:
    if col not in df.columns:
        errors.append(f"Missing required column: {col}")

# Check missing values
if df.isnull().any().any():
    errors.append("Missing values found in the interface specification.")

# Check duplication sensor names
if df["sensor_name"].duplicated().any():
    errors.append("Duplicate sensor names found")

# check valid ranges
if (df["min_value"] >= df["max_value"]).any():
    errors.append("Invalid minimum/maximum range")

# Display result
if errors:
    print("\nValidation Failed:")
    for error in errors:
        print(error)
else:
    print("\nAll interface checks passed!")

# Save validation result
Path("outputs").mkdir(exist_ok=True)
with open("outputs/interface_validation.txt", "w") as f:
    f.write("\n".join(errors) if errors else "All interface checks passed!")

print("\nReport saved in outputs folder.")