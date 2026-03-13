#program to recommend the most purchased item in a supermarket based on spreadsheet data.
#recommendations are based on the frequency of purchases for each item & to appear using print statements.
import pandas as pd
#create a sample dataframe to simulate the spreadsheet data
data = {
    'Item': ['Apple', 'Banana', 'Orange', 'Apple', 'Banana', 'Apple'],
    'Quantity': [5, 3, 2, 2, 4, 1]
}
df = pd.DataFrame(data)
#calculate the total quantity purchased for each item
item_counts = df.groupby('Item')['Quantity'].sum()
#find the most purchased item
most_purchased_item = item_counts.idxmax()
most_purchased_quantity = item_counts.max()
#recommend the most purchased item
print(f"The most purchased item is: {most_purchased_item} with a total quantity of {most_purchased_quantity}.")
