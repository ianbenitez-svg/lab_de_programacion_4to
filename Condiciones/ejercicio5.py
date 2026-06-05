numero1 = int(input("Ingrese un numero: "))
numero2 = int(input("Ingrese su segundo numero: "))
numero3 = int(input("Ingrese su tercer numero: "))
if numero1 > numero2 and numero1 > numero3:
   print (numero1, "es mayor que", numero2, "y", numero3)
elif numero2 > numero1 and numero2 > numero3:
   print (numero2, "es mayor que", numero1, "y", numero3)
else:
   print (numero3, "es mayor que", numero1, "y", numero2)
   