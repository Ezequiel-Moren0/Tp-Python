#2.13.	Registro de estudiantes con diccionarios:
#Consigna: Una escuela lleva un registro de estudiantes donde la clave es el número de matrícula y el valor es un diccionario con nombre, edad y calificaciones en distintas materias. Escribe una función que reciba el registro de 
#estudiantes y devuelva el promedio de calificaciones de un estudiante dado su número de matrícula.


estudiantes = {

    101: {"nombre": "Ana", "edad": 16, "calificaciones": {"matemáticas": 85, "ciencias": 90}},
    102: {"nombre": "Luis", "edad": 17, "calificaciones": {"matemáticas": 78, "ciencias": 88}}

}

def promedio_calificaciones(estudiantes, matricula):
    if matricula not in estudiantes:
        return None
    calificaciones = estudiantes[matricula]["calificaciones"]
    promedio = sum(calificaciones.values()) / len(calificaciones)
    return promedio


print("Matrículas disponibles:")
for matricula, datos in estudiantes.items():
    print(f"{matricula}: {datos['nombre']}")

matricula = int(input("Ingrese el número de matrícula del estudiante: "))

promedio = promedio_calificaciones(estudiantes, matricula)
if promedio is not None:
    print(f"El promedio de las calificaciones del estudiante con matrícula {matricula} es: {promedio}")
else:
    print("Matrícula no encontrada.")





