'''
Gestión de tareas:
Crea una lista de tareas como objetos 
(nombre, completado: true/false). Permite 
añadir, marcar como completado y eliminar 
tareas usando métodos de array.
'''
tareas=[
    {"nombre": "Bailar", "completado": False},
    {"nombre": "Jugar fútbol", "completado": False},
    {"nombre": "Ver el mundial", "completado": False}
]
nueva_tarea={"nombre": "Estudiar", "completado": False}
tareas.append(nueva_tarea)

#MARCADO COMO COMPLETADO
tareas[0]["completado"]= True

#ELIMINAR UNA TAREA
del tareas[2]

print("LISTA DE TAREAS")

for tarea in tareas: 
    estado= "Completado" if tarea["completado"] else "Pendiente"
    print(tarea["nombre"]," - ", estado)

