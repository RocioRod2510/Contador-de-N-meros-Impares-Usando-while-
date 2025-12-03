numero_max = int(input("Ingresa un número entero positivo: "))
i = 1
print(f"Números impares hasta {numero_max}:")
while True:
    if i % 2 != 0:
        print(i)
    i += 1
    if i > numero_max:
        break