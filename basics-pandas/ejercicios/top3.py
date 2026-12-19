import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
print(dataFrame)
#* Sacamos totales
country_sells = dataFrame.groupby('Country')['Quantity'].sum()
#* Países con menos ventas
print(f'TOP 3 países con menos ventas\n{country_sells.sort_values().head(3)}')
#* Países con mejores ventas
print(f'TOP 3 países con más ventas\n{country_sells.sort_values(ascending=False).head(3)}')