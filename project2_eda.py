# DecodeLabs Data Analytics Internship
# Project 2: Exploratory Data Analysis (EDA)
# Charts styled with seaborn (same charts used in the report)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# ---- Load the cleaned data ----
df = pd.read_excel("cleaned_dataset.xlsx", parse_dates=["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# ---- Step 1: Basic statistics (mean, median, count) ----

print("Quantity - mean:", df["Quantity"].mean())
print("Quantity - median:", df["Quantity"].median())
print("Quantity - count:", df["Quantity"].count())

print("UnitPrice - mean:", df["UnitPrice"].mean())
print("UnitPrice - median:", df["UnitPrice"].median())
print("UnitPrice - count:", df["UnitPrice"].count())

print("TotalPrice - mean:", df["TotalPrice"].mean())
print("TotalPrice - median:", df["TotalPrice"].median())
print("TotalPrice - count:", df["TotalPrice"].count())

# ---- Step 2: Find outliers in TotalPrice ----
# A simple rule: anything more than 3x the average is an outlier

average_price = df["TotalPrice"].mean()
limit = average_price * 3

outliers = df[df["TotalPrice"] > limit]
print("\nNumber of outlier orders (TotalPrice > 3x average):", len(outliers))

# ---- Step 3: Revenue by product ----

revenue_by_product = df.groupby("Product")["TotalPrice"].sum()
revenue_by_product = revenue_by_product.sort_values(ascending=False)
print("\nRevenue by product:")
print(revenue_by_product)

# ---- Step 4: Orders by status ----

status_counts = df["OrderStatus"].value_counts()
print("\nOrders by status:")
print(status_counts)

# ---- Step 5: Monthly revenue ----

monthly_revenue = df.groupby("Month")["TotalPrice"].sum()

# ---- Step 6: Correlation between numeric columns ----

corr = df[["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]].corr()
print("\nCorrelation matrix:")
print(corr)


# ---- CHARTS (seaborn styled) ----

# Chart 1: Monthly revenue trend
plt.figure(figsize=(9, 4))
sns.lineplot(x=monthly_revenue.index, y=monthly_revenue.values, marker="o", color="#2f6f4f")
plt.title("Monthly Revenue Trend")
plt.ylabel("Total Revenue ($)")
plt.xlabel("Month")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("charts/chart_monthly_trend.png", dpi=150)
plt.show()

# Chart 2: Boxplot of TotalPrice (shows outliers)
plt.figure(figsize=(6, 4.5))
sns.boxplot(y=df["TotalPrice"], color="#a8d5ba")
plt.title("Order Value Distribution & Outliers")
plt.ylabel("Total Price ($)")
plt.tight_layout()
plt.savefig("charts/chart_boxplot.png", dpi=150)
plt.show()

# Chart 3: Revenue by product
plt.figure(figsize=(8, 4.5))
sns.barplot(x=revenue_by_product.values, y=revenue_by_product.index, color="#2f6f4f")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("charts/chart_by_product.png", dpi=150)
plt.show()

# Chart 4: Correlation heatmap
plt.figure(figsize=(5.5, 5))
sns.heatmap(corr, annot=True, cmap="RdBu_r", vmin=-1, vmax=1)
plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig("charts/chart_correlation.png", dpi=150)
plt.show()

# Chart 5: Unit price distribution
plt.figure(figsize=(7, 4.2))
sns.histplot(df["UnitPrice"], bins=30, color="#4a90a4")
plt.title("Unit Price Distribution")
plt.xlabel("Unit Price ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/chart_unitprice_hist.png", dpi=150)
plt.show()

# Chart 6: Order status counts
plt.figure(figsize=(7, 4.2))
sns.barplot(x=status_counts.index, y=status_counts.values, color="#e08e45")
plt.title("Order Count by Status")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/chart_status.png", dpi=150)
plt.show()

print("\nDone! Charts saved: chart_monthly_trend.png, chart_boxplot.png, "
      "chart_by_product.png, chart_correlation.png, chart_unitprice_hist.png, chart_status.png")
