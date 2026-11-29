import numpy as np
array = np.random.randint(100,500, size=(3,3))
discount_amount = np.array([0.9,0.2,0.5])
#* Aquí se aplica el broadcasting
discount_prices = array * discount_amount
#* Tenemos un arreglo y una matriz 
print(discount_prices)
