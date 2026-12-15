import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
print('\nAnalisis y estructura de base de datos')
#* Tipo de dato de cada columna
print(dataFrame.info())
#* Nombres de las columnas
columns_name = dataFrame.columns
print(columns_name)
#* Numero de filas y columnas
num_rows, num_colums = dataFrame.shape
print(f'\nNumero de filas: {num_rows} \nNumero de columnas: {num_colums}')
#* Otra manera en al que se puede explorar el como se guardan los datos es
print(f'\n{dataFrame.head()}')
#* Resumen estadistico del df
print(f'\nAnalisis estadistico\n{dataFrame.describe()}')

#*Se pueden extraer pedazos de información
print(f'\n{dataFrame.iloc[6:8]}')

#*Extracción de filas
print(f'\n{dataFrame.loc[2]}')

#*Extracción de celdas especificas con loc
print(f'\n{dataFrame.loc[:,['Quantity','UnitPrice']]}')
