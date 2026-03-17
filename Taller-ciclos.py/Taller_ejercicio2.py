
suma_pares = 0
for i in range(2, 101):
    if i % 2 == 0:
        suma_pares = suma_pares + i
print("Suma de pares (2-100):", suma_pares)


suma_cuadrados = 0
for i in range(1, 101):
    suma_cuadrados = suma_cuadrados + (i * i)
print("Suma de cuadrados (1-100):", suma_cuadrados)



a = 25
b = 33

suma_impares = 0
for i in range(a, b + 1):
    if i % 2 != 0:
        suma_impares = suma_impares + i

print("La suma de impares es:", suma_impares)



n = 42795
n_texto = str(n) 
suma_digitos = 0

for caracter in n_texto:
    digito = int(caracter)
    if digito % 2 != 0:    
        suma_digitos = suma_digitos + digito

print("4. La suma de dígitos impares de n es:", suma_digitos)