import pandas as pd

# Load Dataset
df = pd.read_csv("Groceries_dataset.csv.xls")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Check dataset information
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Convert Date column to datetime format
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# Create new columns
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month_name()
df["Month_Number"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Weekday"] = df["Date"].dt.day_name()

# Rename columns
df.rename(columns={
    "Member_number": "Customer_ID",
    "itemDescription": "Product"
}, inplace=True)

# Save cleaned dataset
df.to_csv("Groceries_Cleaned.csv", index=False)

print("\nCleaning Completed Successfully!")
print("New file saved as: Groceries_Cleaned.csv")

# Display cleaned data
print("\nCleaned Dataset:")
print(df.head())