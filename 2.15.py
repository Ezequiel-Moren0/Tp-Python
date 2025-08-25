#2.15.Manejo de parámetros variables con *args:
#Consigna: Escribe una función que reciba un número variable de notas de estudiantes 
# y devuelva la nota promedio. Utiliza *args para recibir las notas.


def prom_notas(*args):
    if not args:
        return 0
    return sum(args) / len(args)

notas = input("Ingrese las notas de los estudiantes separadas por comas: ")
notas = [float(nota.strip()) for nota in notas.split(",")]
promedio = prom_notas(*notas)

print(f"La nota promedio de los estudiantes es: {promedio:.2f}")

