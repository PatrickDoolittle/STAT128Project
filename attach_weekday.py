import pandas as pd

# Load the pizza counts
df = pd.read_csv('daily_pizza_counts_all_months.csv')

# Convert Date to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Add Weekday column
df['Weekday'] = df['Date'].dt.day_name()

# Save with _weekday suffix
df.to_csv('daily_pizza_counts_all_months_weekday.csv', index=False)

print("✅ Added weekday column!")
print(df.head(10))