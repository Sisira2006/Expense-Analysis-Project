import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("expenses.csv")

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing amounts using category median
df["Amount"] = df.groupby("Category")["Amount"].transform(
	lambda x: x.fillna(x.median())
)

# Fill any remaining missing values
df["Amount"] = df["Amount"].fillna(0)

# Remove negative expenses
df = df[df["Amount"] >= 0]

# Save cleaned dataset
df.to_csv("clean.csv", index=False)

print("\nCleaned Dataset:")
print(df)

# Calculate category-wise totals
category_totals = df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Expense Totals:")
print(category_totals)

# NumPy analysis
amounts = df["Amount"].to_numpy()

print("\nTotal Expense:", np.sum(amounts))
print("Average Expense:", np.mean(amounts))
print("Maximum Expense:", np.max(amounts))
print("Minimum Expense:", np.min(amounts))

# Create bar chart
plt.figure(figsize=(8, 5))
category_totals.plot(kind="bar")

plt.title("Category-wise Expense Analysis")
plt.xlabel("Expense Category")
plt.ylabel("Total Amount")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("category_expenses.png")
plt.show()

print("\nAnalysis completed successfully!")
