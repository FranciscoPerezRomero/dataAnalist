import pandas as pd
#* Se quiere hacer un analisis de ventas agrupando y sacando estadisticas del dataset
file_path = '/home/plicdfresa/Projects/dataAnalist/basics-pandas/online_retail.csv'
dataFrame = pd.read_csv(file_path)
#* Analizamos cuantas ventas se tienen por estado (Cuantas veces se repite ese estado en la Base de datos)
print(dataFrame['Country'].value_counts())
#* Queremos tener la venta total de cada país estos datos posteriormente se pueden convertir en una gráfica
#* para poder hacerlo necesitamos sumar las ventas por país 
country_group = dataFrame.groupby('Country')['Quantity'].sum()
print(f'\nTotales por país: \n{country_group}')
#* Además podemos caluclar estadistica desde una consulta similar
country_group = dataFrame.groupby('Country')['UnitPrice'].agg(['mean','sum'])
print(f'\nEstadistica por país: \n{country_group}')
#* Podríamos analizar cuanto tenemos de stock por cada país
country_group_stock = dataFrame.groupby(['Country','StockCode'])['Quantity'].sum()
print(f'\nCantidad de stock por país: \n{country_group_stock}')

#* Ya de una forma mas completa se podría tener la ganancia total por cada país
#* esto de una forma mas ordenada usando una función por ejemplo
def total_revenue(group):
    return (
        group['Quantity'] * group['UnitPrice'].sum()
    )

revenue_per_country = dataFrame.groupby('Country').apply(total_revenue)
print(f'\nVentas totales por país: \n{revenue_per_country}')