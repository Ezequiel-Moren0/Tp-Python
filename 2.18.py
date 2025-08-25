#2.18.Procesamiento de ventas con arrays:
#Consigna: Una tienda quiere procesar sus ventas diarias almacenadas en un array. 
#Escribe una función que reciba el array de ventas diarias y devuelva el total de ventas y 
#el promedio de ventas por día.


ventas_diarias = [200, 450, 300, 400, 350, 500, 600]

def procesar_ventas(ventas):
    total_ventas = sum(ventas)
    promedio_ventas = total_ventas / len(ventas)
    return total_ventas, promedio_ventas

total, promedio = procesar_ventas(ventas_diarias)
print(f"Total de ventas del dia: ${total}")
print(f"Promedio de ventas por dia: ${promedio}")

