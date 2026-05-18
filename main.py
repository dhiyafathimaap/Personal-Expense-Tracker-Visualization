# ==========================================
# Personal Expense Tracker with Visualization
# ==========================================

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folders if not exist
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# ==========================================
# STEP 1: CREATE SYNTHETIC DATASET
# ==========================================

expense_data = {
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-05", "2026-01-08", "2026-02-01",
        "2026-02-03", "2026-02-10", "2026-03-01",
        "2026-03-05", "2026-03-12", "2026-03-18"
    ],

    "Category": [
        "Food", "Transport", "Shopping",
        "Bills", "Entertainment", "Food",
        "Transport", "Shopping", "Bills",
        "Food", "Entertainment", "Shopping"
    ],

    "Amount": [
        250, 120, 1500,
        2000, 800, 300,
        100, 2200, 1800,
        450, 900, 3000
    ],

    "Payment_Method": [
        "UPI", "Cash", "Card",
        "UPI", "Card", "Cash",
        "UPI", "Card", "UPI",
        "Cash", "Card", "UPI"
    ],

    "Description": [
        "Lunch", "Bus Fare", "Clothes",
        "Electricity Bill", "Movie",
        "Dinner", "Auto Fare", "Mobile Purchase",
        "Internet Bill", "Groceries",
        "Concert", "Shopping Mall"
    ]
}

# Convert dictionary to DataFrame
df = pd.DataFrame(expense_data)

# Save CSV file
df.to_csv("data/expense_data.csv", index=False)

print("Expense dataset created successfully!")

# ==========================================
# STEP 2: LOAD DATA
# ==========================================

df = pd.read_csv("data/expense_data.csv")

print("\nDataset Loaded Successfully!")
print(df.head())

# ==========================================
# STEP 3: DATA CLEANING
# ==========================================

# Convert Date column into datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Remove missing values
df.dropna(inplace=True)

# Create Month column
df['Month'] = df['Date'].dt.strftime('%Y-%m')

print("\nData Cleaning Completed!")

# ==========================================
# STEP 4: CATEGORY-WISE ANALYSIS
# ==========================================

category_expense = df.groupby("Category")["Amount"].sum()

print("\nCategory-wise Expense:")
print(category_expense)

# Find highest spending category
highest_category = category_expense.idxmax()

print(f"\nHighest Spending Category: {highest_category}")

# ==========================================
# STEP 5: MONTHLY ANALYSIS
# ==========================================

monthly_expense = df.groupby("Month")["Amount"].sum()

print("\nMonthly Expense:")
print(monthly_expense)

# ==========================================
# STEP 6: PAYMENT METHOD ANALYSIS
# ==========================================

payment_analysis = df.groupby("Payment_Method")["Amount"].sum()

print("\nPayment Method Analysis:")
print(payment_analysis)

# ==========================================
# STEP 7: AVERAGE DAILY SPENDING
# ==========================================

average_spending = df["Amount"].mean()

print(f"\nAverage Spending: ₹{average_spending:.2f}")

# ==========================================
# STEP 8: VISUALIZATION
# ==========================================

sns.set(style="whitegrid")

# ------------------------------------------
# Category-wise Bar Chart
# ------------------------------------------

plt.figure(figsize=(8, 5))

category_expense.plot(kind='bar')

plt.title("Category-wise Expense")
plt.xlabel("Category")
plt.ylabel("Amount")

plt.tight_layout()

plt.savefig("outputs/category_expense_bar_chart.png")

plt.show()

# ------------------------------------------
# Monthly Expense Line Chart
# ------------------------------------------

plt.figure(figsize=(8, 5))

monthly_expense.plot(marker='o')

plt.title("Monthly Expense Trend")
plt.xlabel("Month")
plt.ylabel("Expense")

plt.tight_layout()

plt.savefig("outputs/monthly_expense_trend.png")

plt.show()

# ------------------------------------------
# Payment Method Pie Chart
# ------------------------------------------

plt.figure(figsize=(7, 7))

payment_analysis.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Payment Method Distribution")

plt.ylabel("")

plt.tight_layout()

plt.savefig("outputs/payment_method_pie_chart.png")

plt.show()

# ------------------------------------------
# Daily Spending Trend
# ------------------------------------------

daily_expense = df.groupby("Date")["Amount"].sum()

plt.figure(figsize=(10, 5))

daily_expense.plot(marker='o')

plt.title("Daily Spending Trend")
plt.xlabel("Date")
plt.ylabel("Amount")

plt.tight_layout()

plt.savefig("outputs/daily_spending_trend.png")

plt.show()

# ==========================================
# STEP 9: REPORT GENERATION
# ==========================================

summary = {
    "Total Expense": [df["Amount"].sum()],
    "Average Spending": [average_spending],
    "Highest Category": [highest_category]
}

summary_df = pd.DataFrame(summary)

summary_df.to_csv(
    "reports/expense_summary_report.csv",
    index=False
)

print("\nSummary Report Generated!")

print("\nProject Executed Successfully!")