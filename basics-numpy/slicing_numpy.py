import numpy as np
array = np.array([10,20,30,40,50,60])
print(f'Impresión del primer valor usando indice: {array[0]}')
print(f'Impresión del último valor usando indice inverso: {array[-1]}')
print(f'Usando slicing para impresión de segmento del arreglo\n {array[0:3]}')
print(f'\nIndexación booleana\n{array > 15}')
