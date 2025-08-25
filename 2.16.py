#2.16.	Creación de un perfil de usuario con **kwargs:
#Consigna: Escribe una función que reciba datos de un usuario como nombre,
#edad, correo electrónico, y cualquier otro dato adicional usando **kwargs. 
#La función debe devolver un diccionario con toda la información del usuario



def perfil_user(**kwargs):
    
    for key, value in kwargs.items():
        print(f"{key}: {value}") 
    return kwargs


print(perfil_user(nombre ="Pedro", edad = 30, correo = "pedro@gmail.com" ))
print(perfil_user(nombre ="Ana", edad = 25, correo = "ana@gmail.com"))

    