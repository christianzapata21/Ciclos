print("Potencias de 2:")

for exponente in range(0, 21):
    resultado = 2 ** exponente
    print("2 elevado a", exponente, "es:", resultado)




a = int(input("Ingresa el valor de inicio (a): "))
b = int(input("Ingresa el valor de fin (b): "))

suma_impares = 0

for i in range(a, b + 1):
    if i % 2 != 0:  # Si el residuo no es 0, es impar
        suma_impares = suma_impares + i

print("La suma de los números impares es:", suma_impares)





n = input("Ingresa un número de varios dígitos: ")

suma_digitos = 0


for caracter in n:
    digito = int(caracter) 
    if digito % 2 != 0:    
        suma_digitos = suma_digitos + digito

print("La suma de los dígitos impares es:", suma_digitos)