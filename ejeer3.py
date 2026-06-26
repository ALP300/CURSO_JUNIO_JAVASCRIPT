'''
Evaluación de estudiantes: Dado un array de 
estudiantes (nombre, notas[]), calcula el 
promedio individual y muestra los que aprobaron
(promedio ≥ 11) y su mención 
(suficiente, bueno, excelente).
'''

estudiantes=[
    {"nombre": "bastnba", "notas":[4,16,17]},
    {"nombre": "Walde", "notas":[11,12,17] },
    {"nombre": "Emerson", "notas":[15,5,13]}
]

for estudiante in estudiantes:
    
    promedio= sum(estudiante["notas"])/len(estudiante["notas"])
    if promedio>=11:
        if promedio<14:
            mencion="suficiente"
        elif promedio<17:
            mencion="bueno"
        else:
            mencion= "excelente"

        print("Nombre: ", estudiante["nombre"] )
        print("Promedio: ", round(promedio,2))
        print("Mención: ", mencion)

    else:
        print("Desaprobado :(")
        
    
    