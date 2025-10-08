users = ["ana", "luis", "maria", "ana", "pepe"]

print("Nombres duplicados:")
for u in users:
    if users.count(u) > 1:
        print(u)

while True:
    nuevo = input("Elige un nombre de usuario: ").strip().lower()
    if users.count(nuevo) == 0:
        users.append(nuevo)
        print("Agregado:", nuevo)
        break
    else:
        print("Ese nombre ya existe. Intenta con otro.")

print("Lista final:", users)
