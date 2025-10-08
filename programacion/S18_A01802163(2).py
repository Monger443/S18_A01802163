# listas con alumnos y sus promedios
alumnos = ["Ana", "Luis", "Mia", "Tom"]
promedios = [85, 58, 70, 92]

# a) promedio general
prom_clase = sum(promedios) / len(promedios)
print("Promedio de la clase:", prom_clase)


pasan_con = 70
aprobados = 0
for p in promedios:
    if p >= pasan_con:
        aprobados += 1
porcentaje = (aprobados / len(promedios)) * 100
print("Porcentaje que aprobó:", porcentaje, "%")

# c) lista de reprobados
reprobados = []
for i in range(len(alumnos)):
    if promedios[i] < pasan_con:
        reprobados.append(alumnos[i])
print("Reprobados:", reprobados)
