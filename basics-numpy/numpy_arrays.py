import numpy as np
array = np.array([30,42,20,25,-2])
print(array)

#* Uso de arange con numpy

array_arange = np.arange(11)
print(array_arange)

#* creación de matriz de identidad
eye_matrix = np.eye(3) #* Recordar que es una matriz n x n
print(eye_matrix)

#* metodo para crear diagonales
diagonal = np.diag([1,2,3,4])
print(f'\n{diagonal}')

#* metodo para creación de matrices random
random = np.random.random([4,4])
print(f'\n{random}')