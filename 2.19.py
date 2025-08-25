#2.19.Análisis de resultados deportivos con diccionarios:
#Consigna: Un club deportivo registra los resultados de sus partidos 
#en un diccionario donde la clave es el nombre del equipo rival y 
#el valor es una tupla con los goles anotados y recibidos. 
#Escribe una función que calcule el total de goles anotados y recibidos en la temporada.

resultados = {

    "River Plate": (25, 15),
    "Boca Juniors": (30, 20),
    "San Lorenzo": (18, 10),
    "Racing Club": (22, 12),
    "Independiente": (28, 18),
    "Godoy Cruz": (20, 15)

}

def total_goles(resultados):
    total_anotados = 0
    total_recibidos = 0
    for goles in resultados.values():
        total_anotados += goles[0]
        total_recibidos += goles[1]
    return total_anotados, total_recibidos

total_anotados, total_recibidos = total_goles(resultados)

print(f"Total de goles anotados en la temporada: ", {total_anotados})
print(f"Total de goles recibidos en la temporada:", {total_recibidos})

      