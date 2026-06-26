'''
Filtrado y estadística de temperaturas: 
Dado un array de temperaturas de un mes, filtra 
los días con temperaturas mayores al promedio y 
muestra estadísticas como el mínimo, máximo y 
promedio general.
'''
temperaturas=[21,17,27,30]

promedio= sum(temperaturas)/len(temperaturas)
mayores_promedio=[]

for temperatura in temperaturas:
    if temperatura> promedio:
        mayores_promedio.append(temperatura)

print("Promedio general: ", promedio)
print("Mayores al promedio: ", mayores_promedio)
print("Temperatura mínima: ", min(temperaturas))
print("Temperatura máxima: ", max(temperaturas))


