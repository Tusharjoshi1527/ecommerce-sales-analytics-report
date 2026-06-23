import pandas as pd 

df=pd.read_csv("../dataset/cleaned.csv",
parse_dates=["Order Date","Ship Date"]
)

print("Total revenue:",df["Sales"].sum())
print("Category:",df.groupby("Category")["Sales"].sum().sort_values(ascending=False))
print("Region:",df.groupby("Region")["Sales"].sum().sort_values(ascending=False))
print("Top 10 customer:",df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(10))
print("Highest Sales:",df["Sales"].max())
print("Average Sales:",df["Sales"].mean())

monthly_sales=(df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum())
print("\n  Monthly Sales Trend")
print(monthly_sales)

print("Top Product Name:",df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10))