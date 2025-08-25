

#2.37.Análisis de tendencias en redes sociales con arrays y tuplas:
#Consigna: Una empresa de marketing digital desea analizar las tendencias de hashtags en las redes sociales. 
#Escribe una función que reciba un array de hashtags y una lista de tuplas donde cada tupla contiene un hashtag 
#y su frecuencia de uso. La función debe devolver los hashtags que han sido mencionados más de una cierta cantidad 
#de veces.
#2.37.Análisis de tendencias en redes sociales con arrays y tuplas:
#Consigna: Una empresa de marketing digital desea analizar las tendencias de hashtags en las redes sociales. 
#Escribe una función que reciba un array de hashtags y una lista de tuplas donde cada tupla contiene un hashtag 
#y su frecuencia de uso. La función debe devolver los hashtags que han sido mencionados más de una cierta cantidad 
#de veces.
#hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"] 
#tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]



def analisis_Tendencia(hashtags, tendencias, minimo=100):
    
    for hashtag in hashtags:
        for tupla in tendencias:
            if hashtag == tupla[0]:
                if tupla[1] > minimo:
                    print(f"{hashtag} es tendencia con {tupla[1]} menciones")



hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

analisis_Tendencia(hashtags, tendencias, minimo=100)