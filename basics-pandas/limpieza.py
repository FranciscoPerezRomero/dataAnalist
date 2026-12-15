import pandas as pd
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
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