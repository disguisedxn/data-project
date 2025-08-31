import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Here is our "raw data"
data = {
    'Product': ['Apples', 'Oranges', 'Bananas', 'Grapes'],
    'Sales_in_kg': [150, 200, 320, 90]
}
df = pd.DataFrame(data)

print("--- This is our raw data in a table ---")
print(df)
print("\nNow, let's visualize it!")

# 2. Create a chart using Matplotlib
plt.figure(figsize=(8, 6))
plt.bar(df['Product'], df['Sales_in_kg'], color='skyblue')
plt.title('Weekly Sales of Fruits (Matplotlib)')
plt.xlabel('Fruit')
plt.ylabel('Sales (in kg)')
plt.show()

# 3. Create a similar chart with Seaborn
plt.figure(figsize=(8, 6))
sns.barplot(x='Product', y='Sales_in_kg', data=df, palette='viridis')
plt.title('Weekly Sales of Fruits (Seaborn)')
plt.xlabel('Fruit')
plt.ylabel('Sales (in kg)')
plt.show()