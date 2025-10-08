temps = []
print("Ingresa 7 temperaturas (un número cada vez):")
for i in range(7):
    t = float(input(f"Día {i+1}: "))
    temps.append(t)

prom = sum(temps) / len(temps)
print("Promedio:", prom)

print("Días ARRIBA del promedio:")
for i in range(len(temps)):
    if temps[i] > prom:
        print("Día", i+1, "->", temps[i])

print("Días ABAJO del promedio:")
for i in range(len(temps)):
    if temps[i] < prom:
        print("Día", i+1, "->", temps[i])
