#Definimos la matriz: [Nombre, lunes, martes, miercoles, jueves, viernes]
matriz_horas = [
    ["Carlos", 8, 8, 8, 8, 8],   # 8h x 5 días = 40h
    ["María", 9, 8, 8, 9, 8],     # 9h + 8h + 8h + 9h + 8h = 42h
    ["Luis", 7, 7, 7, 7, 7],       # 7h x 5 días = 35h
    ["Ana", 10, 10, 9, 9, 8],        # 10+10+9+9+8 = 46h
    ]
#Función para calcular total y clasificar
def calcular_horas_semanales(registro):
    # Extraemos el nombre y las horas
    nombre = registro[0]
    horas_diarias = registro[1:]
     #sumamos todas las horas
    total_horas = sum(horas_diarias)
    # Clasificamos
    if total_horas > 40:
        clasificación = "Sobretiempo"
    else:
        clasificación = "Horario Estándar"
    #Devolvemos los datos
    return nombre, total_horas, clasificación
#Recorremos la matriz y mostramos los resultados
print(" === REPORTE DE HORAS TRABAJADAS ===")
for persona in matriz_horas:
    nombre, total, tipo = calcular_horas_semanales(persona)
print(f"Nombre:{nombre} | Total Horas:{total} | Clasificación:{tipo}")