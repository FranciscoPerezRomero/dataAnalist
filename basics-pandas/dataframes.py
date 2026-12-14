import pandas as pd
import numpy as np
data = np.array([[1,2,3],[4,5,6],[7,8,9]])
#* Creación de dataframes con información
data_frame = pd.DataFrame(data, columns=['A','B','C'])
print(data_frame)

#* Creación de un DF desde un diccionario
data = [{'ID':1,
         'Name': 'Juan',
         'Age': 32}]
df_dict = pd.DataFrame(data)
print(df_dict)

#* Creación de un DF desde un diccionario donde las keys son los nombres de las columnas
data = [{'ID':[1,2,3],
         'Name': ['Juan','Ana','German'],
         'Age' : [12,23,45]}]
df_dict = pd.DataFrame(data)
print(f'\n{df_dict}')