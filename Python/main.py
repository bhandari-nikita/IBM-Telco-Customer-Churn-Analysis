from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Save visualization outputs
output_dir = Path(__file__).resolve().parent.parent / "Visualizations" / "Python_Charts"
output_dir.mkdir(parents=True, exist_ok=True)

# Load the dataset
df = pd.read_csv("Data/Telco-Customer-Churn.csv")

# Display first 5 rows
print(df.head())

# Display dataset dimensions
print(df.shape)

# Display column names
print(df.columns)

# Display dataset information
df.info()

# Display statistical summary
print(df.describe())

# Check data types
print(df.dtypes)

# Check missing values
print(df.isnull().sum())

# Check unique values in Churn
print(df["Churn"].unique())

# Count customers in each churn category
print(df["Churn"].value_counts())

# Check unique contract types
print(df["Contract"].unique())

# Investigate TotalCharges
print(df["TotalCharges"].head(20))

# Find empty string or spaces in Total Charges
print(df["TotalCharges"].str.strip().eq("").sum())

# Identify empty TotalCharges records
empty_mask = df["TotalCharges"].str.strip().eq("")

# Display the affected customers
print(df.loc[empty_mask, [
    "customerID",
    "tenure",
    "MonthlyCharges",
    "TotalCharges",
    "Churn"
]])

# Count affected records
print("Empty TotalCharges:", empty_mask.sum())

# Check their tenure 
print(df.loc[empty_mask, "tenure"].value_counts())

# Let's correct TotalCharges
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"].str.strip(),
    errors="coerce"
)

print(df["TotalCharges"].dtype)
print(df["TotalCharges"].isnull().sum())

# Now replace only the missing values belonging to zero-tenure customers
df.loc[
    df["TotalCharges"].isnull() & (df["tenure"] == 0),
    "TotalCharges"
] = 0

print(df["TotalCharges"].dtype)
print(df["TotalCharges"].isnull().sum())
print(df.loc[df["tenure"] == 0, ["tenure", "MonthlyCharges", "TotalCharges"]])

# Which customers are leaving the company, and what characteristics are associated with their decision to leave?
df["Churn_Binary"] = df["Churn"].map({
    "Yes": 1,
    "No": 0
})

# Calculate churn rate by contract
contract_churn = df.groupby("Contract")["Churn_Binary"].mean() * 100
print(contract_churn)

'''
Are newer customers more likely to leave than long-term customers?

We have a column called tenure, which tells us how many months a customer has stayed with the company.

We'll divide customers into three groups:
- New customers: 0–12 months
- Medium-term customers: 13–48 months
- Long-term customers: 49–72 months
'''

# Define tenure groups
tenure_bins = [-1, 12, 24, 48, 72]

# Define group names
tenure_labels = [
    'New',
    'Developing',
    'Established',
    'Long Term'
]

# Create a new column containing tenure group
df['Tenure_Group'] = pd.cut(
    df['tenure'],
    bins=tenure_bins,
    labels=tenure_labels
)

# Display tenure group counts
print(df['Tenure_Group'].value_counts().sort_index())

# Calculate churn rate by tenure group
tenure_churn = df.groupby(
    'Tenure_Group',
    observed = True
)['Churn_Binary'].mean() * 100

# Display the results
print(tenure_churn)


# Does the payment method have any relationship with customer churn?
# Count customers by payment method
print(df['PaymentMethod'].value_counts())

# Calculate churn rate by payment method
payment_churn = df.groupby (
    'PaymentMethod'
)['Churn_Binary'].mean() * 100

# Display the results
print(payment_churn.sort_values(ascending=False))


# Are customers using different Internet services experiencing different churn rates?
# Count customers by internet service
print(df['InternetService'].value_counts())

# Calculate churn rate by internet service
internet_churn = df.groupby(
    'InternetService'
)['Churn_Binary'].mean() * 100

# Display results from highest to lowest
print(internet_churn.sort_values(ascending=False))


# Calculate churn rate by technical support
support_churn = df.groupby(
    'TechSupport'
)['Churn_Binary'].mean() * 100

# Display results from highest to lowest
print(support_churn.sort_values(ascending=False))

# Calculate churn rate by online security
security_churn = df.groupby(
    'OnlineSecurity'
)['Churn_Binary'].mean() * 100

# Display results from highest to lowest
print(security_churn.sort_values(ascending=False))

# Are customers who have both a month-to-month contract and short tenure particularly likely to leave?
contract_tenure_churn = df.groupby(
    ['Contract', 'Tenure_Group'],
    observed=True
)['Churn_Binary'].mean() * 100

print(contract_tenure_churn)

# Calculate segment sizes and actual churn counts
segment_analysis = df.groupby(
    ['Contract', 'Tenure_Group'],
    observed=True
).agg(
    Total_Customers=('customerID', 'count'),
    Churned_Customers=('Churn_Binary', 'sum'),
    Churn_Rate=('Churn_Binary', 'mean')
)

segment_analysis['Churn_Rate'] = (
    segment_analysis['Churn_Rate'] * 100
)

print(segment_analysis.sort_values(
    'Churned_Customers',
    ascending=False
))

# VISUALIZATIONS
# Overall Customer Churn Distribution
churn_counts = df['Churn'].value_counts()

plt.figure(figsize=(7, 5))

bars = plt.bar(
    churn_counts.index,
    churn_counts.values
)

plt.title('Overall Customer Churn Distribution')
plt.xlabel('Customer Churn')
plt.ylabel('Number of Customers')

# Display exact values above each bar
plt.bar_label(bars, padding=3)

plt.tight_layout() #means it will automatically adjust the spacing of the plot elements to make sure everything fits nicely within the figure area without overlapping or being cut off. It helps improve the overall appearance and readability of the plot.
plt.savefig(output_dir / "01_overall_customer_churn.png", dpi=300, bbox_inches="tight")
plt.show()

# Churn Rate by Contract Type
contract_churn = (
    df.groupby('Contract')['Churn_Binary'].mean() * 100
)

plt.figure(figsize=(8,5))

bars = plt.bar(
    contract_churn.index,
    contract_churn.values
)

plt.title('Customer Churn Rate by Contract Type')
plt.xlabel('Contract Type')
plt.ylabel('Churn Rate (%)')

plt.ylim(0,50) #means the y-axis will be limited to a range from 0 to 50, which helps focus on the relevant range of churn rates and makes it easier to compare the values across different contract types.

plt.bar_label(bars, fmt='%.1f%%', padding=3) #fmt='%.1f%%' formats the labels to display one decimal place followed by a percentage sign, and padding=3 adds a small space between the top of the bar and the label for better readability and bars means it will display the exact churn rate values above each bar in the bar chart.

plt.tight_layout()
plt.savefig(output_dir / "02_churn_by_contract.png", dpi=300, bbox_inches="tight")
plt.show()

# Visualization 3: Churn Rate by Internet Service Type
internet_churn = df.groupby('InternetService')['Churn_Binary'].mean() * 100

plt.figure(figsize=(8,5))

bars = plt.bar(
    internet_churn.index,
    internet_churn.values
)

plt.title('Churn Rate by Internet Service')
plt.xlabel('Internet Service')
plt.ylabel('Churn Rate (%)')

plt.bar_label(bars, fmt='%.2f%%', padding=3)

plt.tight_layout()
plt.savefig(output_dir / "03_churn_by_internet_service.png", dpi=300, bbox_inches="tight")
plt.show()


# Visualization 4: Churn Rate by Payment Method
payment_churn = df.groupby('PaymentMethod')['Churn_Binary'].mean() * 100

plt.figure(figsize=(9, 5))

bars = plt.bar(payment_churn.index, payment_churn.values)

plt.title('Churn Rate by Payment Method')
plt.xlabel('Payment Method')
plt.ylabel('Churn Rate (%)')

plt.xticks(rotation=15)
plt.bar_label(bars, fmt='%.2f%%', padding=3)

plt.tight_layout()
plt.savefig(output_dir / "04_churn_by_payment_method.png", dpi=300, bbox_inches="tight")    
plt.show()


# Visualization 5: Churn Rate by TechSupport
support_churn = df.groupby('TechSupport')['Churn_Binary'].mean() * 100

plt.figure(figsize=(8, 5))

bars = plt.bar(support_churn.index, support_churn.values)

plt.title('Churn Rate by TechSupport')
plt.xlabel('Technical Support')
plt.ylabel('Churn Rate (%)')

plt.bar_label(bars, fmt='%.2f%%', padding=3)

plt.tight_layout()
plt.savefig(output_dir / "05_churn_by_techsupport.png", dpi=300, bbox_inches="tight")
plt.show()


# Visualization 6: Churn Rate by OnlineSecurity
security_churn = df.groupby('OnlineSecurity')['Churn_Binary'].mean() * 100

plt.figure(figsize=(8, 5))

bars = plt.bar(security_churn.index, security_churn.values)

plt.title('Churn Rate by OnlineSecurity')
plt.xlabel('Online Security')
plt.ylabel('Churn Rate (%)')

plt.bar_label(bars, fmt='%.2f%%', padding=3)

plt.tight_layout()
plt.savefig(output_dir / "06_churn_by_onlinesecurity.png", dpi=300, bbox_inches="tight")
plt.show()


# Visualization 7: Churn Rate by Contract and Tenure
combined_churn = df.groupby(
    ['Tenure_Group', 'Contract'],
    observed=False # means it will include all combinations of tenure groups and contract types in the resulting DataFrame, even if some combinations do not have any customers. This ensures that the analysis considers all possible segments, providing a complete view of churn rates across different customer groups.
)['Churn_Binary'].mean().unstack() * 100

combined_churn = combined_churn.reindex(
    ['New', 'Developing', 'Established', 'Long Term']
)

combined_churn.plot(
    kind='bar',
    figsize=(10, 6)
)

plt.title('Churn Rate by Contract Type and Tenure')
plt.xlabel('Customer Tenure Group')
plt.ylabel('Churn Rate (%)')

plt.xticks(rotation=0) # means it will set the rotation of the x-axis tick labels to 0 degrees, which means the labels will be displayed horizontally. This can improve readability, especially when the labels are short and do not overlap with each other.
plt.legend(title='Contract Type') # means it will add a title to the legend of the plot, which helps clarify what the different colors or patterns in the legend represent, making it easier for viewers to understand the data being presented.
plt.tight_layout() # means it will automatically adjust the spacing of the plot elements to make sure everything fits nicely within the figure area without overlapping or being cut off. It helps improve the overall appearance and readability of the plot.
plt.savefig(output_dir / "07_churn_by_contract_and_tenure.png", dpi=300, bbox_inches="tight")
plt.show()
'''
.unstack(): Converts contract types into separate columns.
.reindex(): Ensures tenure groups appear in the correct order.
.plot(kind='bar'): Creates a grouped bar chart.
'''

# print(df.columns.tolist())


# SQL QUERIES
# Export cleaned dataset to SQLite database
'''
import sqlite3
conn = sqlite3.connect('customer_churn.db')
df.to_sql('customers', conn, if_exists='replace', index=False) # here to_sql() method is used to write the DataFrame df to a SQL database. The first argument 'customers' specifies the name of the table in the database where the data will be stored. The second argument conn is the connection object that represents the database connection. The if_exists='replace' parameter indicates that if a table named 'customers' already exists in the database, it should be replaced with the new data from the DataFrame. The index=False parameter specifies that the DataFrame's index should not be written as a separate column in the SQL table.
print("Dataset successfully exported to SQLite!")
conn.close()
'''

# Export cleaned dataset for Power BI
'''
df.to_csv('customer_churn_cleaned.csv', index=False, encoding='utf-8-sig') # here to_csv() method is used to write the DataFrame df to a CSV file. The first argument 'customer_churn_cleaned.csv' specifies the name of the output CSV file. The index=False parameter indicates that the DataFrame's index should not be written to the CSV file, meaning only the data columns will be included. The encoding='utf-8-sig' parameter specifies the character encoding for the output file, ensuring compatibility with applications like Power BI that may require a specific encoding format.
print("Cleaned dataset successfully exported to CSV for Power BI!")
'''