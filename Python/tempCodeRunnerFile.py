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
plt.show()