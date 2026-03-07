a = input("Valor de a: ")
b = input("Valor de b: ")

# 1. ¿a es mayor que b?
if a > b:
    print("a es mayor que b o que b es menor que a")
else:
    # 2. Si la respuesta es negativa, hacer otra pregunta
    if b > a:
        print("b es mayor que a")
    else:
        # Si la respuesta es negativa a ambas
        print("a es igual a b")

# 3. Fin
print("Fin.")