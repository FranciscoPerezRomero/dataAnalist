import numpy as np
matrix_a = np.array([[1,2,3],[4,5,6],[7,8,9]])
transpose = np.transpose(matrix_a)
print(f'Matriz original \n {matrix_a} \n Matriz transpuesta \n {transpose}')

matrix_a = np.array([[1,2,3],[4,5,6],[7,8,9]])
flattened_array = matrix_a.flatten()
print(f'\nMatriz antes de aplanar\n{matrix_a}\n')
print(f'Matriz después de aplanar\n{flattened_array}')