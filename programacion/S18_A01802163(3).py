items = ["leche", "pan", "huevos", "arroz"]
comprado = [True,False]

print("Faltan por comprar:")
for i in range(len(items)):
    if comprado[i] == False:
        print("-", items[i])

for i in range(len(items)):
    if comprado[i] == False:
        r = input("¿Ya compraste " + items[i] + "? (s/n): ")
        if r.lower() == "s":
            comprado[i] = True

print("\nTodavía te falta comprar:")
for i in range(len(items)):
    if comprado[i] == False:
        print("-", items[i])

if True not in [c == False for c in comprado]:
    print("¡Ya compraste todo!")

