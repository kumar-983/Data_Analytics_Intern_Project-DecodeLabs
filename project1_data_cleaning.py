# DecodeLabs Data Analytics Internship
# Project 1: Data Cleaning & Preparation

import pandas as pd

# ---- Load the raw data ----
df = pd.read_excel("Dataset_for_Data_Analytics.xlsx")

print("Rows, Columns:", df.shape)

# ---- Step 1: Check for missing values ----
print("\nMissing values per column:")
print(df.isna().sum())

# CouponCode has missing values -> just means "no coupon was used"
# Fill blanks instead of deleting rows
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# ---- Step 2: Check for duplicates ----
print("\nDuplicate Order IDs:", df["OrderID"].duplicated().sum())
print("Duplicate full rows:", df.duplicated().sum())

# Remove duplicates if any exist
df = df.drop_duplicates(subset="OrderID")
df = df.drop_duplicates()

# ---- Step 3: Fix formats ----

# Dates -> YYYY-MM-DD
df["Date"] = pd.to_datetime(df["Date"]).dt.strftime("%Y-%m-%d")

# Remove extra spaces from text columns
df["Product"] = df["Product"].str.strip()
df["ShippingAddress"] = df["ShippingAddress"].str.strip()
df["PaymentMethod"] = df["PaymentMethod"].str.strip()
df["OrderStatus"] = df["OrderStatus"].str.strip()
df["ReferralSource"] = df["ReferralSource"].str.strip()
df["CouponCode"] = df["CouponCode"].str.strip()

# Round money columns to 2 decimal places
df["UnitPrice"] = df["UnitPrice"].round(2)
df["TotalPrice"] = df["TotalPrice"].round(2)

# Make IDs uppercase and clean
df["OrderID"] = df["OrderID"].str.strip().str.upper()
df["CustomerID"] = df["CustomerID"].str.strip().str.upper()
df["TrackingNumber"] = df["TrackingNumber"].str.strip().str.upper()

# ---- Step 4: Double-check TotalPrice = Quantity x UnitPrice ----
check = (df["Quantity"] * df["UnitPrice"]).round(2)
wrong_totals = (check - df["TotalPrice"]).abs() > 0.01
print("\nRows where TotalPrice doesn't match Quantity x UnitPrice:", wrong_totals.sum())

# ---- Step 5: Save the cleaned data ----
df.to_excel("cleaned_dataset.xlsx", index=False)

print("\nDone! Cleaned file saved as cleaned_dataset.xlsx")
print("Remaining missing values:", df.isna().sum().sum())
