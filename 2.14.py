#2.14.Análisis de datos meteorológicos con arrays:
#Consigna: Un meteorólogo registra las temperaturas diarias durante un mes y las almacena en un array
#. Escribe una función que reciba este array y devuelva la temperatura media del mes, la máxima y la mínima.


temperaturas = [22.5, 23.0, 21.0, 19.5, 25.0, 26.5, 24.0]

def analisis_temperaturas(temperaturas):
    if not temperaturas:
        return None, None, None
    media = sum(temperaturas) / len(temperaturas)
    maximas= max(temperaturas)
    minimas = min(temperaturas)
    return media,maximas,minimas

media, max_temp, min_temp = analisis_temperaturas(temperaturas)
print(f"Temperatura media del mes: {media:2f} °C")
print(f"Temperatura maxima del mes: {max_temp} °C")
print(f"Temperatura minima del mes: {min_temp} °C")


