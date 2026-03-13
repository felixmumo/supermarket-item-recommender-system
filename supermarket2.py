# Item recommender based on purchase frequency in a supermarket
# People who bought item A also bought item B

import pandas as pd
from itertools import combinations
from openpyxl import Workbook

# Create a workbook
wb = Workbook()
ws = wb.active

# Add header
ws.append(['Customer', 'Item1', 'Item2', 'Item3'])

# Sample purchase data
ws.append(['Customer1', 'Apple', 'Banana', 'Orange'])
ws.append(['Customer2', 'Apple', 'Grapes', 'Mango'])
ws.append(['Customer3', 'Banana', 'Orange', 'Grapes'])
ws.append(['Customer4', 'Apple', 'Banana', 'Grapes'])
ws.append(['Customer5', 'Mango', 'Orange', 'Grapes'])
ws.append(['Customer6', 'Apple', 'Banana', 'Mango'])

# Save file
wb.save('supermarket_data.xlsx')

# Load Excel data into pandas
df = pd.read_excel('supermarket_data.xlsx')

# Store item combinations
item_combinations = []

# Generate pair combinations for each customer
for index, row in df.iterrows():
    items = [row['Item1'], row['Item2'], row['Item3']]
    
    for combo in combinations(items, 2):
        item_combinations.append(combo)

# Convert combinations into DataFrame
combination_counts = pd.DataFrame(item_combinations, columns=['Item_A', 'Item_B'])

# Count frequency
combination_counts = (
    combination_counts
    .value_counts()
    .reset_index(name='Count')
)

# Sort by most frequent
most_common_combinations = combination_counts.sort_values(by='Count', ascending=False)

print("Most common item combinations:\n")
print(most_common_combinations)