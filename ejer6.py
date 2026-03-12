"""6. Escribe un programa que utilice operadores
de asignación para realizar operaciones como 
incrementar o decrementar el valor de una variable."""

num = float(input("Ingrese un número: "))
op = input("Seleccione incrementar(+), o decrementrar(-): ")

if op == "+":
    num+=1
elif op == "-":
    num-=1
print(num)        