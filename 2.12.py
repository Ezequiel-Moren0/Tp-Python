#2.12.	Gestión de inventario con tuplas:
#Una tienda tiene un inventario de productos, cada producto tiene un nombre, precio y cantidad disponible. Representa cada producto como una tupla (nombre, precio, cantidad). 
#Escribe una función que reciba una lista de productos (tuplas) y devuelva el producto más caro.

def producto_mas_caro(productos):
    if not productos:
        return None
    return max(productos, key=lambda producto: producto[1])


productos = [ ("laptop", 1200, 5), ("mouse", 25, 50), ("teclado", 100, 30) ]

print(producto_mas_caro(productos)) 

