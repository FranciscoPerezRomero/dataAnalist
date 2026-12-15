import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
#* Se crea una nueva columna usando la información de columnas ya existentes
dataFrame['TotalPrice'] = dataFrame['Quantity'] * dataFrame['UnitPrice']
print(dataFrame.head())
#* Se pueden crear columnas con información según una condición
dataFrame['HighPrice'] = dataFrame['TotalPrice'] < 20
print(dataFrame['HighPrice'].head())
#* Aplicación de una operación a una columna con lambda
dataFrame['DiscountPrice'] = dataFrame['UnitPrice'].apply(lambda x : x * 0.9)
print(dataFrame.head())
#* Se pueden combinar los principios para tener una función y crear nuevas columnas
def categorize_price(price):
    if price > 50:
        return 'High'
    elif price < 20 and price > 10:
        return 'Medium'
    else:
        return 'Low'
dataFrame['PriceCategorie'] = dataFrame['UnitPrice'].apply(categorize_price)
print(dataFrame.head())