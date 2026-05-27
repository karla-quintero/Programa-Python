recursos = [
    ["Carlos", 8, 9, 8, 10, 9],
    ["Ana",    7, 8, 8,  7, 8],
    ["Luis",   9, 10, 9, 8, 9],
    ["María",  6, 7, 8,  7, 6]
]

def calcular_horas(datos_recurso):
    nombre = datos_recurso[0]
    total_horas = sum(datos_recurso[1:])
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    return nombre, total_horas, clasificacion

print("REPORTE SEMANAL DE HORAS TRABAJADAS\n")

for recurso in recursos:
    nombre, total, clasificacion = calcular_horas(recurso)
    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("-----------------------------")
    
