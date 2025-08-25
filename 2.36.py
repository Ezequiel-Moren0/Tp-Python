#2.36.Gestión de inventarios en múltiples tiendas con diccionarios y **kwargs:
#Consigna: Escribe una función que gestione el inventario de una cadena de tiendas.
#La función debe recibir el nombre de la tienda, el producto y la cantidad a actualizar usando 
#**kwargs. Debe manejar un diccionario donde la clave es el nombre de la tienda y 
#el valor es otro diccionario con los productos y sus cantidades. La función debe actualizar el inventario 
#y devolver el estado actual.




def actualizar_inventario(**kwargs):
    
    inventario = {
    "Tienda A": {"producto_1": 50, "producto_2": 30},
    "Tienda B": {"producto_1": 20, "producto_2": 40}
    }


    tienda = kwargs.get("tienda")
    producto = kwargs.get("producto")
    cantidad = kwargs.get("cantidad")

    if tienda in inventario:
        if producto in inventario[tienda]:
            inventario[tienda][producto] += cantidad
        else:
                inventario[tienda][producto] = cantidad
    else:
        inventario[tienda] = {producto: cantidad}

    return inventario

resultado = actualizar_inventario(tienda="Tienda A", producto="producto_1",cantidad=5)
print(resultado)                                  