print("cuadrados menores que n")
limite=int(input("limite establecido por el usuario"))
inicial=0

while inicial*inicial<limite:
    print(inicial*inicial)
    inicial=inicial +1 


print("numeros naturales que son divisibles por 10")
limite=int(input("limite establecido por el usuario"))
inicial=0

while inicial<limite:
    print (inicial)
    inicial = inicial+10

    print("potencias de 2 menores al limite")



n = int(input("Ingresa un número límite (n): "))

exponente = 0
resultado_potencia = 2 ** exponente

print("Las potencias de 2 menores que", n, "son:")

while resultado_potencia < n:
    print("2 elevado a", exponente, "es:", resultado_potencia)
    
    exponente = exponente + 1
    
    resultado_potencia = 2 ** exponente
