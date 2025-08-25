#2.21.Ordenamiento de datos con tuplas:
#Consigna: Escribe una función que reciba una lista de tuplas donde cada tupla contiene un nombre 
# y una puntuación. La función debe devolver la lista ordenada por puntuación de 


puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]


def ordenar_por_puntuacion(puntuaciones):
    return sorted(puntuaciones, key=lambda x: x[1])

puntaciones_ordenadas = ordenar_por_puntuacion(puntuaciones)

print(puntaciones_ordenadas)


