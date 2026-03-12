"""7. crear un programa que le pida al usuario
nombre, edad y ciudad de residencia, realizar
cálculos basados en la edad, y luego mostrará
la información en pantalla 
(# Pedir al usuario que ingrese su nombre
# Pedir al usuario que ingrese su edad
# Pedir al usuario que ingrese su ciudad de residencia
# Calcular el año de nacimiento
# Saludar al usuario y mostrar la información
# Comprobar si la edad es mayor de 18 años
# Comprobar si la edad es un múltiplo de 5)."""

from datetime import datetime

nombre = input("Nombre: ")
edad = int(input("Edad: "))

mesnac = int(input("Mes de nacimiento (1-12): "))
dianac = int(input("Día de nacimiento (1-31): "))
ciudad = input("Ciudad de Residencia: ")

hoy = datetime.now()
añoactual = hoy.year
mesactual = hoy.month
diaactual = hoy.day

if (mesactual < mesnac) or (mesactual == mesnac and diaactual < dianac):
    año = añoactual - edad - 1
else:
    año = añoactual - edad


if edad >= 18:
    res = "(Mayor de edad)"
else: 
    res = "(Menor de edad)"    
 
    
if edad % 5 == 0:
    multiplo = "- Múltiplo de 5"
else:
    multiplo = "- No es múltiplo de 5"    

print(f"Hola, {nombre} \n Edad: {edad}, {res} {multiplo} \n Año de nacimiento: {año} \n Residencia: {ciudad}")