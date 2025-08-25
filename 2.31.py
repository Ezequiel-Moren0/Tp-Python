#2.31.Gestión de una red social con **kwargs y arrays:
#Consigna: Escribe una función que administre publicaciones de una red social. 
#La función debe recibir el nombre del usuario, el texto de la publicación y un número variable 
#de etiquetas usando **kwargs y arrays. Además, debe manejar opciones adicionales como visibilidad 
#pública o privada. La función debe devolver un diccionario con todos los detalles de la publicación.


publicacion = ("Juan", "Mi primer post!")

def publicaciones(publicacion, **kwargs):
    detalles_publi = {
        "usuario": publicacion[0],
        "texto": publicacion[1],
        "etiquetas": kwargs.get("etiquetas", []),
        "visibilidad": kwargs.get("visibilidad", "pública"),
        "fecha": kwargs.get("fecha", "desconocida")
    }

    for clave, valor in kwargs.items():
        if clave not in ["etiquetas", "visibilidad"]:
            detalles_publi[clave] = valor
    return detalles_publi

resultado = publicaciones(
    publicacion,
    etiquetas=["#hola", "#primerPost"],
    visibilidad="publica",
    likes=100
)

print(resultado)



    