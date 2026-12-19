import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
dataFrame['InvoiceDate'] = pd.to_datetime(dataFrame['InvoiceDate'])
#* Se filtra especificamente por la venta de un país
uk_sales = dataFrame[dataFrame['Country'] == ('United Kingdom')]
print(uk_sales)
#* Se filtra según la cantidad de items que se compraron en esa venta (Restricción)
high_item_sales_uk = uk_sales[uk_sales['Quantity'] > 10]
print(high_item_sales_uk)

#? Se pueden escribir las dos consultas juntas, esto puede ser bueno o malo dependiendo la longitud
#* El resultado es el mismo que la consulta superior pero en un solo renglon ahorrandonos una consulta
uk_high_items_sales = dataFrame[(dataFrame['Country'] == ('United Kingdom')) & (dataFrame['Quantity'] > 10)]
print(f'Consulta doble\n{uk_high_items_sales.sort_values(by='Quantity')}')

#* Filtro por fecha
sales_2010 = dataFrame[dataFrame['InvoiceDate'].dt.year == 2010]
print(sales_2010)