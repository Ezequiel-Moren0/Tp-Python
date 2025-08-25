#2.38.Administración de suscripciones con diccionarios, arrays, y **kwargs:
#Consigna: Escribe una función que gestione las suscripciones a un servicio en línea. 
#La función debe recibir el nombre del usuario, el tipo de suscripción (mensual, anual),
#y cualquier o	tra opción adicional usando **kwargs. La función debe actualizar un diccionario 
#que almacene el historial de suscripciones de los usuarios y devolver el estado actualizado.


def actualizar_suscripcion(suscripciones, **kwargs):
    
    usuario = kwargs.get("usuario")
    tipo = kwargs.get("suscripcion")

    if usuario in suscripciones:
        suscripciones[usuario].append(tipo)
    else:
        suscripciones[usuario] = [tipo]
        return suscripciones
    
    for key, value in kwargs.items():
        if key not in ["usuarios","suscripcion"]:
            suscripciones[usuario].append({key: value})
        return suscripciones
    
suscripciones = {
    "Jose": ["mensual", "anual"],
    "Ana": ["mensual"]
}

resultado = actualizar_suscripcion(
    suscripciones,
    usuario="Luis", 
    suscripcion="mensual", 
    auto_renovacion=True
)

print(resultado)

