import numpy as np
array_a = np.array([1,2,3])
array_b = np.array([4,5,6])
#* Esto nos ayuda a unir arreglos concatenando sus valores
print(np.concatenate((array_a, array_b)))

#* Stacking
stacked_arrays = np.vstack((array_a,array_b))
print(f'\nArreglos stackeado vertical')
print(stacked_arrays)

#* Stacking
stacked_arrays = np.hstack((array_a,array_b))
print(f'\nArreglos stackeado horizontal')
print(stacked_arrays)

#* Split
array_c = np.arange(1,10)
split_array = np.split(array_c,3)
#* El resultado muestra el arreglo haciendo divisiones de 3 en 3
#? en caso de querer hacer una división no igualitaria marca un error
print(split_array)

