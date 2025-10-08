nums = [7, 2, 9, 4, 1, 8]

mx = nums[0]
for n in nums:
    if n > mx:
        mx = n
print("Máximo:", mx)

mn = nums[0]
for n in nums:
    if n < mn:
        mn = n
print("Mínimo:", mn)

ordenada = nums[:]         
cambio = True
while cambio:              
    cambio = False
    for i in range(len(ordenada)-1):
        if ordenada[i] > ordenada[i+1]:
            aux = ordenada[i]
            ordenada[i] = ordenada[i+1]
            ordenada[i+1] = aux
            cambio = True
print("Ordenada:", ordenada)
