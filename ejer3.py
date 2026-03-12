"""3. Escribe un programa que realice operaciones
aritméticas simples, como suma, resta, 
multiplicación y división, utilizando 
números enteros y flotantes."""


print("Bienvenido a su calculadora.")
a = float(input("Introduzca su primer valor: "))
b = float(input("Introduzca su segundo valor: "))
res = ""
op = input("Indique la operacion a realizar:(+, -, x, / )")


if op == "+":
    res = a+b
elif op == "-":
    res = a-b    
elif op == "x":
    res = a*b  
elif op == "/":
    if b != 0:
     res = a/b        
    else:
     print("Error: No se puede dividir por cero.")    
else:
    print("Error: Seleccione una operación válida.")            
print(f"{a}{op}{b} = {res:.3f}")    