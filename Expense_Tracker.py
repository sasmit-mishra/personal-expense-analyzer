
import pandas as pd
import matplotlib.pyplot as plt

# Load the expense dataset
df = pd.read_csv("expenses.csv")


# --------------------------------
# 1. DATASET EXPLORATION
# --------------------------------

# Display basic information about the dataset
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)

# Check missing values, duplicates and unique values
print(df.notnull().sum())
print(df.isnull())
print(df.duplicated())
print(df.nunique())


# --------------------------------
# 2. BASIC EXPENSE ANALYSIS
# --------------------------------

# Calculate overall expense statistics
print(df["Amount"].sum())
print(df["Amount"].mean())
print(df["Amount"].max())
print(df["Amount"].min())


# --------------------------------
# 3. PAYMENT MODE ANALYSIS
# --------------------------------

# Calculate total expenditure for each payment mode
r = df["Amount"].groupby(df["Payment_Mode"]).sum()
print(r)

# Identify the payment mode with the highest expenditure
print(r.idxmax())


# --------------------------------
# 4. CATEGORY-WISE EXPENSE ANALYSIS
# --------------------------------

# Calculate total expenditure for each category
print(df["Amount"].groupby(df["Category"]).sum())

# Find the category with the highest total expenditure
print(df["Amount"].groupby(df["Category"]).sum().idxmax())


# --------------------------------
# 5. CATEGORY-WISE BAR CHART
# --------------------------------

# Store category-wise expense totals
result = df["Amount"].groupby(df["Category"]).sum()

# Visualize expenses using a bar chart
plt.bar(result.index, result)
plt.xlabel("Category")
plt.ylabel("Amount")
plt.grid()
plt.title("Category-wise Expenses")
plt.show()


# --------------------------------
# 6. PAYMENT MODE PIE CHART
# --------------------------------

# Visualize the percentage of expenditure by payment mode
plt.pie(
    r,
    explode=(0.01, 0.01, 0.01),
    labels=r.index,
    autopct="%1.1f%%"
)
plt.title("Expense by Payment Mode")
plt.show()


# --------------------------------
# 7. DAILY EXPENSE VISUALIZATION
# --------------------------------

# Visualize individual expenses against their dates
plt.plot(df["Date"], df["Amount"])
plt.xlabel("Date")
plt.ylabel("Amount")
plt.title("Expense per Day")
plt.xticks(rotation=90)
plt.grid()
plt.show()
