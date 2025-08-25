#2.24.Organización de eventos con *args:
#Consigna: Escribe una función que reciba un número variable de nombres de 
#los nombres de los eventos.

def organizar_eventos(*eventos):
    print("Eventos organizados:")
    for evento in eventos:
        print("-", evento)

organizar_eventos("Concierto", "Exposición de arte", "Conferencia")
