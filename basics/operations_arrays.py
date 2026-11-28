import numpy as np
array = np.array([[1,2,3],[4,5,6]])
array2 = np.array([[1,2,3],[56,78,8]])


print(f'\nSuma de los valores de una matriz: {np.sum(array)}')
print(f'\nPromedio de los valores en una matriz: {np.mean(array)}')
print(f'\nDesviación estandar de una matriz: {np.std(array)}')
array = np.array([[12,3,4]])
array2 = np.array([[5,6,7]])
print(f'\nSuma de arreglos \n{array + array2}')
array = np.array([[1,2],[4,5]])
array2 = np.array([[1,2],[56,78]])
print(f'\nMultiplicación de arreglos \n{np.dot(array,array2)}')
print(f'\nDeterminante de una matriz \n{np.linalg.det(array)}')
print(f'\nMatriz inversa: \n{np.linalg.inv(array)}')

B = np.array([1, 2])
X = np.linalg.solve(array, B)
print("\nSolución del sistema AX = B:\n", X)