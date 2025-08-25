#2.17.	Administración de empleados con tuplas y diccionarios:
#Consigna: Una empresa quiere administrar la información de sus empleados, 
#donde cada empleado se representa como una tupla (nombre, edad, salario). 
#Escribe una función que reciba un diccionario donde la clave es el ID del empleado 
#y el valor es la tupla con su información. La función debe devolver un diccionario con 
#los empleados que ganan más de un salario dado.


empleados = {
    1: ("Juan", 25, 90000),
    2: ("Pedro", 30, 120000),
    3: ("Ezequiel", 20, 80000),
    4: ("Tomas", 32, 150000),
    5: ("Lucia", 28, 110000)

}

def empleados_salario_mayor(empleados, salario_minimo):
    return {id: datos for id, datos in empleados.items() if datos[2] > salario_minimo}

resultado = empleados_salario_mayor(empleados,100000)
print("Los empleados que ganan mas de un salario: ", resultado)
