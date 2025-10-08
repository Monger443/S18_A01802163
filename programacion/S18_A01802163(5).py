nums = [10, 3, 6, 7, 12, 1, 4]
pares = []
impares = []

for n in nums:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print("Pares:", pares)
print("Impares:", impares)