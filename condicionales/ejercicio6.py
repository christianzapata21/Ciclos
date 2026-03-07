# 1. Insertar número 1
n1 = int(input("Número 1: "))

# 2. Definir operación
op = input("Operación (+, -, *, /): ")

# 3. Insertar número 2
n2 = int(input("Número 2: "))

# 4. Resultado
if op == "+":
    print("Resultado:", n1 + n2)
elif op == "-":
    print("Resultado:", n1 - n2)
elif op == "*":
    print("Resultado:", n1 * n2)
elif op == "/":
    # Validación: diferente de cero y no menor a cero
    if n2 <= 0:
        print("error")
    else:
        print("Resultado:", n1 / n2)

# 5. Fin