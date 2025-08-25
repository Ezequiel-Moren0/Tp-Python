#2.33.Sistema de reservas con tuplas y diccionarios:
#Consigna: Un hotel maneja sus reservas utilizando un diccionario donde la clave es la fecha 
#y el valor es una lista de tuplas, cada tupla contiene el nombre del huésped, la habitación asignada 
#y el precio. Escribe una función que permita hacer una nueva reserva verificando primero 
#si la habitación está disponible en la fecha seleccionada.

reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}


def hacer_reserva(fecha, nombre, habitacion, precio):
    if fecha in reservas:
        for reserva in reservas[fecha]:
            if reserva[1] == habitacion:
                print(f"La habitacion {habitacion} ya esta reservada")
                return False
        reservas[fecha].append((nombre, habitacion, precio))  
    else:
        reservas[fecha] = [(nombre, habitacion, precio)]  

    print(f"Reservado para {nombre} en la habitacion {habitacion} a un precio de {precio} el dia {fecha}")
    return True


hacer_reserva("2024-08-15", "Pedro", 103, 170)


