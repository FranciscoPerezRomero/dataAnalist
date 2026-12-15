import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
#* Se puede cambiar el tipo una columna
print('Después del cambio')
print(dataFrame.info())
dataFrame['InvoiceDate'] = pd.to_datetime(dataFrame['InvoiceDate'])
print('Después del cambio')
print(dataFrame.info())