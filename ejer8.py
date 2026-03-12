"""8.  crearemos un programa que verifica si
un número ingresado por el usuario es positivo,
negativo o cero, y también si es un número par o impar."""

num = float(input("Número: "))

if num < 0:
    res = "Negativo"
elif num == 0:
    res = "Cero (Ni positivo ni negativo)"
else:
    res = "Positivo"  

if num%2 == 0:
     par = "(Par)"
else:
     par = "(Impar)" 

print(f"{num} es {res}, {par}")                