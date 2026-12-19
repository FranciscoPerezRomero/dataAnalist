import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
#* Se crea una pivot table
pivot_table = pd.pivot_table(dataFrame, values = 'Quantity', index = 'Country', columns='StockCode', aggfunc='sum')
print(pivot_table)
print(pivot_table.stack())