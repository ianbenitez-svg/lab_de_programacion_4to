numeros = [20, 32, 79, 77, 80, 5, 4, 23, 92, 10]
contador = 0
for n in numeros:
    if n % 2 == 0:
      contador = contador + 1

print("La lista es:",numeros)
print("Total de pares que hay en una lista:", contador)