numero = int(input("Por favor, ingresa un número entero: "))

divisor = 1

print("Los factores de", numero, "son:")

while divisor <= numero:
    if numero % divisor == 0:
        print(divisor)
    
    divisor = divisor + 1