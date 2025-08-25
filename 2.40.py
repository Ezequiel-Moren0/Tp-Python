#2.40.Análisis de rendimiento académico con diccionarios y arrays:
#Consigna: Una universidad lleva un registro de las calificaciones de los 
#estudiantes en diferentes materias. Cada estudiante tiene un ID único y su información 
#se almacena en un diccionario donde la clave es el ID y el valor es otro diccionario con las 
#materias y sus respectivas calificaciones (arrays). Escribe una función que reciba este diccionario 
#y devuelva un ranking de estudiantes basado en su promedio general.


estudiantes = {
    101: {"matemáticas": [85, 90, 78], "ciencias": [88, 85, 80]},
    102: {"matemáticas": [92, 88, 84], "ciencias": [75, 80, 85]},
    103: {"matemáticas": [78, 85, 88], "ciencias": [90, 95, 92]}
}



def registro_notas(registro):
    promedios = {}
    
    for id_estudiante, materias in registro.items():
        total_notas = []

    for notas in materias.values():
        total_notas.extend(notas)

    promedio = sum(total_notas) / len(total_notas)
    promedios[id_estudiante] = promedio

    ranking = sorted(promedios.items(), key = lambda x: x[1], reverse=True)

    return ranking

resultado = registro_notas(estudiantes)

print("Ranking de estudiantes: ")

ranking = {pos: {"ID": id_est, "Promedio": prom} 
        for pos, (id_est, prom) in enumerate(resultado, 1)}

print(ranking)