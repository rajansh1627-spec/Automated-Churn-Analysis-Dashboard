import pandas as pd

print("🚀 Project Start")

# Load data
df = pd.read_csv("Customer_Churn_Analysis.csv")
print("Data Loaded")

# ------------------ Cleaning ------------------

# remove duplicates
df = df.drop_duplicates()

# handle missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Gender"] = df["Gender"].fillna("Unknown")
df["Purchase_Amount"] = df["Purchase_Amount"].fillna(0)

# remove invalid values
df = df[df["Age"] > 0]
df = df[df["Purchase_Amount"] > 0]

# convert date (IMPORTANT FIX)
df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"], errors="coerce")

# remove wrong dates
df = df.dropna(subset=["Purchase_Date"])

# create month column
df["Month"] = df["Purchase_Date"].dt.to_period("M")

print("Cleaning Done")

# ------------------ Analysis ------------------

# total revenue
total_revenue = df["Purchase_Amount"].sum()

# average revenue
avg_revenue = df["Purchase_Amount"].mean()

# churn rate
churn_rate = df["Churn"].value_counts(normalize=True) * 100

# monthly revenue
monthly_revenue = df.groupby("Month")["Purchase_Amount"].sum().reset_index()

# top countries
top_countries = df.groupby("Country")["Purchase_Amount"].sum().reset_index()
top_countries = top_countries.sort_values(by="Purchase_Amount", ascending=False)

print("Analysis Done")

# ------------------ Save files ------------------

df.to_csv("clean_data.csv", index=False)
monthly_revenue.to_csv("monthly_revenue.csv", index=False)
top_countries.to_csv("top_countries.csv", index=False)

print("Files Saved")

# ------------------ Output ------------------

print("\n RESULT")
print("Total Revenue:", total_revenue)
print("Average Revenue:", avg_revenue)

print("\n Churn Rate (%)")
print(churn_rate)

print("\n Top Countries")
print(top_countries.head())

print("\n Project Completed")