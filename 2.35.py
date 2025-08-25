#2.35.Optimización de rutas con arrays y tuplas:
#Consigna:Una empresa de logística necesita optimizar sus rutas de entrega. 
#Cada ruta se representa como una tupla (origen, destino, distancia). 
#Escribe una función que reciba una lista de rutas y un array con las distancias
#máximas permitidas para cada ruta. La función debe devolver las rutas que cumplen con 
#las restricciones

rutas = [("Madrid", "Barcelona", 620), ("Madrid", "Valencia", 350), ("Barcelona", "Valencia", 350)]
distancias_max = [600, 400, 500]



def optimizar_rutas(rutas, distacicias_max):
    rutas_validas = []
    for ruta in rutas:
        origen, destino, distancia = ruta
        if distancia <= distacicias_max[rutas.index(ruta)]:
            rutas_validas.append(ruta)
    return rutas_validas

resultado = optimizar_rutas(rutas, distancias_max)
print("Rutas permitidas:", resultado)
