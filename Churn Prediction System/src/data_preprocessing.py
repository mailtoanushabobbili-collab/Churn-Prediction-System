import pandas as pd

df = pd.read_csv("data/customer_churn.csv")

# Drop ID
if "customerID" in df.columns:
    df.drop("customerID", axis=1, inplace=True)

# Fix TotalCharges
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df.dropna(inplace=True)

# ONLY convert categorical columns (NOT numeric ones)
cat_cols = df.select_dtypes(include=["object"]).columns

for col in cat_cols:
    df[col] = df[col].astype("category").cat.codes

# Save cleaned data
df.to_csv("data/cleaned_data.csv", index=False)

print("Clean data fixed properly!")