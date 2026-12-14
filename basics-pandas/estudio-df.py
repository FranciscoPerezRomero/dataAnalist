import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
print('\nAnalisis y estructura de base de datos')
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

#*Extracción de datos faltantes
missing_data = dataFrame.isnull()
print(f'\nNumero de datos faltantes: \n{missing_data.sum()}')

#*Limpieza de todas las filas con al menos un valor faltante
clean_df = dataFrame.dropna()
print(f'\nVerificación de datos faltantes:\n{clean_df.isnull().sum()}')

#*Limpieza de columnas con al menos un valor faltante
clean_df = dataFrame.dropna(axis=1)
print(f'\nVerificación de datos faltantes:\n{clean_df.isnull().sum()}')

#*Limpieza de solo las filas en las que todos los valores son nulos
clean_df = dataFrame.dropna(how='all')
