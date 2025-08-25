#2.30.Configuración de perfiles de usuario con **kwargs y arrays:
#Consigna: Escribe una función que reciba una lista de usuarios y sus preferencias de configuración 
# como **kwargs. La función debe devolver un diccionario donde la clave es el nombre del usuario y 
# el valor es un array con las configuraciones aplicadas.

usuarios = ["Ana", "Luis", "María"]

def config_usuarios(usuarios, **kwargs):

    config = {}

    for usuario in usuarios:
        config[usuario] = list(kwargs.values())
    return config

resultado = config_usuarios(usuarios, theme="dark", notifications=True, lang="es")
print(resultado)


