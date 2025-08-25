#2.27.Estadísticas de ventas con arrays:
#Consigna:Escribe una función que reciba un array con las ventas de cada mes y devuelva un 
#diccionario con el total de ventas, el promedio mensual, y el mes con mayores ventas.


ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]


def estadisticas_ventas(ventas):
    total_ventas = sum(ventas)
    prom_mensual = total_ventas / len(ventas)
    mes_mayor_ventas = ventas.index(max(ventas)) + 1

    return {
        "total_ventas": total_ventas,
        "promedio_mensual": prom_mensual,
        "mes_mayor_ventas": mes_mayor_ventas
    }

resultado = estadisticas_ventas(ventas_mensuales)
print(resultado)

